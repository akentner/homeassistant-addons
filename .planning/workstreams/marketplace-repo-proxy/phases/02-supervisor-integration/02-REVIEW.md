---
phase: 02-supervisor-integration
reviewed: 2026-11-29T19:43:11Z
depth: standard
files_reviewed: 23
files_reviewed_list:
  - internal/verify-marketplace-repo-proxy.sh
  - marketplace-repo-proxy/CHANGELOG.md
  - marketplace-repo-proxy/DOCS.md
  - marketplace-repo-proxy/README.md
  - marketplace-repo-proxy/app/access.py
  - marketplace-repo-proxy/app/cli.py
  - marketplace-repo-proxy/app/paths.py
  - marketplace-repo-proxy/app/registration.py
  - marketplace-repo-proxy/app/status.py
  - marketplace-repo-proxy/app/supervisor.py
  - marketplace-repo-proxy/app/supervisor_state.py
  - marketplace-repo-proxy/app/sync.py
  - marketplace-repo-proxy/config.yaml
  - marketplace-repo-proxy/tests/fake_supervisor.py
  - marketplace-repo-proxy/tests/test_access.py
  - marketplace-repo-proxy/tests/test_cli.py
  - marketplace-repo-proxy/tests/test_manifest.py
  - marketplace-repo-proxy/tests/test_registration.py
  - marketplace-repo-proxy/tests/test_status.py
  - marketplace-repo-proxy/tests/test_supervisor.py
  - marketplace-repo-proxy/tests/test_sync.py
  - marketplace-repo-proxy/translations/de.yaml
  - marketplace-repo-proxy/translations/en.yaml
findings:
  critical: 0
  warning: 7
  info: 5
  total: 12
  necessity: 0
status: issues_found
---

# Phase 2: Code Review Report

**Reviewed:** 2026-11-29T19:43:11Z
**Depth:** standard
**Files Reviewed:** 23
**Status:** issues_found

## Summary

Scope: the Phase 2 changes (`git diff 031bc97...HEAD`) of the 23 listed files. Unchanged neighbours (`app/gitops.py`,
`app/jsonio.py`, `app/options.py`, `app/urls.py`, `app/logsetup.py`, `app/init.py`) were read as context only. Design
intent was taken from `02-CONTEXT.md` (D-01 to D-32), `02-RESEARCH.md` (Supervisor API facts), the six plan SUMMARYs
(recorded deviations) and `HANDOFF.md`.

No BLOCKER was found. Token, PAT and store-URL handling is clean: no leak path into a log line, an exception text, a
state file, a request file or `mrp` output was found. The Supervisor client matches the recorded API contract
(endpoints, methods, payload, envelope, plain-text 401/403, no redirect, no proxy, no retry), and every writer of
`/data/supervisor.json` emits the D-28/D-29 shape through one atomic write path.

The seven warnings are all state-machine gaps on failure paths, plus one test-reliability gap:

- A rotation whose add gets no HTTP answer is rolled back although the Supervisor may have finished the add. This
  leaves a store repository the add-on has no record of (WR-01).
- Three code paths overwrite the recorded store slug before the orphan check has compared it, so an old store
  repository is never reported (WR-02).
- Facts of unconfigured repositories are never refreshed, so their `registration` can stay `error` or `missing`
  instead of `leftover` (WR-03).
- A refused removal of the current registration leaves a leftover that never clears and that a later
  `mrp local remove` deletes together with the current registration (WR-04).
- An owed store reload is durable only after the reload decision ran; a stop during the cycle or the pass loses it
  (WR-05).
- Recovery of an interrupted rotation revokes the old URL before the new one is in the store (WR-06).
- One negative check of the verify script passes when the environment file cannot be read (WR-07).

WR-01 to WR-04 and the probe for IN-01 were reproduced with a probe script outside the repository (in-memory
Supervisor stand-in, temporary `Paths`). WR-05 to WR-07 are confirmed by reading; the shell behaviour behind WR-07 was
reproduced with `dash` and `bash`.

Necessity (category 4): `necessity-review.md` was read. No necessity finding: the guards that look redundant sit on a
trust boundary (previous state file, request files, Supervisor text) or are deliberate second layers (D-29 message
filter, hash masking), which the rubric excludes.

CI/CD checks: not applicable. No workflow, Dockerfile or deploy script is in scope; the verify script was reviewed
under the Shell rules.

## Focus areas

| # | Area | Verdict |
| --- | --- | --- |
| 1 | Token and PAT handling | Clean. Token only in the `Authorization` header, never in a log, repr, exception, state or request file; exception text is never used; store URLs are masked before logging or storing. |
| 2 | Supervisor API calls | Contract correct. Gaps on failure paths: WR-01 (ambiguous add in a rotation), WR-02 (lost slug record), WR-05 (reload not durable), WR-06 (recovery order). The once-per-interval gate has no bypass. |
| 3 | `/data/supervisor.json` contract | Shape, value set, atomic write and tolerant readers are correct; `message` comes from fixed templates only. Wrong value for unconfigured repositories (WR-03) and a sticky leftover (WR-04). |
| 4 | Shell quoting and robustness | Phase 2 additions are quoted, `pipefail`-safe and cleaned up by the trap; no host port is published. One vacuous negative check (WR-07). No `shell=True` or subprocess in `app/`. |
| 5 | Personal data | Clean. Only synthetic fixtures in the changed lines (`example-org/...`, `addon-host`, `*.example.invalid`, loopback, runtime-built sentinels). |
| 6 | Input validation | Clean at the boundaries (request files, repository names, slugs, labels). Two hardening notes: IN-01 (retired labels matched by name only) and IN-02 (some carried fields are not validated). |
| 7 | Docs and translations versus behaviour | `config.yaml`, translations, README and CHANGELOG match. Four small DOCS/docstring inaccuracies (IN-03). |

Details per area:

1. **Tokens.** `read_token` strips and returns the first non-empty value; `sync.main` registers it with the log
   redactor. `SupervisorClient.__repr__` hides it, `SupervisorRefused` carries a code only, `_send` maps every
   transport exception to `timeout`/`unreachable` without its text (this also covers `http.client`'s
   `Invalid header value` error, which would quote the header). `mask_text` masks every `/repo/{owner}/{repo}/{hash}`
   before `sanitize` truncates, so truncation cannot expose part of a hash. `supervisor.json`, request files and their
   temp files are created with mode 0600 (`mkstemp` plus `fchmod`), the request directory with 0700. `mrp` never
   imports the client module. The only place that prints the full `local` URL is `mrp users url {owner/repo} local`,
   which is documented.
2. **Supervisor calls.** `POST` body `{"repository": url}`, `DELETE` by slug, slug formula `sha1(url.lower())[:8]`
   and timeouts 30/180/60/300 s match `02-RESEARCH.md`. A timed-out add in the registration pass is handled correctly
   (the next pass starts with `GET` and finds the slug; a retried `POST` would get 409, which counts as registered).
   A `DELETE` only ever names a slug from the add-on's own records.
3. **Contract.** `registration_value` can only return the four values; `registration` and `message` are recomputed
   on every write. Readers (`read_supervisor_state`, `mrp local status`) tolerate a missing, corrupt or wrongly typed
   file. The sync process is the single writer; `mrp` only reads and writes request files atomically (temp names
   start with `.` and are skipped by the reader).
4. **Shell.** `fake_field` uses `eval` on expressions that are constants of the script (arguments travel separately);
   that is acceptable in a test harness. Sentinel tokens and throw-away hashes appear in `docker` argv, which is the
   Phase 1 pattern and harmless for random test values.
5. **Personal data.** The repository owner in `config.yaml` (`image:`, `url:`) is on unchanged lines and is the
   public identity of this repository.

## Narrative Findings (AI reviewer)

## Warnings

### WR-01: A rotation rolls back after an add without an HTTP answer, leaving an unrecorded store repository

**Classification:** WARNING
**File:** `marketplace-repo-proxy/app/registration.py:480-491` (with `marketplace-repo-proxy/app/supervisor.py:195-202`)
**Issue:** `_rotate` treats every result that is neither `ok` nor `duplicate` as "the add did not happen" and calls
`undo_retire`, which drops the new `local` entry and its link. For a result with `status == 0` (`timeout`, or
`unreachable` after the request was sent, for example a reset connection or an incomplete response body) this is not
known: the Supervisor runs the add under `asyncio.shield` and finishes it after the client gave up
(`02-RESEARCH.md`, "`POST /store/repositories`": "on timeout, re-`GET` before retrying"). The registration pass
handles this case correctly; the rotation does not.

Reproduced: after a rotation whose add answered `timeout` while the store accepted the URL, the request result is
`failed`/`add_failed`, the store lists both slugs, and `supervisor.json` records only the old one. The new hash is
discarded, so no later pass can recompute or report the new slug. The result is a store repository that points at a
revoked URL, is not listed as a leftover and cannot be removed with `mrp local remove`. The Supervisor logs a failed
pull for it at every store reload until the operator removes it by hand.

**Confidence:** high for the code path; the Supervisor behaviour (`shield`) is taken from `02-RESEARCH.md` and was not
verified against a live Supervisor.
**Fix:** Do not roll back on an ambiguous result. Confirm with a fresh store list (the list fetched at line 461 is
currently only a reachability probe and its content is discarded):

```python
if not (result.ok or result.duplicate) and result.status == 0:
    check = self._store_slugs()  # one GET; None when the list is unavailable
    if check is not None and new_slug in check:
        result = CallResult(True, 200)  # the Supervisor finished the add
    elif check is None:
        # unknown: keep `local.{old}` and the new `local`; the next pass decides by presence (see WR-06)
        return "failed", "add_unconfirmed"
if not (result.ok or result.duplicate):
    self.access.undo_retire(...)
```

### WR-02: The recorded store slug is overwritten before the orphan check has compared it

**Classification:** WARNING
**File:** `marketplace-repo-proxy/app/registration.py:151-165`, `:183-186`, `:268-276`, `:287-293`
**Issue:** `_report_orphaned` is the only place that turns "a slug I recorded is still listed but is no longer mine"
into an `orphaned` leftover. Three paths replace the recorded slug without running that comparison, after which the
old slug is gone from the state for good:

1. `_list_failed` (lines 157-165) writes the freshly computed slug and keeps `in_store` from the old one. After a
   hostname change with a failing first store list (for example a Supervisor that still answers
   `System is not ready`), the state then claims the new URL is in the store, the next pass adds it, and
   `before.store_slug` already equals the new slug.
2. The early return (lines 183-186) writes `store_slug=None` for every repository when no `local` entry exists and
   nothing wants a registration, without a store list.
3. `_register_one` for a repository that does not want a registration writes `store_slug=None` when the entry is
   gone (lines 287-293), and `_report_orphaned` then returns because `current` is not a string (line 275).

Reproduced for (1) and (2): hostname change plus one failed list, and a missing `local` entry (hand edit, or
`access.json` moved to `.corrupt`) in a cycle whose sync is not `ok`. In both cases the old store repository stays
listed, `leftovers` stays empty and the registration ends as `registered`. This contradicts DOCS.md:153-157 ("reports
the old store repository as an `orphaned` leftover") and Pitfall 6 of the research. 02-04-SUMMARY deviation 2 fixed
the same loss for the exception handler only.
**Fix:** Keep a recorded slug until it was compared against a store list:

```python
# _list_failed: no list, so no new facts about the slug
recorded = current.get("store_slug")
keep = isinstance(recorded, str) and _SLUG_RE.fullmatch(recorded)
slug, masked = (recorded, current.get("masked_url") or "") if keep else self._masked(spec, entries[spec.key])

# register_pass: a recorded slug without an entry needs the list, so it must not take the early return
dangling = any(entries[s.key] is None and isinstance(before[s.key].get("store_slug"), str) for s in specs)

# _report_orphaned: a missing current slug differs from the recorded one too
if current == recorded or self._has_leftover(recorded):
    return
```

### WR-03: Facts of unconfigured repositories are never refreshed; `registration` can stay `error` or `missing`

**Classification:** WARNING
**File:** `marketplace-repo-proxy/app/supervisor_state.py:139-146`, `:224-229`;
`marketplace-repo-proxy/app/registration.py:212`, `:341-349`
**Issue:** The writer carries `in_store`, `error` and `error_status` of a repository that is no longer configured
(`_carry`, called at line 228). The pass loops over `self.options.repositories` only (line 212); for unconfigured
entries `_resolve_gone` can only drop them once their slug is gone. While the store repository is still listed,
nothing ever updates these facts.

Reproduced: a registered repository gets `error: unreachable` in one cycle (`_list_failed` keeps `in_store: true`),
then it is removed from `repositories` and the add-on restarts. From then on the entry is `configured: false`,
`registration: error`, `message: "The Supervisor is unreachable"`, on every pass, although the Supervisor answers
and the slug is listed. With a carried `in_store: false` the value is `missing` with the message "Not in the store
yet; added after the next successful sync". Both contradict D-32 and DOCS.md:529 (removed from `repositories` while
still listed means `leftover`), which is the value Phase 3 renders.
**Fix:** Refresh unconfigured entries from the same store list, and do not carry an error for them:

```python
# register_pass, after `present` is known
for repository in self.state.unconfigured_repositories():
    current = self.state.repository(repository) or {}
    slug = current.get("store_slug")
    self.state.set_repository(repository, in_store=slug in present, error=None, store_slug=slug,
                              masked_url=current.get("masked_url") or "", configured=False)
```

In `SupervisorStateWriter.__init__`, reset `error` and `error_status` of an entry created with `configured=False`.

### WR-04: A refused removal of the current registration leaves a leftover that never clears and is later deleted

**Classification:** WARNING
**File:** `marketplace-repo-proxy/app/registration.py:298-300`, `:535-539`, `:582-593`, `:596`
**Issue:** With `register_local: false`, a refused `mrp local remove` records a leftover for the **current** slug
with `user: "local"` (lines 582-593). When the operator then turns `register_local` back on (the natural reaction
to a refusal), `_register_one` finds the slug listed and reports `in_store: true` (lines 298-300), but nothing drops
the leftover: `_resolve_gone` only acts on slugs that are no longer listed.

Reproduced: the repository stays `registration: leftover` with the message "1 old store repository left (in_use);
see mrp local status" on every pass, although its only store repository is the current, working one. A later
`mrp local remove` (with `register_local: true`) takes that leftover as a retry target (lines 535-539), sends
`DELETE` for the current slug and revokes the `local` entry (line 596). The next pass creates a new hash and
registers a new store repository. This contradicts DOCS.md:218-219 ("It removes the current registration only when
`register_local` is `false` or the repository is no longer in `repositories`").
**Fix:** A leftover that names the current registration of a repository that wants one is no leftover:

```python
# _register_one, in the `slug in present` branch and after a successful add
if any(i["store_slug"] == slug and i.get("user") == LOCAL_USER for i in self.state.leftovers(spec.slug)):
    self.state.drop_leftover(slug)
```

In `_remove`, skip a leftover whose slug equals `current["store_slug"]` unless `removes_current` is true.

### WR-05: An owed store reload is lost when the process stops between the status write and the reload decision

**Classification:** WARNING
**File:** `marketplace-repo-proxy/app/sync.py:219-223`; `marketplace-repo-proxy/app/registration.py:619-627`, `:660-664`
**Issue:** A head change exists only in memory (`StatusWriter.head_changes`), while the new head is written to
`status.json` at once. `reload.pending` is persisted only when `request_reload` defers a reload or `_send_reload`
has an answer. In between, the owed reload is not durable:

- `run_cycle_once` skips `after_cycle` when `stop` is set (sync.py:219), for example an add-on restart or update
  that arrives while a later repository of the same cycle is fetched.
- `after_cycle` runs the whole registration pass first (registration.py:624; a `POST` add can take up to 180 s),
  and an exception from the pass skips the reload decision.
- `_send_reload` sets `reload_pending` in memory only (line 663) before a call that can block for 300 s.

After the restart the carried head equals the served head, so there is no head change and no pending flag: the
Supervisor sees the upstream change only at its own reload (about every 3 hours). MRP-09 and DOCS.md:169
("A deferred reload survives a restart") hold for the deferred case only.
**Confidence:** high (code reading); impact is a delayed update, not a wrong state.
**Fix:** Persist the intent before any slow or failing step:

```python
def after_cycle(self, status_doc, head_changes=frozenset()):
    in_store_before = {...}
    if {key.lower() for key in head_changes} & in_store_before:
        self.reload_pending = True
        self.state.set_reload(pending=True)   # durable before the pass and before the call
    self.register_pass(status_doc)
    if self.reload_pending:
        self.request_reload()
```

In `run_cycle_once`, record the pending flag also when `stop` is set (a cheap state write, no Supervisor call).

### WR-06: Recovery of an interrupted rotation revokes the old URL before the new one is in the store

**Classification:** WARNING
**File:** `marketplace-repo-proxy/app/registration.py:214-215`, `:248-266` (remnant created at `:476`, add at `:481`)
**Issue:** `retire_and_replace` writes `local.{old slug}` and the new `local` entry before the add (line 476). A
process that dies during the add (it can take up to 180 s) leaves this pair with the new URL **not** in the store.
The next pass calls `_revoke_interrupted` first (line 214), which revokes the old URL unconditionally, and only then
`_register_one` (line 215). If that add fails, or the repository does not want a registration in that cycle (its
sync is not `ok`, or `register_local` was turned off), the only store repository now points at a revoked URL and no
working URL is registered, for as long as the add keeps failing. The normal rotation path rolls back in exactly
this situation (lines 488-491) and D-09 requires "add first"; the recovery path does neither. DOCS.md:252 describes
the remnant as "stopped between the switch to the new URL and the revoke of the old one", which is only one of the
two possible states.
**Fix:** Decide by presence, with the store list the pass already has:

```python
new = self.local_entry(spec)
new_slug = store_slug(self.local_url(spec, new["hash"])) if new else None
if new_slug in present:
    ...revoke the retired entry, record `interrupted` while its slug is listed (as today)
else:
    self.access.undo_retire(spec.slug, LOCAL_USER, user, specs=self.options.repositories)  # nothing was switched
```

This also gives WR-01 a safe "unknown" outcome: leave the pair in place and let the next pass decide.

### WR-07: Verify script: the "no token in lighttpd / app.watch" check passes when the environment cannot be read

**Classification:** WARNING
**File:** `internal/verify-marketplace-repo-proxy.sh:1159-1168`
**Issue:** The inner script ends with `|| true`, so it always exits 0, and the `|| fail "cannot read ..."` at line
1165 can never fire. When `/proc/$1/environ` cannot be opened (the PID from line 1146-1148 is gone because s6
restarted the service, or the read is refused), the redirection fails, the first pipeline prints nothing and
`grep -cF` prints `0`. `hits` is then `"0"` and the script prints `✓ ... no SUPERVISOR_TOKEN, no HASSIO_TOKEN`.
Reproduced with `dash` and `bash` for a non-existent PID. The positive control at line 1156 covers the sync PID
only, so it does not prove that these two files were read. Step (14) does the same check correctly (lines 877-878).
**Confidence:** high for POSIX shells; not run inside the image (busybox `ash`), because Docker is out of bounds
for this review.
**Fix:** Read first, fail on a read error, then search (the host needle file still exists at this point):

```bash
env="$(docker exec --privileged "${PROXY}" cat "/proc/${pid}/environ" | tr '\0' '\n')" \
    || fail "cannot read ${name}'s environment"
[ -n "${env}" ] || fail "${name}'s environment is empty"
if grep -qE '^(SUPERVISOR_TOKEN|HASSIO_TOKEN)=' <<<"${env}" || grep -qF -f "${NEEDLES_SUP}" <<<"${env}"; then
    fail "${name}'s environment holds SUPERVISOR_TOKEN, HASSIO_TOKEN or the sentinel"
fi
```

## Info

### IN-01: Retired entries are recognised by label only; reserved labels cannot be revoked by `mrp` for foreign entries

**Classification:** INFO
**File:** `marketplace-repo-proxy/app/registration.py:236-243`, `:259`; `marketplace-repo-proxy/app/access.py:225-226`
**Issue:** `_retired_entries` returns every access entry whose user matches `local.{8 hex}`, whatever its `source`
and whether it has the `retired` field. The pass revokes each of them with `system=True`. Reproduced: an entry
`local.0a1b2c3d` with `source: "cli"` (a hand edit, or a user created with 0.1.0-1, which reserved only `local`)
is revoked by the next pass without a request. Conversely, a non-system entry named `local.*` or `LOCAL` can no
longer be revoked with `mrp users revoke` (`user_reserved`) and is not touched by `mrp local remove`; only a hand
edit removes it.
**Fix:** Require `entry.get("source") == "system"` and a string `retired` field in `_retired_entries`. Optionally
let `mrp users revoke` remove a reserved label whose entry is not `source: "system"`.

### IN-02: `requests[]` and the identity of unconfigured entries are carried from the previous file unvalidated

**Classification:** INFO
**File:** `marketplace-repo-proxy/app/supervisor_state.py:147-148`, `:173-176`, `:227`, `:240`
**Issue:** The writer validates carried `leftovers[]`, `reload` and `masked_url` field by field, so that a previous
file can never seed a full hash (02-01 to 02-03 deviations). `requests[]` is copied with `copy.deepcopy` after an
"is a dict" check only (the test `test_carried_leftovers_and_requests_are_type_checked` asserts the length, not the
fields), `store_slug` of a repository is carried as any string, and the `repository` of an unconfigured entry is
taken verbatim. The module claim "never a full access hash" (line 4) therefore depends on the previous file for
these three places. The file is the process's own output with mode 0600, so this is consistency, not exposure.
**Fix:** Rebuild carried request items from the six documented keys with type checks and `sanitize`, carry
`store_slug` only when it matches `_SLUG_RE`, and accept an unconfigured `repository` only when `parse_repository`
accepts it.

### IN-03: Documentation and docstrings that do not match the code

**Classification:** INFO
**File:** `marketplace-repo-proxy/app/supervisor_state.py:8`, `:274-277`; `marketplace-repo-proxy/DOCS.md:149-152`,
`:187-188`, `:627`
**Issue:**

- `supervisor_state.py:8` says each object "starts with `repository`, `registration`", and `_render` builds that
  order (lines 274-277). `atomic_write_json` writes with `sort_keys=True`, so the file is alphabetical, as
  DOCS.md:453 states correctly. The ordering code has no effect on disk (02-01-SUMMARY deviation 4 noted this; the
  docstring was not updated).
- DOCS.md:149-152 promises "one warning when the failure starts". The registration warnings are indeed logged once,
  but the client logs `supervisor GET /store/repositories: unreachable` (or `supervisor call refused:
  token_missing`) at warning level in every cycle (`app/supervisor.py:152`, `:173-175`).
- DOCS.md:627 describes `leftovers[].user: local` as "removal refused or failed". A failed (not refused) removal
  of the current registration records no leftover (`app/registration.py:594-595`).
- DOCS.md:187-188 says the call without `--yes` "prints only the warning and `error: confirmation_required`";
  `app/cli.py:325-326` also prints `rerun with --yes to rotate`.

**Fix:** Correct the four texts (or log the repeated client line at info level after the first failure).

### IN-04: `mrp local` requests wait forever when store registration is disabled; `created` is never read

**Classification:** INFO
**File:** `marketplace-repo-proxy/app/sync.py:305-310`; `marketplace-repo-proxy/app/cli.py:257-259`;
`marketplace-repo-proxy/app/registration.py:412-418`
**Issue:** When the `Registrar` cannot be constructed, the sync loop runs without it and nothing ever reads the
request directory. `mrp local remove` and `mrp local rotate --yes` then print `queued: {id} (the sync process is
busy; ...)` and exit 0, and the request stays until the container is recreated. A request also has no expiry: the
required key `created` is checked to be a string and never used, so a rotation queued behind a long cycle runs
whenever the loop gets to it, however late.
**Fix:** Let `mrp local` report a distinct state when `supervisor.json` is missing or older than the request by
more than the wait time, and let `_read_request` reject a request whose `created` is older than a bound (for
example one sync interval) with the code `expired`.

### IN-05: A 2xx answer that is not the Supervisor envelope is logged at info level

**Classification:** INFO
**File:** `marketplace-repo-proxy/app/supervisor.py:173-175`
**Issue:** The log level depends on the HTTP status only. A 200 without a valid envelope (`_parse` returns
`ok=False`) is logged as `INFO supervisor GET /store/repositories: 200`, while the caller treats it as
`store_list_unavailable`. The log then shows a successful call next to a failure warning.
**Fix:** `level = logging.INFO if result.ok else logging.WARNING`, and log `200 (invalid body)` for that case.

## Disposition

Recorded 2026-11-29 after three fix runs on `feat/marketplace-repo-proxy-p2`. The table covers this review, the
independent Codex review (`02-REVIEW-CODEX.md`, IDs H1-H3, M1-M6, L1) and the Codex verification of the fix runs
(`02-REVIEW-CODEX-FIXES.md`: IDs F1-F5, and the section "Round 2"). All fix scopes were approved by the user; every
code fix has its own commit with a test that failed before the change. The third run was the last one: what is still
open is listed as deferred or as a remaining risk.

| This review | Codex | Disposition | Commit | What was done |
| --- | --- | --- | --- | --- |
| WR-06 | H1 | fixed | `57259ce` | The pass settles an interrupted rotation by presence: a listed new URL completes it, a missing one is added first, a rejected add rolls back. The old slug is recorded as a leftover before its URL is revoked, in the pass and in the rotate request. New request code `rotation_pending`. |
| WR-01 | H2 | fixed | `299dabe` | An add without an answer is an unknown outcome: the store list is read again, a listed URL continues the rotation, otherwise both entries stay and the next pass settles it. New request code `add_unconfirmed`. Only an answered rejection rolls back. |
| WR-04 | H3 | fixed | `fd2cb66` | A leftover that names the registration a repository wants and has is dropped; a remove request skips the current slug unless the current registration may be removed; a label is revoked only while it still is that store repository. |
| WR-02 | - | fixed | `aa1c2e7` | A failed list keeps the recorded slug, a recorded slug without a `local` entry forces the list, a missing current slug counts as different in the orphan check. |
| WR-03 | M6 | fixed | `6a17d8e` | Unconfigured repositories are refreshed from every successful list; their carried error is dropped at start. |
| WR-05 | M5 | fixed | `e1833dd` | `reload.pending` is written right after the record of a moved head, before the pass and before the reload call; a failing pass no longer skips the reload decision. |
| IN-01 | M4 | fixed (first part), won't fix (second part) | `6d8457e` | Only `source: system` entries with the `retired` stamp count as rotation remnants. Won't fix: a label `local.*` of a non-system entry cannot be revoked with `mrp users revoke`. The add-on has one user and no such legacy labels; the workaround is a hand edit of `/data/access.json`. |
| WR-07 | - | fixed | `dc979b7` | The environment check of the verify script reads first and returns clean, token or unreadable; two controls prove it in every run. |
| - | M2 | fixed | `d4f415b` | `supervisor.last_error`, `reload.message` and `leftovers[].message` hold fixed codes and fixed texts only; carried Supervisor text is dropped. Tested with an echoed token-shaped sentinel. |
| - | L1 | fixed | `25269fe` | A failed explicit DELETE records an `error` leftover; the next store list resolves an unclear outcome. |
| IN-03 | - | fixed | `4296ab5` | Three texts corrected (docstring key order, warning count, output without `--yes`). The fourth item (`leftovers[].user` for a failed removal) became true with `25269fe`. |
| IN-05 | - | fixed | `4df1ead` | The client log level follows the outcome; a 2xx without the envelope is a warning. |
| - | M1 | documented | `5db4df6` | DOCS.md security notes: a refused removal puts the full store URL into the Supervisor log and diagnostics report; how to avoid it and what to do after it. No code change. |
| - | M3 | deferred | - | Slug-only matching (32-bit digest) without a `source` check. Needs a persisted full-strength identity of the store URL; not in this fix run. |
| IN-02 | - | deferred | - | `requests[]`, `store_slug` and the name of unconfigured entries are carried from the previous file without field validation. |
| IN-04 | - | deferred | - | `mrp local` requests stay queued when the Registrar could not be constructed; `created` is never used as an expiry. |
| open point 1 | F1 | fixed | `7add8cd` | The candidate of a rotation is written to `rotations[]` before the add is sent, independently of the access labels. The pass completes the rotation when the store lists the candidate, keeps both URLs serving otherwise (also with `register_local: false` and after a rejected repeat), and rolls back only two sync intervals after the start and with a fresh list that lacks the candidate. A candidate that nothing serves any more becomes an `interrupted` leftover when it lands late. |
| - | F2 | fixed | `04785ae` | An unconfigured repository keeps its row while a leftover or a rotation record names it; a listed candidate becomes a leftover; an explicit removal targets each slug with the label that is that store repository, so both URLs are revoked. No automatic DELETE. |
| open point 3 | F3 | fixed | `f10d51d` | The status writer calls its head-change hook before its own write: `reload.pending` is durable before the new head. A stop between the two writes leaves the old head, so the change is seen again. Regression test with the stop injected between the two writes. |
| - | F4 | fixed | `a140af1` | A leftover is recorded with `revoked: false` and flipped after the revoke; every start and pass sets the flag from the access state. |
| - | F5 | deferred to Phase 3 | - | A pending rotation is not shown by `mrp local status`. The management page of Phase 3 shows it; the data is in `rotations[]` of `/data/supervisor.json`. |
| - | - | documented | `82d0dfd` | CHANGELOG.md, section 0.1.0-2: request codes `add_unconfirmed` and `rotation_pending`, fixed codes and texts in `supervisor.json`, `error` leftover of a failed explicit removal. No version bump. |
| - | F1, round 2 (high) | fixed | `6142c14` | The rotation record holds `last_attempt`. The rollback deadline is two sync intervals after the latest add; the add is repeated only within two intervals after the start and never while the latest one may be in flight for the client (180 s). A given-up candidate keeps a tombstone: a slug that appears in a later list becomes an `interrupted` leftover that `mrp local remove` targets; the tombstone is dropped then, or when a list shows the slug absent seven days after the rollback. The boundary test goes through the late commit and the next successful list. |
| - | round 2, low 1 | fixed | `d9a4ef9` | The `missing` row of an unconfigured repository says `No longer configured; not in the store` instead of promising an add. |
| - | round 2, low 2 | deferred | - | A failed write of the reload debt is caught and logged; the new head is then still written, and a stop before the next pass can lose that reload. |
| - | round 2, low 3 | deferred | - | The `revoked` flag of a leftover follows the access entry, not the serving link. If the entry is written and the unlink fails while the process survives, a later pass marks a link revoked that still serves until the next tree reconcile. |

Verification of the fix run:

- First run: `pytest` passed with 477 tests (436 before the run); `internal/verify-marketplace-repo-proxy.sh` passed
  (160 checks, 0 failures) on an image built from the tree at `4df1ead` plus the verify-script change of `dc979b7`.
- Second run: `pytest` passed with 496 tests; `internal/verify-marketplace-repo-proxy.sh` passed (160 checks,
  0 failures) on an image built from the tree at `82d0dfd`.
- Third run: `pytest` passes with 502 tests, repeated three times without a flaky result;
  `internal/verify-marketplace-repo-proxy.sh` passes (160 checks, 0 failures) on an image built from the tree at
  `d9a4ef9`, which holds every code change of all three runs.

The three open points of the first run are closed: the rollback of an open rotation is time-bound (F1), the reload
debt is written before the head (F3), and the second part of M4 is decided as won't fix.

Remaining risks after the third run:

- The deadlines of an open rotation and of a tombstone use the wall clock. A clock that jumps forward between the
  latest add and the next pass ends the wait early; the tombstone then still catches a late commit, unless the jump
  exceeds seven days.
- A candidate that commits more than seven days after its rollback is not noticed. The Supervisor gives no bound
  for an add it still runs; seven days is the agreed retention.
- The add is repeated only during the first two sync intervals of a rotation, so that the deadline cannot move
  forever. A rotation whose first add was lost and whose repository only syncs `ok` later than that is rolled back
  and has to be requested again.
- How the Supervisor treats a second add of the same URL while the first one still runs is not verified against a
  real Supervisor; the add-on no longer acts on a rejection of that repeat.
- `rotations[]`, `tombstones[]` and the row of an unconfigured repository with `store_slug: null` are additions to
  `/data/supervisor.json`; Phase 3 was built before them and should be checked against them.
- Nothing ran against a real Supervisor. The live E2E (02-07) should include one rotation.

---

_Reviewed: 2026-11-29T19:43:11Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_

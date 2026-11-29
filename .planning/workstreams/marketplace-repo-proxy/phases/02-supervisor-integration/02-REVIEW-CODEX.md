# Phase 2 independent code review

Scope was `origin/main...HEAD` on `feat/marketplace-repo-proxy-p2`, including the Supervisor API and state, access
and sync integration, CLI, verification shell changes, and Phase 2 plans and documentation.

| Critical | High | Medium | Low |
| ---: | ---: | ---: | ---: |
| 0 | 3 | 6 | 1 |

## High

### H1. Interrupted rotation can revoke the only working store URL

- **Location** `marketplace-repo-proxy/app/registration.py:214`, `:248`, `:475`, `:494`.
- **Failure scenario** The add-on stops after writing the new access entry and before the Supervisor completes its
  add. On restart, the registration pass revokes the retired URL before it checks or adds the replacement. If the
  replacement is rejected, or sync cannot fetch the upstream repository, old installations lose their only working
  URL. A second crash window exists after the new state is written and before the old DELETE or leftover write.
  At that point the old slug survives in neither access state nor the current registration, so recovery may lose it.
- **Suggested fix** Persist the rotation intent with both identities before changing access. Recover using the store
  listing and the pending operation. Keep the old URL serving until the replacement is confirmed, then persist the
  old slug as pending cleanup before revocation. Test interruptions on both sides of the POST and DELETE.

### H2. Rolling back an ambiguous POST can leave a dead registration

- **Location** `marketplace-repo-proxy/app/registration.py:480` and `:488`.
- **Failure scenario** The Supervisor shields the add from client cancellation, as documented in
  `02-RESEARCH.md:312`. If the client times out after the clone and before the response, the proxy removes the new
  access link and reports `add_failed`. The Supervisor can retain the new store entry. The next pass sees the old
  URL as current and has no record of the candidate, so it cannot report or clean up the dead URL.
- **Suggested fix** Treat transport failures as an unknown outcome. Keep both links and durably record the candidate
  until reconciliation can confirm the outcome. A single immediate GET showing the candidate absent can race a
  still-running add. Add a test where the fake commits the new repository after the client times out.

### H3. An old refusal can bypass the guard on removing an active registration

- **Location** `marketplace-repo-proxy/app/registration.py:535`, `:540`, `:577`, and `:596`.
- **Failure scenario** Disable registration and request removal while an add-on is installed. The refusal stores a
  leftover for the current slug with user `local`. Re-enable registration and uninstall the add-on. A later
  `mrp local remove` processes that leftover even though the current-removal guard disallows it. It deletes the
  active registration and revokes the current hash. The next sync can register a new slug with a different identity.
- **Suggested fix** Reconcile old refusal records against the current identity when registration is re-enabled.
  Exclude the active slug from removal targets when registration is enabled, including when it appears in leftovers.
  Require the target identity to match the access entry before revoking a label.

## Medium

### M1. Refused DELETE can expose the full capability URL in Supervisor logs

- **Location** `marketplace-repo-proxy/app/registration.py:499` and `:579`;
  `.planning/workstreams/marketplace-repo-proxy/phases/02-supervisor-integration/02-RESEARCH.md:341`.
- **Failure scenario** The pinned Supervisor source described in the research includes the full repository source
  in its installed-app refusal, logs that exception server-side, and can capture it when diagnostics are enabled.
  Client redaction happens after that point. For explicit removal the refused URL still serves, so the log can
  contain a usable credential for the private mirror.
- **Suggested fix** Document the server-side exposure and pursue redaction in the Supervisor. If the supported API
  permits it, check for installed dependents before sending DELETE to avoid the common refusal path. Keep the
  Supervisor refusal handling for races between the check and the DELETE.

### M2. Supervisor response text can persist credentials outside the log redactor

- **Location** `marketplace-repo-proxy/app/supervisor.py:100` and `:126`;
  `marketplace-repo-proxy/app/registration.py:196`, `:589`, and `:676`.
- **Failure scenario** `mask_text` and `sanitize` mask access-hash shapes but do not scrub arbitrary bearer tokens
  or GitHub PATs. Exact-value redaction is attached to the logging handler. If an upstream error envelope echoes a
  credential in its message, the text can reach `supervisor.last_error`, `reload.message`, or a leftover message
  in `/data/supervisor.json`. The fixed `repositories[].message` templates are unaffected.
- **Suggested fix** Persist fixed codes and messages for Supervisor errors throughout the state document. Classify
  refusals from the response in memory and use fixed log messages, or scrub known secret forms before truncating
  any text used for diagnostics. Test an error envelope that echoes a sentinel credential.

### M3. Slug-only matching can adopt or remove someone else's store repository

- **Location** `marketplace-repo-proxy/app/registration.py:205`, `:298`, `:309`, `:467`, and `:558`.
- **Failure scenario** Custom store slugs are 32-bit URL digests. If a different source occupies the same slug,
  registration treats it as the proxy's URL and a 409 is treated as a successful add. A later remove can delete the
  unrelated entry if the Supervisor allows it. Rotation also uses the recorded old slug without checking the
  listing it just fetched.
- **Suggested fix** Check the Supervisor's `source` against the expected URL before adopting a registration or
  deleting it, and verify duplicates with a fresh listing. For cleanup after revocation, persist a full-strength
  digest of the normalized source so the identity can be checked without storing the capability URL.

### M4. Phase 2 can revoke or strand a legitimate Phase 1 `local.*` user

- **Location** `marketplace-repo-proxy/app/access.py:56` and `:225`;
  `marketplace-repo-proxy/app/registration.py:236` and `:259`.
- **Failure scenario** Phase 1 reserved only `local`. A previously valid CLI label like `local.deadbeef` now
  looks like a rotation remnant and is revoked at the first successful store check regardless of source. Other
  existing `local.*` users keep serving but their owners can no longer revoke them through the CLI.
- **Suggested fix** Identify remnants with system ownership and rotation metadata. Preserve management of existing
  non-system labels through an ownership check under the access lock, or migrate them without changing their
  hashes. Keep the reservation for newly created labels.

### M5. A restart can lose a store reload owed for a synced commit

- **Location** `marketplace-repo-proxy/app/status.py:165`;
  `marketplace-repo-proxy/app/sync.py:217`;
  `marketplace-repo-proxy/app/registration.py:624` and `:660`.
- **Failure scenario** The new head is persisted to `status.json` before registration and reload. If the add-on
  stops during the registration pass or during the first reload call, the reload debt has not been persisted.
  On restart the head matches the saved value, so the next cycle sees no change and the Supervisor can stay stale
  until its scheduled reload or another upstream commit.
- **Suggested fix** Track the served revision the store has observed separately from the latest fetched revision.
  Persist outstanding reload work before issuing the request and clear it only after success. Test restart both
  before and during the call without a second upstream change.

### M6. An unconfigured repo can retain stale registration facts indefinitely

- **Location** `marketplace-repo-proxy/app/supervisor_state.py:224`;
  `marketplace-repo-proxy/app/registration.py:341`.
- **Failure scenario** A registered repository gets a list error, then the operator removes it from options and
  restarts. The writer carries the old error. A successful listing that still contains the slug causes
  `_resolve_gone` to skip the entry, so Phase 3 keeps seeing `error` after recovery instead of `leftover`.
  A shielded add that ultimately succeeds after a client error can similarly leave stale `in_store: false`.
- **Suggested fix** Reconcile unconfigured entries from each successful listing. When their source is confirmed,
  set `in_store` true and clear the stale error so the normal renderer produces `leftover`. Exercise the
  transition from a list error through options removal and a successful restart.

## Low

### L1. Explicit removal failures can leave no actionable leftover reason

- **Location** `marketplace-repo-proxy/app/registration.py:579` and `:594`.
- **Failure scenario** If DELETE of a disabled current registration times out or returns a non-refusal error,
  the request reports `remove_failed` but no leftover entry is created or updated. Phase 3 may show the
  registration simply as `registered` with no indication of the failed cleanup. A previous `in_use` reason can
  also remain after a different failure.
- **Suggested fix** Record an `error` leftover for an unsuccessful explicit DELETE, retaining the verified source
  identity and revocation state. Resolve ambiguous results against the store listing on the next pass.

## Verification

Static review only. `git diff --check origin/main...HEAD` and Bash syntax validation of the changed verify
script passed. Review of the added lines and commit messages found no apparent personal hostnames, non-fixture
IP addresses, email addresses, personal names, or real tokens. Runtime behavior and the production E2E remain
unverified by this review.

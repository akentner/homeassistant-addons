# Phase 2 fix verification

Reviewed `aab7765..e3c4e7a` against the original Codex findings and the disposition in `02-REVIEW.md`.
The current suite passed all **477 tests**. The targeted comparisons below use the test files from each fix commit
against the production code from that commit and its immediate parent. These comparisons and the additional
fake-Supervisor probes ran in temporary snapshots. `git diff --check aab7765..HEAD` also passed.

## Verdicts

| Finding | Verdict | Verification |
| --- | --- | --- |
| H1 | **Fixed** for the two original interruption paths | Recovery confirms the replacement before revoking the old link, and both recovery and normal rotation record the old slug before revocation and DELETE. Seven of nine selected tests fail on the parent and all nine pass with the fix. The pre-revoke state reports revocation too early, and recovery skips removed options entries. See F2 and F4. |
| H2 | **Partially fixed** | A timeout, unreachable result or invalid 2xx triggers a fresh GET. Both links survive when GET cannot confirm the add. All four targeted cases fail on the parent and pass with the fix. A later recovery pass can still discard an unresolved candidate. See F1 and F2. |
| H3 | **Fixed** | Normal registration clears the old refusal, remove skips the recorded current slug while registration is enabled, and cleanup checks the current hash before revoking `local`. All four targeted tests fail on the parent and pass with the fix. Slug-only Supervisor identity matching remains the separate M3 issue. |
| M1 | **Fixed as a docs note** | `marketplace-repo-proxy/DOCS.md:721` now describes Supervisor logs and diagnostics, which refused URL can still serve, and how to avoid the refusal or respond to exposure. Supervisor behavior still exposes the URL. The doc-only change has no runtime regression test. |
| M2 | **Fixed** | `supervisor.last_error` is a fixed code or null. `reload.message` and `leftovers[].message` remain strings with fixed messages or an empty string. Restart drops carried free text and preserves recognized messages. All three targeted tests fail on the parent and pass with the fix. No regression in the D-28/D-29 repository status and message fields. |
| M4 | **Partially fixed** | Recovery checks both system ownership and the retirement stamp. The legacy user's link survives with the fix and is revoked on the parent. Explicit CLI revocation of existing non-system `local.*` labels still fails. See `marketplace-repo-proxy/app/access.py:225`. |
| M5 | **Partially fixed** | Reload debt survives a stop during the store pass or reload once it has been recorded. All six selected tests fail on the parent and pass with the fix. Three parent failures are missing callback or API failures. The other three assert the missing on-disk state. The head and debt writes still leave a crash window. See F3. |
| M6 | **Fixed** for the reported stale facts | The writer clears the stale error at startup, and the successful listing refreshes `in_store` for unconfigured entries. Both targeted tests fail on the parent and pass with the fix. This refresh uses a single recorded slug and does not cover a pending rotation's second slug. See F2. |
| L1 | **Fixed** | A failed HTTP or transport DELETE records an `error` leftover, replaces an older refusal, and is resolved if the next list shows the slug gone. Three of four selected cases fail on the parent and all four pass with the fix. The fourth also verifies the fixed-message field from M2. |

## Request codes

- **`add_unconfirmed`** is recorded as `failed` and printed by the CLI with exit 1. The existing timed-out POST test
  checks that the request returns this code, both URLs keep serving, and a late commit is picked up by the next pass.
  The request result stays historical after recovery. The repository row can still say `registered` for the old URL
  while the add is pending. See F5.
- **`rotation_pending`** rejects a second rotation without an additional Supervisor call while a retired system
  entry exists. It is also stored as `failed` and printed with exit 1. The registrar test fails on the parent with
  `internal_error` and passes with the specific code. The CLI cases verify formatting of both codes through the
  generic error handler, which already accepts those strings.

## Remaining and new findings

### F1. High · Recovery can roll back a POST that is still running

- **Location** `marketplace-repo-proxy/app/registration.py:312`, `:322`, `:328`, and `:646`.
- **Failure** After an ambiguous add, a later list can still miss the candidate. If `register_local` is now off,
  recovery rolls back immediately. A subsequent answered rejection to a retry can also trigger rollback even
  though it establishes nothing about the first POST. The first shielded POST can finish after rollback, leaving
  a registered URL whose link and identity went away. A local fake probe reproduced this with registration disabled
  and the candidate committed after the recovery listing.
- **Fix** Persist whether the POST outcome is unknown independently of the retired label. Keep the candidate
  identity through settings changes or later retry failures and continue reconciling the earlier POST. Preserve
  the candidate URL while configured, or track any late registration as a leftover when serving has stopped.

### F2. Medium · Removing a repository from options strands a rotation candidate

- **Location** `marketplace-repo-proxy/app/registration.py:209`, `:213`, `:246`, and `:483`.
- **Failure** Rotation recovery iterates only configured repositories. If a candidate POST committed before a
  restart and that repository is removed from options, the unconfigured pass sees only the old recorded slug.
  A fake-Supervisor probe verified that explicit removal reports success, removes the old slug and drops the
  repository row, while the already registered candidate stays in the store without a leftover record.
- **Fix** Reconcile both identities of a retained rotation for unconfigured repositories. Record any listed
  candidate as a leftover and include it in explicit cleanup. Preserve the no-automatic-DELETE behavior.

### F3. Medium · A hard stop between two state writes still loses reload debt

- **Location** `marketplace-repo-proxy/app/sync.py:135` and `:145`;
  `marketplace-repo-proxy/app/registration.py:815`.
- **Failure** `writer.record()` durably replaces `status.json` before the callback writes
  `supervisor.json`. If the process stops between them, restart carries the new head, sees no head change,
  and has no pending reload. The added restart tests start after the debt has been recorded.
- **Fix** Keep a durable watermark for the revisions covered by the last successful reload, or persist reload
  debt before making the new head durable. Inject a stop at the boundary between these two writes in a regression test.

### F4. Low · The leftover can say revoked while the old URL still serves

- **Location** `marketplace-repo-proxy/app/registration.py:361` and `:662`.
- **Failure** Both paths persist `revoked: true` before calling access revocation. A stop just before revoke
  leaves the state claiming the leaked URL is revoked while its link exists. A fake test stopping immediately
  before the revoke confirmed both conditions.
- **Fix** Record the leftover with `revoked: false`, then mark it true after removing the link. On restart,
  reconcile the flag from the access state and link before reporting success.

### F5. Low · CLI status cannot distinguish a pending rotation from an ordinary registration

- **Location** `marketplace-repo-proxy/app/registration.py:652`;
  `marketplace-repo-proxy/app/cli.py:200`; `marketplace-repo-proxy/DOCS.md:200`.
- **Failure** The `add_unconfirmed` branch leaves the current repository row unchanged. The saved request is
  available in JSON, but `mrp local status` prints neither that request nor a pending-rotation indicator.
  The documented status check can show the same `registered` row before rotation and while both URLs are live.
- **Fix** Expose a pending-rotation field without expanding the four registration values, display it in
  `mrp local status`, and test the status output immediately after `add_unconfirmed`.

Docker, the repository verify scripts, and production Supervisor behavior were outside the verification run.

## Round 2

**Verdict: blocking.** Reviewed only F1–F4 over `e3c4e7a..26fb323`. All 496 tests and
`git diff --check e3c4e7a..26fb323` passed. A separate fake-Supervisor probe reproduced the blocker below.

| Finding | Verdict | Verification |
| --- | --- | --- |
| F1 | **Partially fixed** | The durable candidate survives a restart, disabling registration and an answered rejection of a retry. A retry near the rollback deadline can still land after the proxy discards the candidate. |
| F2 | **Fixed for the reported path** | A listed candidate for an unconfigured repository becomes a leftover and can be removed explicitly. The row survives a restart with `store_slug: null` while a rotation or leftover names it. Candidate tracking still shares F1's expiry rule. |
| F3 | **Fixed for a hard stop between writes** | The head-change hook precedes the durable head write. The tests cover the on-disk ordering and a stop between writes. |
| F4 | **Fixed for the reported interruption** | The pre-revoke leftover starts with `revoked: false`. Successful revoke flips it, and startup reconciliation corrects an interruption after access removal but before the flag write. |

### High · A late retry can outlive the rollback deadline

- **Location** `marketplace-repo-proxy/app/registration.py:356`, `:365`, and `:387`.
- **Failure** A pass can send another POST just before the two-interval deadline, while expiry stays anchored to
  the original `started`. When the retry's outcome is unknown, the next fresh GET can miss it and trigger rollback.
  A shielded POST may still commit afterwards. In the probe, a retry was sent one second before expiry, returned
  a timeout, and became visible after the next pass rolled back. The new URL no longer served, its rotation record
  and leftover were absent, and `mrp local remove` could not target it. The existing boundary test sends this same
  near-deadline retry but stops before simulating its late commit.
- **Fix** Stop resending while an earlier POST may be in flight, or persist a deadline tied to the latest attempt.
  If the server cannot guarantee a completion bound, retain a candidate record for late commits after rollback.
  Extend the boundary test through the next successful list after the late commit.

Lower-severity notes

- **Low** An unconfigured row kept only by an absent candidate can show the generic `missing` message promising a future add even though it is no longer configured. `marketplace-repo-proxy/app/supervisor_state.py:118`.
- **Low** A failed reload-debt write is caught and the new head can still be persisted. The retry within the same process usually covers it, but a stop before that retry can still lose debt. `marketplace-repo-proxy/app/sync.py:226`.
- **Low** Revoked-flag reconciliation checks access labels rather than the serving link. If the access document is written and unlink fails while the process survives, a later pass can mark a still-serving link revoked. `marketplace-repo-proxy/app/registration.py:539`, `marketplace-repo-proxy/app/access.py:233`.

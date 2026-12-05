---
gsd_state_version: "1.0"
milestone: v1.3
milestone_name: opentofu-bridge
current_phase: 23
current_phase_name: "coding-assistants: Claude Code + herdr (replaces tmux)"
current_plan: 9
status: Phase 22 gap-closure 22-04 executed (CR-01) — awaiting re-verification
stopped_at: "Phase 26 executed (13/13 plans), verification human_needed: live spike partial, PR pending"
last_updated: "2026-12-05T23:54:22.297Z"
state_head: 18d6b4887e92edbcd19885b2a5b089cf6c905304
progress:
  total_phases: 13
  completed_phases: 12
  total_plans: 43
  completed_plans: 42
  percent: 92
---

# Project State

## Project Reference

See: .planning/PROJECT.md (updated 2026-09-29)

**Core value:** Any upstream release is automatically reflected in the add-on within 24 hours — zero manual version
tracking. **Current focus:** Phase 22 complete (cups paperless-ngx upload, gap-closure) — re-verified 2026-10-03 (17/17 passed);
phases 09/10/14/20/21 are executed but have no VERIFICATION.md

## Milestone v1.0 — COMPLETE

All 3 phases shipped. Archived to `.planning/milestones/v1.0-ROADMAP.md`.

| Phase | Name                 | Status   | Completed  |
| ----- | -------------------- | -------- | ---------- |
| 1     | Quality Fixes        | Complete | 2026-04-03 |
| 2     | Auto-Update Workflow | Complete | 2026-04-04 |
| 3     | Meridian Add-on      | Complete | 2026-04-04 |

## Milestone v1.1 — COMPLETE

Roadmap: 3 phases (4-6). All phases complete.

| Phase | Name                             | Status   | Completed  |
| ----- | -------------------------------- | -------- | ---------- |
| 4     | Scaffold + Ingress Validation    | Complete | 2026-06-27 |
| 5     | Multi-Namespace + Dynamic Config | Complete | 2026-06-27 |
| 6     | Git Integration                  | Complete | 2026-06-28 |

## Milestone v1.2 — PLANNED

Roadmap: 1 phase (8), 4 plans in 4 waves. Source: GitHub Actions audit 2026-08-30. Requirements CI-01..CI-10.

| Phase | Name            | Status  | Completed |
| ----- | --------------- | ------- | --------- |
| 8     | CI/CD Hardening | Planned | —         |

Plans are strictly serial: 08-01, 08-02 and 08-03 all modify `.github/workflows/_build-template.yml`, so only one may
write per wave. 08-04 documents the end state and therefore runs last.

| Plan  | Wave | Blocked on user                                                              |
| ----- | ---- | ---------------------------------------------------------------------------- |
| 08-01 | 1    | no                                                                           |
| 08-02 | 2    | approval for an image-overwriting verification build; PR #39/#40 disposition |
| 08-03 | 3    | **yes** — Cloudflare service token + Access app + 2 GitHub secrets           |
| 08-04 | 4    | no                                                                           |

## Milestone v1.3 opentofu-bridge — PLANNING

Roadmap: 7 phases (9-15) + Phase 20 (litellm-addon overflow, added 2026-09-19; now listed in ROADMAP.md). 46 v1.3 requirements + 10 LITELLM-* mapped.
Source: `research/SUMMARY.md` + `REQUIREMENTS.md` + 2026-09-19 litellm design session. Status: roadmap approved;
Phase 9-12 shipped; Phase 20 just completed (4/4 plans). v1.3 runs in parallel with v1.2 Phase 8 gap-closure by explicit user decision.

| Phase | Name                                                   | Status                                 | Completed                                                                                                                                                 |
| ----- | ------------------------------------------------------ | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 9     | Bridge Foundation + Token Rotation Spike               | Complete                               | 2026-08-31 (plans 01-04; H-1 + §10 transcripts in `spike-transcripts/`)                                                                                   |
| 10    | Auth Layer + Structured Logging + Healthcheck          | Complete                               | 2026-08-31 (plans 01-03; live-HA verify deferred to Phase 14)                                                                                             |
| 11    | Bridge Read API                                        | Complete (code + unit tests)           | 2026-09-02 (plans 01-02; 16 new tests; live-HA verification deferred to Phase 14)                                                                         |
| 12    | Bridge Write API + Critical-Addon Safety + Concurrency | SHIPPED (12-01 + 12-02 + 12-03 landed) | 2026-09-04 (5 atomic commits: feat(12-01), feat(12-02)×2, feat(12-03), test(12-03); all 10 reqs operational end-to-end; race-clean; build/vet/gofmt pass) |
| 13    | Provider + Resource + Data Sources + Schema Handshake  | Complete                               | 2026-09-05                                                                                                                                                         |
| 14    | Real-HA End-to-End Verification + Operator Docs        | Complete (live-HA run deferred)        | 2026-09-05                                                                                                                                                         |
| 15    | CI Hardening + Provider Install Workflow               | Complete (release cut pending)         | 2026-08-31                                                                                                                                                         |
| 20    | litellm-addon (OpenAI-compatible API gateway)          | **Complete**                           | 2026-09-19 (plans 01-04; 21 commits ahead of origin/main; all 4 validators pass; DOCS.md + 4 verifier scripts + spike shipped; live-HA install deferred to operator runtime) |

Phase dependency graph enforces: 9 → 10 → 11 → 12 → 13 → 14 → 15 (strictly serial). The empirical SUPERVISOR_TOKEN
rotation spike (H-1 from PITFALLS) was the first deliverable of Phase 9; it is the lowest-confidence item blocking the
rest. Spike ran 2026-08-31 → `token_unchanged`; Phase 10 auth already implements defensive re-read-per-call (see
`internal/supervisor/client.go:84-91` — `RoundTrip → t.tokenFn()` reads `os.Getenv("SUPERVISOR_TOKEN")` on every
outbound request). D-18 RESOLVED with defensive design; conservative re-verification deferred (see Todos).

**v1.3 closure status:** 6 of 7 (originally planned) phases shipped end-to-end (`terraform-bridge/v0.3.0` + Provider `v0.3.0`); Phase 15 release cut pending v1.2 Phase 8 gap-closure Cloudflare-setup prerequisite (mechanically ready). Phase 20 (litellm-addon) is an additional completed phase added on 2026-09-19 — its release image (`ghcr.io/akentner/homeassistant-addons/amd64-litellm:0.1.0`) builds but has not yet been pushed to ghcr.io. Milestone closure call: `gsd-complete-milestone v1.3` after Phase 15 release + Phase 20 image push.

## Milestone v1.4 iac-runner — PLANNING

Roadmap: 4 phases (16-19), ~32 requirements. Source: conversation 2026-09-06 (research skipped). Continues in parallel
with v1.3 (Phase 15 release) and v1.2 (Phase 8 gap-closure).

| Phase | Name                                                      | Status      | Completed |
| ----- | --------------------------------------------------------- | ----------- | --------- |
| 16    | iac-runner Scaffold + Auth + State Backends + Healthcheck | In Progress | —         |
| 17    | Git Integration + Apply Job System                        | In Progress | —         |
| 18    | MQTT Discovery + HA Sensoren + Buttons                    | Planned     | —         |
| 19    | E2E Verification + DOCS + Operator Runbook                | Planned     | —         |

Phase dependency graph: 16 → 17 → 18 → 19 (strictly serial in initial plan; 17 + 18 are conceptually independent and may
parallelize after Phase 16 stabilises the contracts).

## Current Position

Current Plan: 9
Total Plans in Phase: 9

Phase: 23 (coding-assistants: Claude Code + herdr (replaces tmux)) — EXECUTING

Phase 20 (litellm-addon) — 21 atomic commits on main (4 planning + 14 execution + 4 plan SUMMARYs). All 4 plans landed:

- **Plan 01** (e0df1a1 / fcb14cd / 958ef21 / 493eb71 / f490894 / cebe063 / b6e6534): 4-file HA Supervisor scaffold
  (config.yaml + build.yaml + Dockerfile + run.sh) + .upstream.yaml + .gitignore + README +
  `litellm/generate_config.py` envelope + PGDG postgresql-16 alignment (PLAN.md Q7 fixup). All 4 validators
  pass (validate-addon-config.py / yamllint / validate-dockerfile-args.sh / hadolint).
- **Plan 02** (465838b / 2eadbdb / 9f3efbc): Master/Salt-Key lifecycle (D-11/D-12) with bashio::config → file → auto-gen
  chain + signal-trap (D-10: TERM 30s drain + HUP log-reopen) + bashio log_level → LITELLM_LOG mapping (D-19) +
  full generate_config.py expansion (6 providers with env-var secret references, no plaintext in YAML).
- **Plan 03** (9be3e11 / bb8178f / 8adf831): Postgres tuning reload (`/data/postgresql/litellm-tuning.conf` +
  include_if_exists + `pg_ctl reload`, SIGHUP-reloadable settings apply immediately) +
  `auto-update.yml` guarded sed step that syncs `args.LITELLM_VERSION` to new `VERSION` (D-30 / Audit B2 fix).
- **Plan 04** (af74157 / d8f8be1 / 9fc21f4): DOCS.md (181 lines, 11 sections — install, first-start master-key
  retrieval, HA Conversation integration, options schema, postgres tuning with max_connections restart caveat,
  backup/restore procedure, auto-update, troubleshooting) + 4 verifier/spike scripts
  (scaffold / no-secret-leak / postgres-reset / secret-schema) + litellm/README.md polish + root README.md
  LiteLLM entry polish.

exercise deferred to operator runtime as documented in 14-VERIFICATION.md — preflight returns 1 in this env: no tofu, no
Provider binary, /healthz unreachable). OPS-04 surface delivered: `tools/test-addon/` (5 files) +
`internal/verify-bridge-e2e/` (_lib.sh + 00-happy-path.sh + 12 error-code scenarios + 99-cleanup) +
`terraform-bridge/{README.md, DOCS.md}` rewrite. Bridge 0.2.0 == Provider 0.2.0 (TOFU-05 unchanged — CF-11 honored).
**v1.3 Phase 15** (CI hardening + provider install workflow) is mechanically ready but blocked on v1.2 Phase 8
gap-closure Cloudflare-setup prerequisite.

**v1.4 Phase 16** Plan 01 (iac-runner Scaffold + Auth) is COMPLETE (3 atomic commits: 0fa09fb scaffold, bb00c4f auth
package + version + contract, 4df2d95 main.go + signals + handlers + router). 24 files (5 scaffold + 18 Go source + 1
root README). All Phase 16 acceptance criteria pass: `go build / vet / test ./...` exit 0 from `iac-runner/`; 20 unit
tests pass (11 token + 9 bind); `python3 internal/validate-addon-config.py iac-runner` exits 0; binary prints `dev` for
`-version`; root `README.md` updated with iac-runner entry between `network-tools` and `gatus`. AUTHR-01..04 + OBS-01
marked complete in `.planning/REQUIREMENTS.md`. Live-HA empirical verification (token issuance + rotation + bind gate +
/healthz against a real HA host) deferred to Phase 19.

**v1.4 Phase 16** Plan 02 (Log scrubbing + /data/keys/ validator + state backends r2/s3/local + real /healthz) is
COMPLETE (2 atomic commits: 10e5dd2 SEC-02 slog.Handler scrubber + SEC-01 keys validator + STBK-01..05 backend
interface + r2/s3/local impls + factory, 96a4a12 main.go wiring + real /healthz + router signature extension). 14 files
(3 new packages logging/keys/statebackend + healthz handler/test + main.go + router). All Plan 02 acceptance criteria
pass: 21 new unit tests (6 scrubbing + 7 validator + 5 factory + 3 healthz) on top of Plan 01's 20 = 41 total tests
passing; `go build / vet / test ./...` exit 0; SEC-01 + SEC-02 + STBK-01..05 marked complete in
`.planning/REQUIREMENTS.md`. The Plan 01 /healthz stub with `tofu_on_path:true + keys_chmod_600:true` placeholders is
replaced with real `exec.LookPath("tofu")`

- `validator.Validate()` probes; 200 + HealthResponse on both-pass, 503 + empty body (Content-Length: 0)

on either fail. `statebackend.Factory.New` returns ErrUnsupported for any value outside r2/s3/local. Live-HA empirical
verification deferred to Phase 19.

**v1.4 Phase 17** — 3 of 8 plans complete (17-01, 17-02, 17-03). Plan 03 (`internal/git`) is COMPLETE: 7 atomic commits
on main (3 RED + 3 GREEN + 1 docs), 5 new files (1757 insertions), 35 test functions (75 PASS lines incl. table
sub-cases) passing under `-race`. `RepoConfig` + `Error`/`Classify` + `Manager` (WorkTree / IsCloned / EnsureCloned /
Clone / CloneAll / Pull) with an injectable `CommandRunner` and clock — no test spawns a real git process. Ships GIT-02
(clone-if-absent, skip-if-present, 3-attempt 1s/5s backoff that never blocks startup), GIT-03 (SSH-keyed pull, deploy
key + `IdentitiesOnly` + pinned `known_hosts` + `BatchMode`, ref-vs-fast-forward semantics) and GIT-04 (ordered stderr →
`git_*` classifier with an Options-field hint and no raw stderr). **The D-10/D-12 contradiction is resolved in favor of
D-10** per GIT-03/SC-3: a pinned repo re-lands on its `ref` on pull, and D-12 fires only when a caller sets `ff_only`
against a pinned repo. GIT-02/03/04 are NOT yet marked complete in `REQUIREMENTS.md` — the shared-ID gate correctly
blocks them until 17-06, 17-07 and 17-08 also finish. `go build / vet / test ./...` exit 0; verification ran inside
`golang:1.25-alpine` because the dev host has no `go` on PATH (see `17-.../deferred-items.md`).

## Accumulated Context

### Pending Todos

None — the two CUPS todos previously listed here (brand icon, config options translations) were resolved during the
Phase 21 wave 3 rollout and moved to `.planning/todos/completed/` (commits `d0a8378`/`b164fb9` and `aac766b`).

### Roadmap Evolution

- Phase 21 added: cups print server addon airprint mdns fixes — **complete, 3/3 plans** (21-03's rollout on
  `haos-op3050-1` was executed live 2026-09-26/27 but never formally closed out; retroactively documented in
  `21-03-SUMMARY.md` on 2026-10-02 after confirming via live SSH that the new `cups` add-on is running with a real
  printer configured and `f1c878cb_cups` is already removed)
- Phase 22 added: cups: paperless-ngx PDF document upload
- Phase 23 added: coding-assistants: Claude Code + herdr (replaces tmux)
- Phase 24 added: ntfy add-on + admin GUI (live ACLs in `auth.db`, GUI via ingress, export of desired state)
- Phase 25 added: ntfy IaC API (own bearer token, `desired-state` with dry-run/additive/prune; starts after Phase 24)
- Phase 27 added: ntfy admin-ui lib migration (user decision 2026-11-02: first verify Phase 24 incl. UAT, then
  Phase 27, then Phase 25)

### Key Decisions (v1.3)

| Decision                                                                                                                                                                                                                                                                                                                                                       | Rationale                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 7 phases, not 10 — vertical slices, not horizontal layers                                                                                                                                                                                                                                                                                                      | Each phase produces a deployable, verifiable artifact; collapse read+write API into one phase was rejected (loses safety gate before write)                                                                                                                                                                                                                                                                                                  |
| Empirical SUPERVISOR_TOKEN rotation spike is Phase 9, not later                                                                                                                                                                                                                                                                                                | H-1 is the lowest-confidence item; designing auth on top of unverified token behavior risks rework (per PITFALLS research)                                                                                                                                                                                                                                                                                                                   |
| Per-slug mutex goes in Phase 12, not Phase 13                                                                                                                                                                                                                                                                                                                  | Defense-in-depth for cross-host concurrent applies must exist BEFORE Provider surfaces destructive ops; STATE-03 paired with write endpoints                                                                                                                                                                                                                                                                                                 |
| Real-HA E2E gets its own phase (14), not folded into Provider (13)                                                                                                                                                                                                                                                                                             | Phase-8 pattern: empirical verification against live HA host deserves its own validation gate; docs written from observed behavior, not theory                                                                                                                                                                                                                                                                                               |
| Phase 15 (CI + install-provider) is intentionally thin                                                                                                                                                                                                                                                                                                         | The CI work is substantial (new build workflow, new test workflow, install verification); TOFU-04 is the single REQ-ID; non-req deliverables carry the weight                                                                                                                                                                                                                                                                                |
| `homeassistant_addon_repository` deferred to v1.4 (per existing decision)                                                                                                                                                                                                                                                                                      | PROJECT.md + REQUIREMENTS.md both record this; do NOT re-add in any v1.3 phase                                                                                                                                                                                                                                                                                                                                                               |
| **Two-layer AUTH-05 masking (Plan 02):** slog.Handler wrapper scrubs every record + chi middleware strips Authorization from r.Header before request-log snapshot                                                                                                                                                                                              | D-10 layered defense — if the slog scrubber ever regresses, the chi middleware still prevents leakage. Both proven by unit tests. Phase 10 plan 02 commits.                                                                                                                                                                                                                                                                                  |
| **/healthz probe (Plan 02):** real /supervisor/ping call with 2s context deadline, no caching. 503 body always empty (Content-Length: 0)                                                                                                                                                                                                                       | D-07 freshness > p99 reduction at this poll cadence. D-08 prevents internal-state leak on health-check failure. Phase 10 plan 02 commits.                                                                                                                                                                                                                                                                                                    |
| **verify-script adaptation (Plan 02):** positive-control assertions rewritten to parse `bridge.token.issued` JSON and assert actor_token_fp == SHA-256[8](plaintext) instead of comparing against FAKE_TOKEN (the supervisor token the bridge never logs)                                                                                                      | Plan-adaptation deviation. Adding a BRIDGE_TOKEN env override to TokenStore would be an out-of-scope architectural change; same invariants proven without it. Documented in 10-02-SUMMARY §Deviations.                                                                                                                                                                                                                                       |
| **Phase 10 H-1 implementation: re-read-per-call, NOT cache-at-startup (Plan 02 → client.go)** — `internal/supervisor/client.go:84-91` `RoundTrip → t.tokenFn()` reads `os.Getenv("SUPERVISOR_TOKEN")` on every outbound request. Empirical spike (2026-08-31) showed token unchanged; per-call re-read is the defensive default for unknown rotation behavior. | Earlier 09-SUMMARY.md text said "Phase 10 may cache at startup (cheap default)" — that was an aspirational design note, NOT what shipped. The shipped Phase 10 RoundTrip pattern is already conservative: re-read per call costs O(1) and makes the design robust to a future Supervisor change that introduces per-add-on token rotation. Plan 03's signals.go SIGHUP handler remains the natural hook for explicit force-re-read commands. |
| **2026-09-02 conservative decision: ASSUME SUPERVISOR_TOKEN MAY rotate** — empirically verified unchanged 2026-08-31 on haos-op3050-1, but the live system is now treated as if the token could rotate at any restart. Re-verification deferred to a low-risk window.                                                                                          | User decision 2026-09-02: live-system conservatism wins over empirical single-shot result. Phase 10 design (re-read per call) already meets the assumption; no code change required. To be re-verified later via `internal/spike-h1-token-rotation.sh` against a maintenance-window host.                                                                                                                                                    |
| **AUTH-04 grace file format (Plan 03):** /data/bridge-token.grace is a 2-line plaintext format (hex64 + RFC3339) instead of JSON — keeps Plan 01's readGraceFile parser unchanged; D-13 per-request expiry semantics means the file becomes inert without background goroutines                                                                                | Plan-adaptation choice. JSON would have been equally correct on disk but required rewiring the reader AND adding a JSON-path through Plan 01's already-committed code. Text format respects the existing reader and locks the security invariant (no plaintext ever) more defensively.                                                                                                                                                       |
| **AUTH-04 rotate write order (Plan 03):** TokenStore.Rotate writes the new primary hash BEFORE writing the grace file. If the grace write fails, the old token still authenticates against the new hash; on-disk primary state is always consistent                                                                                                            | Failure-mode lockdown. Reversing the order would leave a window where the new token authenticates against /data/bridge-token but the old token does not — exactly the scenario D-02/D-12 are designed to prevent. Cost of writing primary first is one extra renamed file; cost of reversal is a window of forced 401s on a still-valid token.                                                                                               |
| **D-03 timestamp pair (Plan 03):** RotateResponse.GraceExpiresAt and OldTokenValidUntil are byte-identical RFC3339 strings — duplicated on purpose so Provider consumers can pick whichever schema field name they prefer without an extra hop                                                                                                                 | Provider-side ergonomics. PROV-03 / PROV-05 reference these fields from Phase 13's resource shape; duplication costs zero on the wire (~70 bytes) and removes a constant from the Provider's schema mapping table.                                                                                                                                                                                                                           |

### Key Decisions (v1.4)

| Decision                                                                                                                                                                                                                | Rationale                                                                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| New milestone v1.4, not Phase 16 in v1.3                                                                                                                                                                                | v1.3 = "opentofu-bridge" (manage HA add-ons declaratively); v1.4 = "iac-runner" (apply IaC to homelab servers). Different runtime semantics (HTTP service vs long-running executor), different auth needs, different state model. Name + scope don't fit a single milestone. |
| Bearer-auth pattern reused from `terraform-bridge` (crypto/rand + SHA-256 + ConstantTimeCompare + chmod 600)                                                                                                            | Already proven and validated in v1.3 Phase 10. Two HA add-ons can share an auth primitive; only the listener port and the Tailscale-bind config differ.                                                                                                                      |
| Multi-backend state (r2 default + s3 + local) instead of single backend                                                                                                                                                 | User already has Cloudflare R2 in use; R2's S3-compatible API supports `use_lockfile = true` (no DynamoDB required). User explicitly asked for "R2 als Default, aber S3 und lokal trotzdem unterstützen".                                                                    |
| SSH deploy keys in `/data/keys/{repo}.key` (chmod 600 enforced at startup) instead of Options-Field base64                                                                                                              | Personal/private deployment; per-repo SSH keys are too long for the HA Options UI; matches `terraform-bridge`'s `/data/initial-token` pattern (file-on-volume instead of config).                                                                                            |
| Manual REST trigger only (`POST /v1/plan`, `POST /v1/apply`), no webhook in v1.4                                                                                                                                        | Webhook-Auto-Rollout deferred to v1.5. Manual trigger = implicit human approval gate; auto-rollout needs a deliberate design pass (approval flow, secrets-in-CI, etc.).                                                                                                      |
| HA entities via MQTT Discovery (`homeassistant_api: true` + `services: ["mqtt:need"]`) instead of WebSocket-Custom-Component                                                                                            | MQTT Discovery is the standard HA add-on integration path; no custom integration install needed. WebSocket-based approach would require a Custom-Component in HA Core (more setup, less portable).                                                                           |
| 4 phases (16–19), not 7 like v1.3                                                                                                                                                                                       | Concerns group more naturally: scaffold/auth/state → git/apply-jobs → MQTT/HA → E2E/docs. 17 + 18 are independent and may parallelize after Phase 16 stabilises the contracts.                                                                                               |
| RESEARCH skipped for v1.4                                                                                                                                                                                               | Scope clear from conversation; patterns reused from existing repo add-ons (`terraform-bridge` for HTTP/auth/Go, `markdown-renderer` for git integration). Research would re-validate what is already decided.                                                                |
| **Two-layer SEC-02 masking (Plan 02):** slog.Handler scrubber (Authorization, Bearer, token, password, key, secret) + chi middleware stripping Authorization from r.Header.Clone() before slog                          | Same D-10 layered-defense pattern as terraform-bridge Phase 10 AUTH-05. If either layer regresses, the other still prevents credential leakage. Both proven by unit tests.                                                                                                   |
| **/healthz 2s probe budget (Plan 02):** real exec.LookPath("tofu") + validator.Validate() under context.WithTimeout; 503 body always empty (Content-Length: 0); failure reason slog.Warn'd server-side only             | Same D-07/D-08 pattern as terraform-bridge Phase 10 OPS-03. Future per-request probes (Phase 17 may add tofu version probe + remote-state reachability) plug into the 2s budget slot without changing the handler signature.                                                 |
| **`keys` package independent of `auth`/`statebackend`'s `Backend`:** validator imports statebackend.Backend (read CredentialFiles()) but statebackend has NO inbound dependency on auth or keys                         | Defense-in-depth layering — the credential validator stands alone, can't accidentally couple into the bearer-auth flow, and is unit-tested with a fakeBackend without dragging in any of auth's state.                                                                       |
| **SEC-01 fail-fast on missing / wrong-mode keys at startup (Plan 02):** validator.Validate() called in main.go BEFORE token store init; failure → os.Exit(1) with 'keys_validation_failed' audit record                 | AGENTS.md "Live Systems" rule: no degraded mode for credential safety. Restart + `chmod 600 <file>` is the only remediation; the operator sees the failing path in the startup log line.                                                                                     |
| **Plan 02 `r2-account-id` file (not Options field):** the Cloudflare account ID is plaintext (non-sensitive), but its file-on-volume location still gets chmod-600-validated by the keys validator for defense-in-depth | Same pattern as `/data/keys/{repo}.key` for SSH deploy keys (Phase 17 will reuse this). File-on-volume matches terraform-bridge's `/data/initial-token` precedent; HA Options UI is too narrow for the account ID string.                                                    |

### Research Flags (v1.4 — open questions for implementation)

- **IRUN-H-1: OpenTofu S3-backend lockfile semantics on Cloudflare R2** — MEDIUM confidence; R2 supports S3-compatible
  PUT/GET/DELETE but native object-lock semantics are non-standard. **Verify empirically in Phase 16 spike** by running
  `tofu apply` against R2 with `use_lockfile = true` and observing that a second concurrent apply blocks (not errors
  with 403). Output: spike result documented in `16-SUMMARY.md`. If R2 lockfile does not behave as expected, fall back
  to: (a) use only the local backend by default and offer R2 as a sync-only (no-lock) backend, or (b) add an external
  lock service. **Do not** silently drop locking.

- **IRUN-H-2: MQTT Discovery button-press semantics for `button.*` entities in HA Core 2026.x** — LOW confidence; HA
  Core has been deprecating/reworking `button.*` entities across releases. **Verify in Phase 18 spike** that
  `button.iac_runner_run_apply` published via MQTT Discovery actually surfaces in the HA UI and that pressing it invokes
  the Add-on's subscribed MQTT command topic. If button.* is unavailable, fall back to `switch.*` or expose the trigger
  as a `rest_command` automation that calls `POST /v1/apply`.

### Research Flags (open questions for implementation — must resolve before/during Phase 9)

- **H-1: SUPERVISOR_TOKEN rotation across Supervisor restart** — LOW confidence; **must verify empirically in Phase 9
  spike** (before designing token refresh logic in Phase 10). Output: spike result documented in `09-SUMMARY.md`.

- **PITFALLS §10: HA backup integration with `addon_config` mount** — MEDIUM confidence; **verify in Phase 9 spike**.
  Affects whether the secondary state-copy mitigation in STATE-01 actually works.

- **Open Q-1 (deferred to v1.4): `homeassistant_addon_repository`** — confirmed out of scope; do NOT add mid-milestone.

- **Open Q-2 (resolved in FEATURES.md): `TypeMap<String>` for options in Phase 1** — Phase 13 uses static
  TypeMap<String> with server-side validation via `/options/validate`; dynamic typed schema is Phase 2.

- **Open Q-4 (resolved): `pwned` secrets surface as Provider warning** — not error; surfaced in Phase 13 Update flow.

- **Open Q-5 (resolved): `start = true` default** — Phase 13 schema; opt-out documented in `DOCS.md`.

- **Open Q-7 (resolved): plain HTTP on Tailscale for Phase 1** — TLS termination deferred; AUTH-07 binds `0.0.0.0:8124`
  with Tailscale-interface detection at startup.

- **Open Q-8 (resolved): `UseStateForUnknown()` default** — applied to `state` attribute in Phase 13.

### Todos

#### v1.4 (new)

- [ ] Phase 16: **Capture IRUN-H-1 spike transcript** — verify OpenTofu S3-backend lockfile semantics on Cloudflare R2
      before designing STBK-05

- [ ] Phase 18: **Capture IRUN-H-2 spike transcript** — verify `button.*` MQTT-Discovery semantics in HA Core 2026.x
      before designing MQTT-05/06

#### v1.3 (carried forward)

- [ ] **Conservative H-1 re-verification** — Empirical spike (2026-08-31) showed `SUPERVISOR_TOKEN` unchanged across
      Supervisor restart. Per user decision 2026-09-02 we now ASSUME the token MAY rotate. Phase 10's design is already
      defensive (re-read-per-call via `internal/supervisor/client.go:84-91`). When a lower-risk window arises
      (maintenance window, non-production host), RE-run `internal/spike-h1-token-rotation.sh` against a live host to
      confirm the assumption. Do NOT re-run during normal operation — `ha supervisor restart` disrupts every add-on.

- [x] Phase 9: **Capture H-1 spike transcript** — `internal/spike-h1-token-rotation.sh` committed (e29f5cd); executed
      against haos-op3050-1 on 2026-08-31 with explicit per-call authorization for Supervisor restart; transcript at
      `spike-transcripts/h1-20260831T153943Z.log`; pasted verbatim into `09-SUMMARY.md`; D-18 RESOLVED
      (`token_unchanged`)

- [x] Phase 9: **Capture §10 spike transcript** — `internal/spike-pitfalls10-backup-addon-config.sh` committed
      (6f254d5); executed against haos-op3050-1 on 2026-08-31 with explicit per-call authorization for `ha backups new`;
      transcript at `spike-transcripts/pitfalls10-20260831T153403Z.log`; pasted verbatim into `09-SUMMARY.md`; D-19
      RESOLVED (`addon_config_backed_up`)

- [x] Phase 9: Extend `internal/validate-versions.sh` to enforce Bridge `build.yaml` == Provider `build.yaml` semver —
      done in 09-02 (`d0d516d`)

- [x] Phase 9: Scaffold `terraform-bridge/` 4-file pattern + `terraform-provider-homeassistant/` Go module — done in
      09-01 + 09-02

- [x] Phase 11: **Plan 11-01 drafted + verified** — `/.planning/phases/11-bridge-read-api/11-01-PLAN.md` (899 lines):
      tracer-first task builds `/v1/info` (BRIDGE-10, no-auth, `uptime_seconds` since `func main()` start) +
      `/v1/version` (BRIDGE-01, auth-required handshake for PROV-03); introduces `internal/version` package for shared
      semver constants; adds `terraform-bridge/internal/supervisor/testing.go` (NOT `_test.go`) so cross-package handler
      tests can use `WithBaseURLForTest` / `TokenFnForTest` helpers; 11 files touched

- [x] Phase 11: **Plan 11-02 drafted + verified** — `/.planning/phases/11-bridge-read-api/11-02-PLAN.md` (1059 lines):
      V1/V2 fallback machinery in `supervisor.Client` + `/v1/addons` (BRIDGE-02) + `/v1/addons/{slug}/info` (BRIDGE-03);
      `ErrNotFound` sentinel mapped to literal `{"error_code":"not_found"}` per BRIDGE-03; relaxed fallback treats
      V2-403+V1-404 as `ErrNotFound` too; 4 new tests (V2-success, V2-403-then-V1-200, V2/V1 happy-path 200,
      V2-403-then-V1-404); 7 files touched

- [x] Phase 11: **Plan 11-01 executed** — 7 files created (supervisor/client_test.go, supervisor/testing.go,
      version/version.go, handlers/info.go + info_test.go, handlers/version_test.go, router_test.go) + 5 modified
      (supervisor/client.go, contract/types.go, handlers/version.go, router.go, cmd/bridge/main.go); 6 new tests + go
      build / vet / test / gofmt all green; 1 Rule-1 auto-fix (body-drain order in GetSupervisorInfo);
      `11-01-SUMMARY.md` written (328 lines). Staged but uncommitted.

- [x] Phase 11: **Plan 11-02 executed** — 4 files created (handlers/addons.go + addons_test.go, handlers/addon_info.go +
      addon_info_test.go) + 3 modified (supervisor/client.go, supervisor/client_test.go, router.go); 10 new tests +
      all-green pipeline; `11-02-SUMMARY.md` written (27.5 KB). Staged but uncommitted.

- [ ] **Phase 11 commit + push (awaiting user approval)** — staged set: 16 new files + 8 modified. Two atomic commits
      planned per plan (`feat(11-01): GET /v1/info + /v1/version (BRIDGE-10, BRIDGE-01)` and
      `feat(11-02): supervisor V1/V2 fallback + GET /v1/addons + /v1/addons/{slug}/info (BRIDGE-02, BRIDGE-03)`). Live
      curl tests against 192.168.178.3:8124 require rebuilding the Bridge image + redeploying on the HA host. Pre-commit
      `validate-versions.sh` is not impacted (Bridge version unchanged).

- [x] Phase 11: **3 atomic commits landed** — a6f1c36 docs(STATE): Phase 9 sync + Phase 11 in-progress tracking (1 file,
      62+/18-); 9158869 feat(11-01): GET /v1/info + /v1/version + planning docs (14 files, 1684+/10-); 40548c4
      feat(11-02): V1/V2 fallback + /v1/addons + /v1/addons/{slug}/info + planning docs (9 files, 1921+/0-). Build +
      vet + gofmt clean. Branch main is at 40548c4. Pre-commit validate-versions.sh did not fire (Bridge version
      unchanged).

- [ ] **STATE.md stale-on-deliverable (post-commit sync pending user approval)** — Phase 11 is shipped but the STATE.md
      update reflecting "Phase 11 complete" is unstaged in the working tree. Per user instruction "3 Commits: state +
      feat(11-01) + feat(11-02)" we did not add a 4th commit for the doc-sync; it remains for the user to commit or
      amend. Until then STATE.md still reports "Phase 11 in-progress" on the committed HEAD, which is inaccurate.

### Blockers

- **Phase 8 gap-closure (`08-05-GAP-PLAN.md`) remains blocked** on user Cloudflare setup (Q-02 from 08-CONTEXT). v1.3
  Phase 9-15 runs in parallel per explicit user decision.

## Performance Metrics

| Phase                                                  | Plan   | Duration | Tasks    | Files |
| ------------------------------------------------------ | ------ | -------- | -------- | ----- |
| 06                                                     | 01     | 19 min   | 3        | 4     |
| 06                                                     | 02     | 36 min   | 3        | 9     |
| Phase 08 P01                                           | 2 min  | 3 tasks  | 5 files  |
| Phase 08 P02                                           | 15     | 3 tasks  | 5 files  |
| Phase 08 P04                                           | 25     | 4 tasks  | 5 files  |
| Phase 09 P01                                           | 40     | 3 tasks  | 15 files |
| Phase 09 P02                                           | 458s   | 3 tasks  | 8 files  |
| Phase 9 P3                                             | 9min   | 3 tasks  | 5 files  |
| Phase quick-260927-wzn                                 | 20min  | 3 tasks  | 4 files  |
| Phase 09 P04                                           | 25min  | 4 tasks  | 3 files  |
| Phase 10 P01                                           | 35min  | 3 tasks  | 11 files |
| Phase 10 P02                                           | 25min  | 3 tasks  | 11 files |
| Phase 10 P02                                           | 25min  | 3 tasks  | 11 files |
| Phase 10-auth-layer-structured-logging-healthcheck P03 | 4 min  | 3 tasks  | 6 files  |
| Quick 260902-sa1 (State Sync)                          | ~5min  | 1 task   | 1 file   |
| Phase 16 P01                                           | 17 min | 3 tasks  | 24 files |
| Phase 16 P02                                           | 18     | 2 tasks  | 14 files |
| Phase 16 P03                                           | 5 min  | 2 tasks  | 6 files  |
| **Per-Plan Metrics:**                                  |

| Plan         | Duration | Tasks   | Files   |
| ------------ | -------- | ------- | ------- |
| Phase 17 P03 | 21 min   | 3 tasks | 6 files |
| Phase 17 P04 | 12 min   | 3 tasks | 8 files |
| Phase 17 P05 | 25 min   | 3 tasks | 5 files |
| Phase 17 P06 | 19 min   | 3 tasks | 8 files |
| Phase 17 P08 | 10 min   | 3 tasks | 7 files |
| Phase 17 P07 | 25 min   | 4 tasks | 8 files |
| Phase quick-260910-u0m P01 | 18min | 3 tasks | 5 files |
| Phase quick-260910-vh7 P01 | 35min | 2 tasks | 3 files |
| Phase 22 P01 | 21min | 2 tasks | 8 files |
| Phase 22 P02 | 5min | 2 tasks | 3 files |
| Phase 22 P03 | 15min | 2 tasks | 3 files |
| Phase 21 P04 | interactive | 3 tasks | 1 files |
| Phase 21 P08 | 35min | 3 tasks | 5 files |
| Phase 21 P09 | 11min | 3 tasks | 6 files |
| Phase 22 P04 | 25min | 3 tasks | 6 files |
| Phase 23 P01 | 55 min | 3 tasks | 5 files |
| Phase 23 P02 | 40min | 3 tasks | 1 files |
| Phase 23 P03 | 30 min | 2 tasks | 2 files |
| Phase 23 P04 | 15min | 2 tasks | 4 files |
| Phase 23 P05 | 57 min | 3 tasks | 9 files |
| Phase 23 P06 | 33min | 2 tasks | 4 files |
| Phase 23 P07 | 70min | 2 tasks | 6 files |
| Phase 23 P08 | 45 min | 2 tasks | 7 files |
| Phase 23 P09 | 14min | 3 tasks | 3 files |

## Quick Tasks Completed

| #             | Description                                                                                   | Date       | Commit  | Directory                                                                                                                 |
| ------------- | --------------------------------------------------------------------------------------------- | ---------- | ------- | ------------------------------------------------------------------------------------------------------------------------- |
| 260404-ksc    | Add Claude and GSD best-practice entries to .gitignore                                        | 2026-04-04 | a0a9402 | [260404-ksc-add-claude-and-gsd-best-practice-entries](./quick/260404-ksc-add-claude-and-gsd-best-practice-entries/)       |
| 260404-o5b    | Simplify meridian Dockerfile to single-stage npm + oauth polling run.sh                       | 2026-04-04 | 19af0b3 | [quick/260404-o5b-meridian-dockerfile-vereinfachen-mehrstu](./quick/260404-o5b-meridian-dockerfile-vereinfachen-mehrstu/) |
| 260404-rsj    | Meridian Ingress nginx reverse proxy fuer path rewriting                                      | 2026-04-04 | 9407184 | [quick/260404-rsj-meridian-ingress-nginx-reverse-proxy-fue](./quick/260404-rsj-meridian-ingress-nginx-reverse-proxy-fue/) |
| 260404-s1t    | Meridian: expose all upstream config options in config.yaml and run.sh                        | 2026-04-04 | 3ed58d3 | [quick/260404-s1t-meridian-alle-upstream-config-optionen-i](./quick/260404-s1t-meridian-alle-upstream-config-optionen-i/) |
| 260502-0kw    | coding-assistants: make args and env optional in mcp_servers schema                           | 2026-05-02 | 1f17a3b | [quick/260502-0kw-coding-assistants-config-yaml-make-args-](./quick/260502-0kw-coding-assistants-config-yaml-make-args-/) |
| 260507-vjm    | Integriere MCP2ZigBee2MQTT in coding-assistants                                               | 2026-05-07 | 0afa2db | [quick/260507-vjm-integriere-mcp2zigbee2mqtt-in-coding-ass](./quick/260507-vjm-integriere-mcp2zigbee2mqtt-in-coding-ass/) |
| 260507-w85    | coding-assistants: dedizierter zigbee2mqtt Config-Block mit auto-MCP-Registrierung            | 2026-05-07 | e4d1bc4 | [quick/260507-w85-coding-assistants-dedizierter-zigbee2mqt](./quick/260507-w85-coding-assistants-dedizierter-zigbee2mqt/) |
| 260628-eqo3yb | network-tools: Icon + Flap-Detection (disconnect_threshold, consecutive_failures)             | 2026-06-28 | 7f53c82 | [quick/260628-eqo3yb-network-tools-icon-flap-detection](./quick/260628-eqo3yb-network-tools-icon-flap-detection/)         |
| 260901-na1    | Fix 6 pre-existing lint failures on main (EOF, shellcheck, prettier, actionlint, 2 real bugs) | 2026-09-01 | 87dc714 | [quick/260901-na1-fix-6-pre-existing-lint-failures-on-main](./quick/260901-na1-fix-6-pre-existing-lint-failures-on-main/) |
| 260908-pfp    | Add .github/workflows/build-iac-runner.yml via _build-template.yml                            | 2026-09-08 | a4ca23f | /home/akentner/Projects/homeassistant-addons/.planning/quick/add-a-build-workflow-for-the-iac-runner-add-on-there-is-curr |
| 260908-pfq    | Scope the pre-push release-tag check to non-allowlisted add-ons                               | 2026-09-08 | 812f028 | /home/akentner/Projects/homeassistant-addons/.planning/quick/make-the-pre-push-version-tag-hook-stop-demanding-a-release  |
| 12            | Stop prettier breaking the broken-windows ledger (.prettierignore + canonical table)          | 2026-09-08 | 1bcdd9a | —                                                                                                                         |
| 260908-vnz | Fix the authentik add-on build: adapt Dockerfile and run.sh to upstream 2026.8.1's single Rust binary with allinone subcommand | 2026-09-09 | dc544d1 | .planning/quick/fix-the-authentik-add-on-build-which-fails-in-ci-with-failed |
| 260909-rlj | Dispatch builds after automated version bumps (GITHUB_TOKEN pushes trigger no workflows) + BUILD_DATE fallback for dispatch-triggered runs | 2026-09-09 | 6fbe7a4 | .planning/quick/stage-1-2-urgent-land-first-one-commit-make-automated-versio |
| 260909-rlk | Image-availability guard: internal/verify-image-availability.sh + 4x-daily scheduled workflow, proving the Supervisor pull invariant with a three-way ghcr probe and two anti-silent-pass safeguards | 2026-09-09 | a2b66fc | .planning/quick/stage-3-add-a-ci-guard-that-turns-the-silent-live-breaking-i |
| 260909-rll | Stop tagging the pre-bump commit (--no-tag) and serialize both bump workflows with a shared concurrency group; correct update-version.py's false tag-triggers-a-build prose | 2026-09-09 | ce932fa | .planning/quick/stage-4-depends-on-stage-1-same-workflow-files-fix-the-tag-o |
| 260910-u0m | Security scanning in pre-commit: gitleaks (staged-diff secret scan, proven to fail on a planted control) + offline zizmor GitHub Actions audit with 27 per-finding deferrals; docker-build-check widened from 3 hardcoded names to 9 discovered add-ons | 2026-09-10 | 6b678c9 | .planning/quick/260910-u0m-enable-security-scanning-in-pre-commit-g |
| 260910-vh7 | Harden opencode.yml: gate the comment trigger on author_association (OWNER/MEMBER/COLLABORATOR; CONTRIBUTOR denied because renovate[bot] reports it) and pin anomalyco/opencode/github from mutable @latest to @v1.18.30; truth-table verifier proves the gate over 72 rows | 2026-09-10 | 73898a4 | .planning/quick/260910-vh7-harden-opencode-yml-gate-the-comment-tri |
| 260910-vyh | Wire the opencode gate verifier into pre-commit (now red at commit time on a widened author clause), lint tools/test-addon/Dockerfile in docker-build-check (9 -> 10), and name the two deliberate add-on definitions at all four discovery sites | 2026-09-10 | 1423b3c | .planning/quick/260910-vyh-close-the-docker-build-check-coverage-ga |
| 260909-wgm    | Pre-push release-tag check: advisory instead of blocking, rationale corrected                 | 2026-09-09 | 2ba51a2 | [quick/260909-wgm-rework-internal-check-version-tags-sh-so](./quick/260909-wgm-rework-internal-check-version-tags-sh-so/) |
| 260910-0og    | Apply the eleven 260909-rlm verification findings so RELEASE.md and AUTO_UPDATE_GUIDE.md are true      | 2026-09-10 | 176de25 | [quick/260910-0og-apply-the-eleven-260909-rlm-verification](./quick/260910-0og-apply-the-eleven-260909-rlm-verification/) |
| 260909-rln    | Replace the nine per-add-on build workflows with one build.yml (batch 260909-rli, stage 6)     | 2026-09-10 | c560b5e | [quick/stage-6-depends-on-stage-1-it-rewrites-internal-dispatch-bui](./quick/stage-6-depends-on-stage-1-it-rewrites-internal-dispatch-bui/) |
| 260909-rlm | Make the CI documentation describe what the workflows really do | 2026-09-10 | 176de257f6cb5c8d5f5686c059102ee345563f43 | .planning/quick/stage-5-depends-on-stages-1-and-3-it-documents-what-they-cha |
| 260909-rln | Replace the nine per-add-on build workflows with one build.yml | 2026-09-10 | c560b5e | .planning/quick/stage-6-depends-on-stage-1-it-rewrites-internal-dispatch-bui |
| 260927-i1m | network-tools: mdns_scan.py hostname-stability (churn/rename-loop) detection — persisted per-monitor state, new hostname_change_count MQTT-discovery sensor | 2026-09-27 | 64db4bc | [quick/260927-i1m-add-hostname-stability-churn-rename-loop](./quick/260927-i1m-add-hostname-stability-churn-rename-loop/) |
| 260927-ntq | cups: configurable AirPrint print presets (printers[].presets) via *APPrinterPreset PPD stanzas | 2026-09-27 | 925074f | [260927-ntq-add-configurable-airprint-print-presets-](./quick/260927-ntq-add-configurable-airprint-print-presets-/) |
| 260927-p3c | cups: stable printer UUID across restarts (fixes iOS ghost-duplicate printer entries) | 2026-09-27 | 44b57b8 | [260927-p3c-cups-stable-printer-uuid-across-restarts](./quick/260927-p3c-cups-stable-printer-uuid-across-restarts/) |
| 260927-q51 | cups: printer_presets as top-level object list (replaces flattened-string printers[].presets) | 2026-09-27 | 88906b9 | [260927-q51-cups-printer-presets-as-top-level-object](./quick/260927-q51-cups-printer-presets-as-top-level-object/) |
| 260927-r2j | cups: remove AirPrint print-presets feature (confirmed ineffective for iOS) | 2026-09-27 | d1931c7 | [260927-r2j-cups-remove-airprint-print-presets-featu](./quick/260927-r2j-cups-remove-airprint-print-presets-featu/) |
| 260927-vwt | docs: add-on presentation & metadata best practices (icon/logo, translations, changelog, operational lessons) | 2026-09-27 | 9f72846 | [260927-vwt-docs-add-on-presentation-metadata-best-p](./quick/260927-vwt-docs-add-on-presentation-metadata-best-p/) |
| 260927-vbk | cups: official CUPS branding (icon/logo), configurable log_level with error/access log passthrough, print-job history persisted to /data as JSONL | 2026-09-27 | 9cd7bd8 | [260927-vbk-cups-add-logo-png-banner-configurable-lo](./quick/260927-vbk-cups-add-logo-png-banner-configurable-lo/) |
| 260927-wzn | internal/update-version.py: defer git tagging until version-bump files are committed (fixes 260927-r2j/260927-vbk mis-tag class); RED-before-GREEN regression test wired into make check-all | 2026-09-27 | ee0e859 | [260927-wzn-fix-internal-update-version-py-tag-timin](./quick/260927-wzn-fix-internal-update-version-py-tag-timin/) |
| 260-wr09 | cups: WR-09 malformed Location header no longer makes upload_document() raise (retry-forever loop); probe row added, bump to 0.1.0-20 | 2026-10-08 | dba7553 | — |
| 261025-lpy | litellm: revert builder to python 3.13 (3.15 bump broke the 1.106.4 build, image never published); Renovate pin to 3.13 | 2026-10-25 | e53adb5 | [quick/261025-lpy-litellm-builder-python-3-13-revert](./quick/261025-lpy-litellm-builder-python-3-13-revert/) |
| 261030-v65 | secrets-sync: test multi-line key round-trip (Bitwarden login notes + custom field -> secrets.yaml) | 2026-11-01 | 568a35a | [261030-v65-secrets-sync-test-multi-line-key-round-t](./quick/261030-v65-secrets-sync-test-multi-line-key-round-t/) |
| 261031-srb | haos-monitor: show SSH key fingerprint per host in status page, status.json and MQTT attributes | 2026-11-01 | 98d5067 | [261031-srb-haos-monitor-show-ssh-key-fingerprint-pe](./quick/261031-srb-haos-monitor-show-ssh-key-fingerprint-pe/) |
| 261108-hmq | coding-assistants: add OpenAI Codex CLI 0.167.0 (pinned release binary, CODEX_HOME, openai_api_key, AGENTS.md block, Renovate for CODEX_VERSION); branch feat/coding-assistants-codex, PR #105 | 2026-11-08 | 5419e65 | [quick/261108-hmq-add-openai-codex-cli-to-coding-assistant](./quick/261108-hmq-add-openai-codex-cli-to-coding-assistant/) |
| 261205-xbq | Migrate add-on version scheme repo-wide from X.Y.Z-N to X.Y.Z.NN (all 17 configs, validators, ntfy full version) | 2026-12-06 | f7870fc | [261205-xbq-migrate-add-on-version-scheme-repo-wide-](./quick/261205-xbq-migrate-add-on-version-scheme-repo-wide-/) |
| 39 | Fix scaffold tests for X.Y.Z.NN counter (haos-monitor, admin-ui) | 2026-12-06 | 18d6b48 | — |

## Session Continuity

**Resume file:** .planning/phases/24-ntfy-add-on-admin-gui/24-CONTEXT.md

**Stopped at:** Phase 24 executed and verified (UAT 7/9, 2 blocked on production routing / published image); Phase 27 planned, next

Last session: 2026-11-01T21:43:18.207Z

---

_State initialized: 2026-04-04_ _Milestone v1.0 archived: 2026-04-04_ _Milestone v1.1 roadmap written: 2026-06-27_
_Milestone v1.2 (Phase 8, CI/CD Hardening) planned: 2026-08-30 from a GitHub Actions audit — 4 plans, requirements
CI-01..CI-10, nothing executed yet_ _Milestone v1.3 opentofu-bridge roadmap written: 2026-08-31 — 7 phases (9-15), 46
requirements mapped across TOFU/AUTH/BRIDGE/PROV/STATE/LIFE/OPS — 6 of 7 phases shipped (9, 10, 11, 12, 13, 14); Phase
15 mechanically ready, blocked on v1.2 Phase 8 gap-closure Cloudflare-setup prerequisite_ _Milestone v1.4 iac-runner
roadmap planned: 2026-09-06 — 4 phases (16-19), ~32 requirements across AUTHR/STBK/SEC/GIT/RUN/MQTT/OBS — research
skipped; Phase 16 ready to plan_

## Decisions

- [Phase 17]: D-10 wins over D-12 for POST /v1/repos/{name}/pull; D-12 survives only as an explicit ff_only-vs-pinned
  conflict guard — GIT-03 and ROADMAP SC-3 both word the endpoint as "runs git pull --ff-only (or the configured ref)",
  which is D-10. Making D-12 unconditional would leave a pinned repo with no way to update at all. Reverting to strict
  D-12 is a one-line change documented in manager.go.
- [Phase 17]: git stderr classifier consults "repository not found"/"authentication failed" BEFORE gits generic "Could
  not read from remote repository" line — GitHub emits both lines together for an unauthorized repo; the plan rule order
  would have returned git_ssh_handshake and sent the operator to check a deploy key that is fine.
- [Phase 17]: safe.directory guard runs once from NewManager; its failure is surfaced via SafeDirectoryWarning() rather
  than swallowed or made fatal — ROADMAP SC-2 requires startup to proceed, but silently discarding the failure would
  hide a real /data ownership misconfiguration behind unrecognized git errors.
- [Phase 17]: git.allow_default_branch_commits enabled in .planning/config.json — Sequential-mode dispatch instructed
  staying on main and the project already uses git.branching_strategy none with 17-01/17-02 committed directly on main;
  the flag is the documented escape hatch for the executor protected-branch assertion.
- [Phase 17]: GIT-03/SC-3 statuses override the plan sample: git_ssh_handshake + git_unauthorized are 403 and
  git_non_fast_forward is 409, not a blanket 502
- [Phase 17]: The optional ff_only request body defaults to false, implementing 17-03's D-10/D-12 resolution: a bare
  pull on a pinned repo re-lands on its ref; only an explicit true triggers the 400 refusal
- [Phase 17]: handlers.statusForCode is the single error_code to HTTP status table for all five Phase 17 endpoints;
  17-08 must call writeError/writeGitError instead of choosing a status
- [Phase 17]: auditRedactions is the single emission point for the SEC-03 redaction.audit record and is silent on a
  zero-redaction page; 17-08's GetRun calls it exactly once per response
- [Phase 17]: 17-08: GetRun calls 17-06's auditRedactions (not an inline slog record) as the single SEC-03 emission
  point — The plan sketched a second emission point under a different record name (iac_runner.redaction.audit vs
  redaction.audit), which would have broken the exactly-once contract and left ROADMAP SC-10 unmet while looking
  satisfied. WINDOWS.md entry 1 is now fixed.
- [Phase 17]: 17-08: NewRouter appends the three Phase 17 dependencies after the Phase 16 arguments; main.go passes nil
  with a TODO(17-07) — Appending (not reordering) keeps the RUN-01 /v1/version mount and the auth gate provably
  untouched. The nils are the deliberate plan boundary: 17-08 owns the router mount, 17-07 owns the startup wiring, and
  go build ./... exiting 0 is a Task 3 acceptance criterion.
- [Phase 17]: 17-08: read-handler error bodies use contract.ErrCodeApplyFailed (500) and contract.ErrCodeRunInvalidDir
  (400) instead of the plan's off-taxonomy "internal" literal — D-19/D-20 require a real ErrCode* value on every
  4xx/5xx, and statusForCode("internal") would have fallen through to 502 — disagreeing with the status the handler
  wrote. run_invalid_dir is the request-shape slot 17-06 already established.
- [Phase 17]: runs_retention_hours <= 0 is clamped to the 24h default at startup with a runs_retention_invalid warning —
  17-04's tickInterval floors the cadence at 1 minute and starts normally for retention=0, and Rotate(0) treats every
  terminal run as expired — so trusting a hand-edited /data/options.json would delete all finished runs on the first
  tick.
- [Phase 17]: The iac-runner/v0.2.0-0 git tag is intentionally outstanding — no tag created, nothing pushed — Pushing
  the tag fires the build-iac-runner image workflow while the v1.2 Phase 8 Cloudflare prerequisite is still open.
  Release command left for the operator: make update-version ADDON=iac-runner VERSION=0.2.0-0 (no NO_* flags).
- [Phase 17]: No backend-credential env projection was invented for the tofu child process — internal/jobq/exec.go
  attributes the export to 17-07 but no Phase 17 requirement covers it and nothing in the repo implements it.
  Credential-env minimality is therefore trivially satisfied (empty); designing which variables to project belongs to
  Phase 19 SC-3's three-backend matrix.
- [quick-260910-u0m]: Security scanning: gitleaks v8.30.1 + zizmor 1.30.1 as offline pre-commit hooks; both shipped with planted controls proving non-zero exit
- [quick-260910-u0m]: gitleaks v8.30.1 does NOT detect a bare AKIA access-key-id shape in file/diff mode (0/10 draws); ghp_ shape used as the control instead (10/10)
- [Phase 17]: quick-260910-vh7: opencode.yml job if: ANDs author_association in {OWNER,MEMBER,COLLABORATOR} with the body clause; CONTRIBUTOR denied because renovate[bot] already reports CONTRIBUTOR on this repo
- [Phase 17]: quick-260910-vh7: anomalyco/opencode/github pinned to the exact tag @v1.18.30 as a documented exception to the floating-major policy - upstream publishes no major tag (v1 and v1.18 both 404)
- [Phase 17]: quick-260910-vh7: internal/verify-opencode-gate.py proves the gate truth table from the live file and is deliberately NOT wired into pre-commit or make check-all - named deferral, promotion is an open follow-up
- [Phase 17]: verify-opencode-gate is files:-scoped to opencode.yml + the verifier, not always_run — a workflow deletion deliberately does not fire it
- [Phase 17]: docker-build-check hadolint discovery widened via the */ tools/*/ glob, not a find port, to preserve the trailing-slash concatenation contract
- [Phase 17]: The repo has two deliberate add-on definitions (is a shipped add-on vs must pass validation/linting); all four discovery sites now name theirs — do not unify
- [Phase quick-260927-wzn]: update-version.py: files_have_uncommitted_changes() gates tagging on git status --porcelain scoped to exactly the version files per add-on, so an unrelated dirty file elsewhere never blocks or falsely permits tagging
- [Phase quick-260927-wzn]: Regression test proven RED (against a saved pre-fix copy) before GREEN (against the fixed script), then wired into make check-all so the tag-timing bug class cannot silently regress
- [Phase 22]: cups-pdf's directive is `PostProcessing` (not `PostProcess` as the plan text said); Alpine's cups-pdf-3.0.2-r0 apk backend ships world-executable (0755) so CUPS runs it unprivileged, but cups-pdf itself refuses to run unless root -- fixed with `chmod 700` in the Dockerfile (Debian's package ships 0700 for the same reason). — Both discovered empirically via the docker-build verify harness during Task 1; without the chmod fix the entire paperless_upload feature would have silently produced zero PDFs on this Alpine base image.
- [Phase 22]: D-08's UUID-stability fixup required zero new code for the cups-pdf queue -- build_cups_pdf_registration_snippet()'s queue_name is appended into the same registered_printer_names list build_printer_uuid_fixup_script() already consumes generically. — Verified empirically with a real docker restart of a paperless_upload-enabled container: the cups-pdf queue's printer UUID was byte-identical before and after.
- [Phase 22]: Reused the single existing [docs]: DOCS.md reference link for the new README bullet rather than adding a second, anchor-specific link. — Matches this add-on's own convention where only the closing 'See DOCS.md' line carries a reference-style link; adding a second docs link would be redundant.
- [Phase 22]: Consolidated all four required Design-notes sub-points (fixed outbox path, corrected PostProcessing argument model, 0o777 outbox rationale, minimal exhausted-retry visibility) into one bolded-lead paragraph. — Matches cups/DOCS.md's established one-entry-per-topic Design notes style rather than splitting into four separate entries.
- [Phase 22]: CR-01 fixed at both data-validation and control-flow layers (defense in depth); WR-05 shares one collision_tag across a colliding PDF+sidecar pair for correlated triage — 22-VERIFICATION.md flagged CR-01/WR-02/WR-05 as still-open gaps; this gap-closure plan closes them with defensive isinstance(dict) validation and a new unique_destination() helper, proven end-to-end via a new Scenario 4
- [Phase 21]: 21-04: diagnosis classified inconclusive (experiment not run); decision proceed with guard plans 21-05..21-07
- [Phase 21]: 21-08: local cups test containers are LAN-mDNS-isolated via multicast off on non-lo interfaces (NET_ADMIN) and refuse the default host name; enforced by a host-side static scan
- [Phase 21]: 21-09: watch result PASS only when local container-event history is verified (else exit 4); rounds after a local cups event are non-quiet so such failures are INVALID
- [Phase 21]: 21-09: continuity and host-name-conflict are watch-only checks so --assert output stays byte-identical
- [Phase 22]: 22-04: upload_document() is the single success producer; HTTP 200 + non-empty JSON-string task id required, all 3xx refused (allow_redirects=False); attempt_and_route untouched
- [Phase 22]: 22-04: cups bumped to 0.1.0-17 with NO_TAG/NO_PUSH; release tag left to operator
- [Phase 22]: WR-09 fixed in cups 0.1.0-20 (caf46b2, dba7553): guarding `_safe_redirect_target()` alone was not enough -- `requests.post(allow_redirects=False)` itself raises an unwrapped `ValueError` on a malformed `Location` (resolve_redirects pre-parses it), so `upload_document()` now catches `(RequestException, ValueError)`; proven by a new RED-before-GREEN row in internal/verify-cups-upload-worker.py (the first fix, 0.1.0-18/19, still raised)
- [Phase 23]: Claude persistence layout: /data/.local/share/claude/versions with launcher ~/.local/bin/claude pointing into it (replaces /data/claude/bin); seed in /opt/claude-initial copied only when strictly newer
- [Phase 23]: bashio runs run.sh with errexit+pipefail: pipelines that may yield nothing must end in || true
- [Phase 23]: Auth options claude_code_oauth_token / anthropic_api_key exported to the run.sh process env only, never to profile files or logs
- [Phase 23]: 23-02: all three herdr plugins approved at research pins (approved: all, 2026-10-11); claude-limits licence gap and subagent-watch pin drift accepted as risks
- [Phase 23]: 23-03: claude_mcp_merge returns 1 after a warning and call sites test it (errexit-safe, no false success log); existing MCP entries win, add-on defaults frozen by design (no ledger)
- [Phase 23]: 23-04: herdr-web-service /services/ spike VERDICT GO; client-only patch + nginx block validated through emulated HA ingress (9/9), X-Forwarded-For/Proto emptied in the block
- [Phase 23]: 23-05: herdr server is owned by run.sh (started after all exports, respawn loop); the single coding-assistants-attach wrapper is the only attach path and falls back to a plain fish shell when no server answers
- [Phase 23]: 23-05: herdr pins live as Dockerfile ARG defaults mirrored in build.yaml and drift-checked by harness scenario drift (CI forwards only the standard build args)
- [Phase 23]: [23-06] Plugin blocks placed after the last download layer so a pin bump or patch edit does not re-run the GitHub-API-heavy layers
- [Phase 23]: [23-07] Option herdr_web_password (password?, no default) feeds the plugin's set-password over stdin on every start; empty/null only logs an info line; failed logins capped at two per container in the harness
- [Phase 23]: 23-08: the three herdr plugins are documented as linked-but-not-configured opt-ins; the web-service setup wizard is advised against; the migration section is the only place the old multiplexer is named in DOCS.md
- [Phase 23]: Plan 23-09: coding-assistants bumped to 1.1.0-0 (minor, user choice 2026-10-12) via make update-version NO_TAG=yes NO_PUSH=yes; release tag coding-assistants/v1.1.0 and push left to the operator

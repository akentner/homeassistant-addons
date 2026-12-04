---
quick_id: 261204-ovs
mode: quick
scope: coding-assistants/ (+ internal/verify-coding-assistants.sh), .planning/quick/ and one todo
---

# Quick 261204-ovs: Ovis web UI (fork base-path) behind nginx /services/

Replaces the web UI that PR #154 (quick 261204-om7) removed. Ovis comes from the fork `akentner/ovis`, branch
`feat/base-path`, pinned by the full commit `628a60d8974875fb10bcf2e22891524d48a41653` (no tag exists; no GitHub API
call; checkout via `git init` / `fetch --depth 1` / `checkout --detach` + `rev-parse` assert). Stacked on the branch
`coding-assistants` (PR #154), the PR base is that branch. Executed inline (no subagents, user constraint);
STATE.md/state.json/ROADMAP.md stay untouched.

## Contract (from the fork's report)

- Relative build (`base: "./"`); the server writes `<base href>` from `OVIS_BASE_PATH` or per request from
  `X-Ingress-Path` / `X-Forwarded-Prefix` (segments `[A-Za-z0-9._~-]` only); the proxy MUST strip the prefix.
- Ovis reads `PORT`/`HOST` (not OVIS_PORT/HOST), `OVIS_STATE_DIR`, `OVIS_TELEMETRY`, `OVIS_RUNTIME`, `OVIS_HC_BIN`,
  `OVIS_TOKEN`. Run `server/index.ts` directly: no supervisor, no self-update.

## Findings that shape the design

- `hc connect` (what Ovis runs) STARTS a core with the caller's environment when none answers. Ovis therefore starts
  after the run.sh core, with `HC_SOCKET` pinned; a core started by Ovis has no `CODING_ASSISTANTS_HC_CORE` marker, so
  the watchdog replaces it. Ovis strips its own `OVIS_*` settings (token) from the hc environment (`SERVER_ENV`).
- Ovis same-origin check compares `Origin` with the `Host` it sees: nginx must pass the browser's host
  (`X-Forwarded-Host` from HA ingress, else `$http_host`) and `X-Forwarded-Proto`.
- Ovis sends `frame-ancestors 'none'`: nginx replaces the policy with the same directives and `frame-ancestors 'self'`
  (the verify scenario compares it against the directives in the pinned checkout).
- nginx's loopback proxy looks like a local client to Ovis: without a token it would be open to every container on
  the Supervisor network. Empty option => token generated once and kept in `/data/.ovis-token` (mode 600, like the
  OpenCode password); never exported to shells, never logged.

## Tasks (atomic commits)

1. Dockerfile + build.yaml: pinned `OVIS_REF`, Bun build, production prune, build cache removed; image size before/after.
2. run.sh + config.yaml: option `ovis_token`, start Ovis, version bump via `make update-version` (subpatch, NO_TAG=yes).
3. nginx.conf + Services tab (index/app.mjs/strings/tests).
4. verify scenario `ovis` (Ovis behind nginx under an Ingress-like prefix: UI, API, WS, cookies).
5. DOCS/README/CHANGELOG/TOOLS.md, revert the "web UI missing" note; known gaps documented.
6. Todo moved to `completed`, SUMMARY.

## Verification

Local amd64 `docker build` before every Dockerfile commit, `make lint`, `make check-all`, node + python tests, verify
scenarios `ovis`, `drift`, `docs`, `surface`, `hc-core` (not parallel with other verify runs, no host network).

---
status: complete
quick_id: 261204-ovs
---

# Quick 261204-ovs: Ovis web UI (fork base-path) behind nginx /services/

Replaces the web UI removed by quick 261204-om7 (PR #154). Branch `feat/coding-assistants-ovis`, stacked on
`coding-assistants`; version 1.3.3-7 via `make update-version ... NO_TAG=yes`.

## Done

- Dockerfile/build.yaml: `OVIS_REF` (full commit `628a60d8974875fb10bcf2e22891524d48a41653` of `akentner/ovis`,
  `feat/base-path`), fetched by commit (no API call, rev-parse assert), Bun build, production-only install, `.git`,
  docs, sites, apps, crates and the Bun cache removed. Image 5.86 GB -> 6.42 GB (+449 MB layer).
- run.sh/config.yaml: Ovis on 127.0.0.1:7317 after the hc core (restart loop), `OVIS_RUNTIME=herdr-core`,
  `OVIS_HC_BIN`, `OVIS_STATE_DIR=/data/.ovis`, `OVIS_TELEMETRY=0`; option `ovis_token`.
- nginx.conf: `/services/` (prefix stripped), `X-Ingress-Path` = ingress path + `/services`, browser host/proto passed
  on, CSP with `frame-ancestors 'self'`. Services tab, strings and navigation test restored.
- Verify scenario `ovis`; docs scenario adjusted. DOCS/README/TOOLS/CHANGELOG, "web UI missing" note reverted.

## Decisions and findings

- **Empty `ovis_token` generates a token (kept in `/data/.ovis-token`), it does not mean "no login".** nginx is a
  loopback client to Ovis, and a token-less Ovis lets a loopback client in unauthenticated (server/access.ts), i.e.
  every container on the Supervisor network that reaches port 8099. Same pattern as `opencode_password`.
- `hc connect` starts a missing core with the caller's environment. Ovis starts after the run.sh core with `HC_SOCKET`
  pinned; Ovis drops its `OVIS_*` settings from the hc environment; a core Ovis would start has no
  `CODING_ASSISTANTS_HC_CORE` marker, so the watchdog replaces it (verified after `kill -9` of the core).
- Ovis' same-origin check needs the browser's host (`Host`/`X-Forwarded-Host`); an nginx that rewrites the Host fails
  sign-in, cookies and WebSocket (mutation run of the verify scenario).
- Ovis sends `frame-ancestors 'none'`; the nginx copy of its directives is compared against the pinned checkout.
- Server imports only 9 of its 17 production dependencies directly at runtime (the rest is bundled client code); pruning them
  would save a few hundred MB but is not done (risk, out of scope).

## Verification

- Local amd64 `docker build` green (image built once for the Dockerfile commit; baseline built from the branch head).
- `make lint`, `make check-all`, node tests (17), python unittests (19, 3 skipped), shellcheck on run.sh and the verify
  script green.
- Verify: `ovis surface hc drift docs` all passed (179 checks, incl. the real sshd round trip of hc-attach); a mutated
  nginx.conf makes the `ovis` scenario fail as intended.

## Not verified

Real Home Assistant ingress, HTTPS/`Secure` cookies, file viewer/media, PWA install (documented in DOCS.md).

---
created: 2026-12-04T00:00:00.000Z
title: coding-assistants - fork Ovis and build a configurable base path to measure the change size
area: coding-assistants
severity: minor
files:
  - coding-assistants/nginx.conf (future /services/ block)
  - coding-assistants/Dockerfile (future Ovis pin, fork ref)
---

## Problem

The herdr -> herdr-core migration (quick 261204-om7) drops the old web UI (herdr-web-service) under "Dienst".
Ovis (https://github.com/devswha/ovis, v0.5.15) is the intended replacement, but it only works at the origin root.
HA Ingress serves add-ons under a dynamic prefix (`/api/hassio_ingress/<token>/`).

Findings (see `.planning/quick/261204-om7-coding-assistants-herdr-to-herdr-core-hc/261204-om7-BLOCKED.md`):

- ~188 root-absolute URLs in 45 client files (`api.ts`, `account/*`, `relay/*`, icons, `index.html`, manifest)
- WebSocket URLs from `location.host` + `/ws`; routing parses `location.pathname` from the root (`/s/<id>`, `/callback`)
- `public/sw.js` and `src/pwa.ts` use `scope: "/"` and ~25 absolute paths
- Cookies use `Path=/` and `Path=/api/usage/login`
- A downstream patch (~45 files) would break on almost every upstream release

## Decision (user, 2026-12-04)

- Upstream request filed: https://github.com/devswha/ovis/issues/5316
- Fork Ovis and develop a configurable base path (e.g. `OVIS_BASE_PATH`) there, to see how large the change really is.
  Outcome decides: offer it upstream as a PR, or run the fork in the add-on, or fall back to an own port + `OVIS_TOKEN`.
- Until then the add-on ships without a web UI (hc + hc-tui only).

## Plan sketch

1. Fork `devswha/ovis` under the user's account; branch from tag v0.5.15 (commit `ca40cbc4e3180111c1860a6903e298dd6db75304`).
2. Centralize URL building (`src/lib/transport.ts`, a `basePath` helper), route raw `fetch`/`WebSocket`/`EventSource`
   and `src=`/`href=` through it; Vite `base`; router, service worker scope and cookie paths follow the base path.
3. Measure: files and lines changed, upstream-merge friction, test results. Report size before any PR.
4. Validate behind a sub-path with nginx (`/services/`) and then in HA Ingress.

## Open

- Fork location and naming; whether the PR goes upstream before the add-on consumes the fork.

## Resolved

Outcome of the fork measurement (report: 24 files, +310/-54, trial rebase onto upstream main without conflicts): the
add-on runs the fork. Implemented in quick 261204-ovs (branch `feat/coding-assistants-ovis`, stacked on PR #154):
Ovis from `akentner/ovis` branch `feat/base-path`, pinned by the full commit `OVIS_REF`, built with Bun into the image,
served by nginx at `<ingress>/services/` with the Services tab restored, token via the option `ovis_token`.

Left open on purpose: a test against a real Home Assistant ingress, HTTPS/Secure cookies, file viewer/media, PWA install
(see DOCS.md, Web UI > Known gaps); the return to an upstream release once the base path lands there (issue
devswha/ovis#5316, not commented on from here); an upstream PR remains the fork author's decision.

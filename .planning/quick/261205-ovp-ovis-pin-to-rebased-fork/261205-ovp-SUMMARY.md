---
status: complete
quick_id: 261205-ovp
---

# Quick 261205-ovp: Ovis pin on the rebased fork

Branch `feat/coding-assistants-ovis` (PR #155, stays open). Version stays 1.3.3-7 (PR unpublished); no tag, no merge.

## Done

- `OVIS_REF` `628a60d8974875fb10bcf2e22891524d48a41653` -> `b8548237e09ab531a5f5c6679c1d0d6a01487cec` in `Dockerfile` and
  `build.yaml` (mirrored 1:1). The SHA was checked with `git ls-remote https://github.com/akentner/ovis`
  (`refs/heads/feat/base-path`); the old pin is the fork tag `base-path-pin-628a60d89`.
- Comments (Dockerfile, build.yaml), DOCS.md and a CHANGELOG line under 1.3.3-7 name the new base (upstream `main`
  `71d486632` + 5 fork commits) instead of the v0.5.15 release. TOOLS.md and README name no pin or version: unchanged.

## What was checked against the new tree (no add-on change needed)

- **Build:** `bun install --frozen-lockfile` + `bun --bun vite build` (Vite 8 / rolldown, lazy loading) still produce
  `dist/index.html` with relative `./assets/*`, plus `dist/build.json` (revision = the pin, `dirty: false`). The
  production-only install works (the `patches` dir is removed only after both installs). `package.json` `build` is now a
  cache wrapper (`scripts/build-cache.ts`) meant for CI; the image keeps calling Vite directly.
- **Runtime files:** non-test code in `server/` and `shared/` imports nothing outside `server/`, `shared/`, `scripts/`,
  `integrations/` and `package.json`; the first three plus `package.json` stay in the image, the pruned ones
  (`docs site ovis-site crates push-relay app patches`) are not read. New top-level dirs (`relay`, `telemetry`,
  `changelog.d`, ...) are small and unread; left in place (not pruned), to keep the change to the pin.
- **CSP:** `shared/web-policy.ts` `CSP_DIRECTIVES` is identical to the copy in `nginx.conf` (scenario `ovis`: "the CSP
  equals Ovis' directives with frame-ancestors 'self'"). No nginx change.
- **Start env:** `PORT`, `HOST`, `OVIS_STATE_DIR`, `OVIS_RUNTIME`, `OVIS_HC_BIN`, `OVIS_TELEMETRY`, `OVIS_TOKEN` as before;
  the scenario's environment checks pass. No change in `run.sh`.

## Image size (local amd64 build, same context)

| Pin                    | Image size (bytes) | Ovis layer |
| ---------------------- | ------------------ | ---------- |
| old `628a60d8`         | 6,417,299,212      | 449 MB     |
| new `b8548237`         | 6,414,758,822      | ~415 MB    |

Difference: -2.5 MB on the image (-0.04 %).

## Verification

- `docker build` of `coding-assistants/` (amd64, BUILD_FROM from build.yaml): green for the old and the new pin.
- `make lint` and `make check-all`: green (prettier re-wrapped one DOCS.md paragraph).
- `internal/verify-coding-assistants.sh ovis surface hc drift docs`: ALL CHECKS PASSED (179 PASS, 0 FAIL).

## Open points

- Everything under "Known gaps" in DOCS.md still holds (real HA ingress, HTTPS cookies, file viewer, PWA).
- Possible later size work: `server/` (33 MB) and `src/` (25 MB) carry test files and sources the runtime does not read.

---
quick_id: 261205-ovp
mode: quick
scope: coding-assistants/ (+ internal/verify-coding-assistants.sh if needed), .planning/quick/
---

# Quick 261205-ovp: move the Ovis pin of PR #155 to the rebased fork

PR #155 (branch `feat/coding-assistants-ovis`, stacked on `coding-assistants`, stays open). The fork `akentner/ovis`,
branch `feat/base-path`, was rebased onto upstream `main` (`71d486632`, 5 commits). Executed inline (no subagents, user
constraint); STATE.md/state.json/ROADMAP.md stay untouched. No extra version bump: the PR is unpublished, 1.3.3-7 stays.

- Old pin: `628a60d8974875fb10bcf2e22891524d48a41653` (saved in the fork as tag `base-path-pin-628a60d89`).
- New pin: `b8548237e09ab531a5f5c6679c1d0d6a01487cec`, verified with `git ls-remote https://github.com/akentner/ovis`
  (`refs/heads/feat/base-path`), not copied from the brief.

## Checks tied to the pin (upstream restructured since v0.5.15)

- Bun build in the image: `bun --bun vite build` still the right build (package.json `build` is a cache wrapper,
  `scripts/build-cache.ts`), Vite 8 / rolldown, `base: "./"`, `dist/index.html` + `build.json`; production install after
  removing `node_modules`; what the server imports outside `server/` + `shared/` (`scripts/`, `integrations/`,
  `package.json`) is kept; the prune list and the Bun cache cleanup are re-checked against the new tree.
- CSP copy in `nginx.conf` vs `shared/web-policy.ts` `CSP_DIRECTIVES` of the new checkout (scenario `ovis` compares them).
- Start env/flags in `run.sh` against the new server (`server/index.ts`, `PORT`/`HOST`, `OVIS_*`).

## Tasks (atomic commits)

1. Dockerfile + build.yaml: `OVIS_REF` (mirrored 1:1), comments; CHANGELOG line under 1.3.3-7; DOCS/TOOLS where they
   name the pin or the base. Anything the new tree needs (prune/cache/build steps) in the same commit or its own.
2. SUMMARY (image size before/after, verify results).

## Verification

Local amd64 `docker build` before commit (baseline of the old pin built first for the size comparison), `make lint`,
`make check-all`, verify scenarios `ovis`, `surface`, `hc`, `drift`, `docs` (no host network, no foreign containers, the
script is not edited while it runs). A failing build or scenario stops the task: report the cause (fork or add-on).

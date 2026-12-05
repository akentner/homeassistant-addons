---
quick_id: 261205-slm
status: complete
version: 1.3.3-8
---

# Quick 261205-slm: slim the coding-assistants image — summary

Only Claude Code and OpenAI Codex remain. Executed inline (no subagents), STATE.md/state.json/ROADMAP.md untouched.
Baseline = `feat/coding-assistants-ovis` (`b3397ea`), built locally (amd64) as `ca-slim-base:0`.

## Commits

| # | Commit | Change |
| - | ------ | ------ |
| 1 | `2c7f088` | mcp2zigbee2mqtt layer: npm cache, node-gyp headers, better-sqlite3 sources/objects out of the layer |
| 2 | `ab8f42a` | Ovis layer trimmed by reachability (`coding-assistants/ovis-prune.py`) |
| 3 | `be6a430` | GitHub Copilot CLI removed (npm layer keeps `fx`, `mcp-server-mysql`, no npm cache) |
| 4 | `a0441c4` | OpenCode removed (binary, pins, options, port, config/MCP sync, UI rows, docs, tests, Renovate) |
| 5 | `dedb977` | one subpatch bump 1.3.3-7 → 1.3.3-8 (`make update-version NO_TAG=yes`), CHANGELOG |

## Findings that changed the plan

- **g++ was not the problem.** It was already purged in the same `RUN` (`dpkg -l` shows no g++/gcc). The 210 MB layer
  (236 MB per `docker history`) held the npm cache (80 MB), node-gyp's Node headers (61 MB), the vendored SQLite
  sources and build objects of better-sqlite3 (~20 MB) and the V8 compile cache. No multi-stage build was needed.
- **Ovis: `src/` is not imported by the server.** The bundle of `server/index.ts` reaches 739 files and none from
  `src/`; only the plugin CLI (`scripts/plugin.ts`, via `server/main.ts`) imports 13 small `src/lib` files, which stay.
  No server code opens `src/`, `relay/`, `telemetry/` or fixtures by path (the only `src/…` strings are project
  favicon candidates inside the user's own projects). `server/` itself is mostly tests (16 of 33 MB) plus fixtures. The
  big item was `node_modules` (296 MB of 415 MB): the production install pulls the whole UI toolchain (mermaid
  122 MB, lucide-react 45 MB, …), but the UI is already bundled into `dist/`; the server needs 33 packages (~16 MB).
- **bun's metafile omits modules whose exports are unused** (e.g. `fzstd`, tree-shaken but still resolved). The first
  prune attempt failed the verification bundle because of it, so the package keep-set is a textual scan of the
  remaining sources plus the dependencies of the kept packages; the second bundle is the safety net.
- **`mcp-server-mysql` stays**: it backs the `mariadb-<name>` wrappers registered for Claude Code and Codex. `fx`
  stays (works: `fx '.a + 1'`).
- **Copilot** was only the npm package and doc lines; no config, MCP sync, option or test existed.

## Size per step (local amd64 build, unpacked per `docker images`; compressed = `docker save | gzip -c | wc -c`)

| Step | Unpacked | Δ | Compressed | Layer changed |
| ---- | -------- | --- | ---------- | ------------- |
| baseline `b3397ea` | 6.41 GB (6,410,285,516 B) | | 1.765 GB | |
| 1 g++ / mcp2zigbee2mqtt | 6.23 GB (6,234,530,945 B) | −176 MB | 1.731 GB | 210 → 43 MB |
| 2 Ovis trim | 5.81 GB (5,808,611,922 B) | −426 MB | 1.661 GB | 373 → 81 MB |
| 3 Copilot out | 4.87 GB (4,872,293,583 B) | −936 MB | 1.268 GB | 673 → 161 MB |
| 4 OpenCode out | 4.10 GB (4,101,653,722 B) | −771 MB | 1.012 GB | 514 → 0 MB |
| **total** | **−2.31 GB (−36 %)** | | **−0.75 GB (−43 %)** | |

Layers above 100 MB before → after (unpacked): locale/apt base 269 → 269, Node.js 207 → 207, `uv pip` packages 337 → 337,
graphify 322 → 325, Claude Code 428 → 430, Codex 522 → 522, bun 107 → 107; OpenCode 514 → gone, Ovis 373 → 81,
npm 673 → 161, mcp2zigbee2mqtt 210 → 43. Full lists: `docker history` of the five local images (not kept).

## Removed (also in CHANGELOG and the PR text)

- Option `opencode_password`; port `4096/tcp` (+ description); `backup_exclude` `.config/opencode/cache/*`,
  `.local/share/opencode/cache/*`.
- Image: `opencode` (`/usr/local/bin/opencode`, `/root/.opencode/bin`, `/opt/opencode-initial`), ARGs `OPENCODE_VERSION`,
  `OPENCODE_SHA256_X86_64`, `OPENCODE_SHA256_AARCH64` (Dockerfile + build.yaml), `copilot` (npm `@github/copilot`),
  `/root/.opencode/bin` in PATH, env `OPENCODE_PASSWORD` (server process).
- `run.sh`: `opencode.json` handling (instructions, legacy `mcp` migration, MCP registration for `mcp_servers`,
  zigbee2mqtt, mariadb), binary seeding into `/data/opencode/bin`, `opencode serve`, `/data/.opencode-password`, MOTD
  segment, `versions.json` key `opencode`.
- Web UI: OpenCode version row and OpenCode service row of the Info view, string `ca.info.opencode.detail`.
- Docs: DOCS sections OpenCode / Upgrading opencode / `opencode_password`, TOOLS lines (`opencode`, `gh copilot`,
  `graphify opencode install` → `graphify claude install` / `graphify codex install`), README mentions.
- Tooling: `internal/update-opencode-pins.sh`, its call in `refresh-pins-ci.sh`, two Renovate rules, verify scenario
  `opencode-state`, OpenCode asserts of `mcp-servers` / `mcp-integrations`, OpenCode fixture of `test_build_metadata.py`.
- Left on the `/data` volume, untouched: `/data/.config/opencode`, `/data/.local/share/opencode`, `/data/opencode`,
  `/data/.opencode-password`.

## Verification

- Local amd64 `docker build` green before every Dockerfile commit (own tags `ca-slim-*`, removed afterwards).
- `make lint` and `make check-all` green after every commit (prettier reformatted `README.md` once, included).
- `bash internal/verify-coding-assistants.sh all` (image reused via `CA_VERIFY_IMAGE`, private network, no host
  network): **264 PASS, 0 FAIL** (all scenarios incl. `ovis`, `drift`, `docs`). Scenario `ovis` alone was green after
  commit 2 as well.
- `node --test tests/*.test.mjs` 17/17, `python -m unittest` in `coding-assistants/tests` OK (3 skipped by their own
  conditions).
- mcp2zigbee2mqtt: `node dist/index.js` starts (fails only on the missing broker), `better-sqlite3` opens a database.

## Not done / open

- `.github/workflows/opencode.yml` and `internal/verify-opencode-gate.py` (+ pre-commit hook, `docs/DEVELOPMENT.md`)
  are the repository's own CI (an `/opencode` comment bot), not the add-on image: untouched.
- `docs/CLOUDFLARE_TRAEFIK_OPENCODE.md` describes exposing the OpenCode GUI (port 4096) and is now stale: outside the
  agreed scope, left for the user to decide (delete or rewrite).
- Biggest remaining layers: `uv` cache (`/root/.cache/uv`, 328 MB, written by `uv pip` and `uv tool install`), Codex
  522 MB, Claude Code 430 MB, `mcp-server-mysql` 161 MB. A `uv cache clean`/`UV_NO_CACHE=1` in the two uv steps would be
  the next cheap win (up to ~330 MB in total); not part of this task.
- Ovis `scripts/` keeps its non-test, non-dev files (updater helper scripts opened by path, not provable by import).

---
quick_id: 261205-slm
mode: quick
scope: coding-assistants/, internal/verify-*.sh, internal/update-*-pins.sh, internal/refresh-pins-ci.sh, .github/renovate.json, .planning/quick/
---

# Quick 261205-slm: slim the coding-assistants image (only Claude Code and Codex remain)

Branch `feat/coding-assistants-slim`, stacked on `feat/coding-assistants-ovis` (PR #155). Executed inline (no
subagents, user constraint); STATE.md/state.json/ROADMAP.md stay untouched. The user is the sole user: no backward
compatibility, old options and names may disappear. Baseline = `feat/coding-assistants-ovis` at `b3397ea`.

## Tasks (atomic commits, in this order)

1. **Build toolchain out of the final layer.** The mcp2zigbee2mqtt layer installs g++ and purges it in the same
   `RUN`; measure what the layer really contains (`docker history`, `docker run ... du`) before deciding. Cure the
   measured cause (npm cache, node-gyp headers, leftover apt state), not an assumed one. Behaviour of
   mcp2zigbee2mqtt unchanged (`/opt/mcp2zigbee2mqtt/dist/index.js`).
2. **Trim the Ovis layer.** Do not assume `server/` and `src/` are unused: trace the start path
   (`bun server/index.ts`), runtime imports (including `src/` files imported by `server/` and `shared/`), update and
   plugin paths; remove only what is provably unused. Scenario `ovis` must stay green.
3. **Remove GitHub Copilot CLI.** `npm install -g @github/copilot` and every mention (README, DOCS, TOOLS, strings).
   `fx` and `mcp-server-mysql` stay if still used (`mcp-server-mysql` backs the `mariadb-<name>` wrappers that are
   registered for Claude Code and Codex, so it stays).
4. **Remove OpenCode.** Binary layer, `OPENCODE_*` ARGs/pins (Dockerfile + build.yaml), `opencode.json` handling and MCP
   sync in `run.sh`, the `opencode_password` option, port 4096, the Info view entry, docs, tests,
   `internal/update-opencode-pins.sh`, the Renovate rules, verify scenario `opencode-state`. The list of everything that
   disappears goes into CHANGELOG and the PR text. Shared pieces (MCP sync for Claude/Codex, TOOLS.md injection into
   `CLAUDE.md`/`AGENTS.md`) stay.
5. **Measure.** Image size (`docker images`, unpacked) and layer list before/after, per step where feasible, compressed
   size via `docker save | gzip -c | wc -c`.
6. **Version + docs.** One new subpatch via `make update-version` (`NO_TAG=yes` as in #154/#155), CHANGELOG with the
   breaking removals, SUMMARY.

## Out of scope / reported only

- `.github/workflows/opencode.yml` and `internal/verify-opencode-gate.py` serve the repository's own CI (GitHub action),
  not the add-on image; they stay and are reported.

## Verification

Local amd64 `docker build` (own tags `ca-slim-*`) before every Dockerfile commit, `make lint`, `make check-all`, all
verify scenarios (`all`) with `internal/verify-coding-assistants.sh` (no host network, no foreign containers, script
not edited while it runs, no parallel runs). Own test images and containers are removed afterwards. A failing build or
scenario stops the step: report the cause.

---
quick_id: 261205-rtu
status: complete
version: 1.3.3-9
base: feat/coding-assistants-slim (PR #157)
---

# Quick 261205-rtu: Codex, hc-tui and hc updatable at runtime — summary

Executed inline (no further agents). STATE.md, state.json and ROADMAP.md untouched; Claude Code untouched.

## Result

`tool-update [codex|hc-tui|hc|all] [--check]`, `tool-update --rollback codex|hc-tui`. The image versions are seeds; a
runtime update lives in `/data/.local/share/coding-assistants-tools` and wins at every start while it is strictly newer
(`sort -V`); an older or dangling persisted version never wins and is kept only as the rollback target.

## Deviations from the brief (and why)

| Brief                                                      | Done instead                                                                                   |
| ---------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Launcher dir in PATH **before** `/usr/local/bin`           | The launchers ARE in `/usr/local/bin` (re-created each start). `/usr/local/bin` is in every PATH (verified for ssh, ssh -tt, login bash/fish, ttyd, Ovis, hc terminal), so no ordering question exists. |
| Symlink switch for all three                               | Codex (package, ~465 MB): one `active` symlink, atomic. hc-tui/hc: **regular files** at their image path, switched by tmp + `mv -f`. A symlinked hc makes `hc update` write through it into the store (wrong version directory) and changes the core's command line, which the watchdog pattern `^/usr/local/bin/herdr-core` matches (it would kill the core every 5 s). |
| hc "core env is kept" (coordinator, hc 0.1.23)             | **Not true in the container**: `hc update` and `hc server restart` start the new core with the environment of the CALLER (verified with a marker variable): marker lost, watchdog would replace holder + core and the terminals die. `tool-update hc` therefore runs `hc update` under `env -i <environ of the running core>`. |
| Seed copied into `/data` if newer                          | Codex seed is never copied (implicit member, `active` -> `/opt/codex`); hc/hc-tui: the live seed is saved into the store before its first replacement, so rollback always has a target. |

## Verified in the add-on image (not on the host)

- `/usr/local/bin/herdr-core` is writable (root); `hc update` writes the resolved path and restarts the core; terminals
  and programs survive (holder keeps the PTYs, same program PID before/after); the restarted core runs the new binary.
- `hc update --from <file>` works for the same version; `HERDR_RELEASES_URL` redirects the release host (stub);
  `https://releases.herdr.dev/core/latest.json` carries version, protocol `generation` and per-target url + sha256.
- `codex update`: "Could not detect the Codex installation method" — unusable for the package layout.
- `hc-tui --upgrade` works in place (checksummed installer) but has no persistence, staging test or rollback; it is
  persisted by the watchdog tick (`tool-update --adopt`), `tool-update hc-tui` is the managed path.
- hc-tui <-> hc: capabilities come from the core's `hello`; official hc >= 0.1.18, generation 1 (hc-tui
  `docs/compatibility.md`). `tool-update hc-tui` refuses an older hc; `tool-update hc` refuses another generation (no
  `--force`).
- Codex has no checksum asset; the digest GitHub lists on `releases/expanded_assets/<tag>` (no API) matches the pinned
  digests (0.174.0 downloaded and verified for real). Fail closed when absent.

## Commits

1. `docs(quick-261205-rtu)` plan
2. `feat(coding-assistants)` tool-update, Dockerfile COPY, run.sh (`--boot` first, `--adopt` in the watchdog loop),
   `backup_exclude`
3. `test(coding-assistants)` scenarios `tools-boot`, `tools-update`
4. `docs(coding-assistants)` DOCS.md (new section _Runtime updates_), TOOLS.md, Dockerfile comment
5. `chore(coding-assistants)` bump 1.3.3-9 (`make update-version NO_TAG=yes`) + CHANGELOG

## Checks

- Local amd64 `docker build`: green (before the Dockerfile commits).
- `make lint`, `make check-all`: green.
- `internal/verify-coding-assistants.sh all`: 395 PASS, 0 FAIL (new scenarios included).
- Negative controls (checks can fail): a `tool-update` without the core environment -> marker lost, watchdog replaces
  the core, the terminal program dies, 6 FAILs; a `run.sh` without `tool-update --boot` -> 25 FAILs in `tools-boot`.
- Real hosts (manual, throw-away container): Codex 0.171.0 -> 0.174.0 with the page digest, rollback, roll-forward;
  hc 0.1.22 -> 0.1.23 via `tool-update hc` from a caller without any add-on environment (program PID unchanged, marker and
  variables kept).

## Open points

- **Login hint** (daily cached `--check` in the MOTD, switchable): not built. It needs a timer, an option and a
  scheduled network call; `--check` on demand exists.
- hc-tui's own update toast stays off (`HC_TUI_NO_UPDATE_CHECK=1`); `prefix+u` / `--upgrade` still work and are persisted.
- A bare `hc update` / `hc server restart` run **outside** an hc terminal (e.g. `ssh host hc update`) still loses the
  marker; the watchdog then replaces the core and kept terminals come back as fresh shells. Documented; `tool-update hc`
  is the safe path. Making the watchdog accept such a core would need a different identity check than the marker.
- Disk: one Codex package is ~465 MB, two kept versions ~0.9 GB in `/data` (excluded from backups).
- The Codex digest is read from GitHub's release page HTML (no API). If GitHub changes the markup, `tool-update codex`
  fails closed ("no SHA256 listed") instead of installing unchecked.
- `HC_MIN_FOR_TUI=0.1.18` and generation `1` are constants in `tool-update`, taken from hc-tui's compatibility doc.

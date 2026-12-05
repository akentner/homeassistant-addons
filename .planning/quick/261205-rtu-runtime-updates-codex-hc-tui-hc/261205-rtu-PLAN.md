---
quick_id: 261205-rtu
version: 1.3.3-9
base: feat/coding-assistants-slim (PR #157)
---

# Quick 261205-rtu: Codex, hc-tui and hc updatable at runtime

Goal: a new Codex, hc-tui or hc release must not need an add-on update (every add-on update is a notification and a
rebuild). The image keeps the pinned versions as **seeds**; a runtime update lives under `/data` and is never
overwritten by an add-on update while it is newer. Claude Code is **not touched** (it already works this way).

## Facts verified inside the add-on image (not on the host)

| Question                                    | Result                                                                                         |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `/usr/local/bin/herdr-core` writable?       | yes (root, image layer); `hc` is a symlink to it                                               |
| `hc update` writes where?                   | the **resolved** path of the running binary (`path` in its JSON); a symlink is never replaced  |
| Survives a container re-creation?           | no: the image layer is rebuilt from the image, so the seed version is back                     |
| Core env after `hc update`/`server restart` | the env of the **caller**, NOT the old core env (X_CALLER leaked in, marker lost when absent)  |
| Terminals/programs                          | survive (holder process keeps the PTYs); holder keeps running the old binary                   |
| `hc update --from <file>`                   | works, also for the same version; restarts the core; `--force` not needed                      |
| Latest hc                                   | `https://releases.herdr.dev/core/latest.json` (`version`, `generation`, per target url+sha256) |
| Test seam                                   | env `HERDR_RELEASES_URL` replaces the release host of `hc update`                              |
| `codex update`                              | "Could not detect the Codex installation method" — unusable for the package layout             |
| `hc-tui --upgrade`                          | works (root, `/usr/local/bin`), installs in place, checksum-verified; no persistence/rollback  |
| hc-tui <-> hc                               | hc-tui reads capabilities from the core's `hello`; supported: official hc >= 0.1.18, gen 1     |
| Codex checksum                              | no sha256sums asset; GitHub's asset digest is on `releases/expanded_assets/<tag>` (no API)     |

Consequences: (1) a symlinked `/usr/local/bin/herdr-core` would make `hc update` write into the store under a wrong
version directory and change the core's cmdline (the watchdog matches `^/usr/local/bin/herdr-core`), so hc and hc-tui
stay **regular files at their image paths**; (2) the "core keeps its env" assumption is false, so `tool-update hc` passes
the running core's own environment (`/proc/<pid>/environ`) to `hc update`.

## Design

One script `/usr/local/bin/tool-update` (bash, image copy of `coding-assistants/tool-update`):

```text
tool-update [codex|hc-tui|hc|all] [--check]
tool-update --rollback codex|hc-tui
tool-update --boot      # run.sh, before anything else: activate persisted versions
tool-update --adopt     # run.sh watchdog: persist a bare `hc update` / `hc-tui --upgrade`
```

Store: `/data/.local/share/coding-assistants-tools/<tool>/<version>/…` plus plain files `current` and `previous`
(version strings, written by tmp + rename). At most two versions are kept (`current` + `previous`).

- **Seed rule (boot):** `current` wins only when it is **strictly newer** than the image seed (`sort -V`); otherwise the
  seed is active and the pointers are corrected. Never a downgrade, never a lost update.
- **Codex** (package, ~465 MB): launchers `/usr/local/bin/{codex,codex-code-mode-host,codex-exec-server}` point to
  `<store>/codex/active/bin/…`; `active` is ONE symlink to a store version or the seed `/opt/codex`, switched by
  `ln -s` + `mv -T` (atomic for all three). No seed copy into `/data`: the seed is an implicit member.
- **hc-tui / hc** (single files): the live file stays `/usr/local/bin/<bin>`; a switch is tmp file + `mv -f`. Before the
  first overwrite the live (seed) binary is saved into the store, so a rollback always has its target.
- **Latest, no API:** `…/releases/latest` redirect (Codex tag `rust-vX`, hc-tui `vX`); hc: `latest.json`.
- **Codex install:** download the package, SHA256 from `expanded_assets` (fail closed when absent), unpack to
  `<store>/.staging`, layout check + `codex --version` equals the release, `mv` into the store, switch `active`.
- **hc-tui install:** tarball + `sha256sums.txt` of the release, staging, `--version`, `mv -f`; refuses when the running
  hc is older than 0.1.18 (hc-tui's documented floor).
- **hc:** no own download/checksum/rollback. `tool-update hc` runs `hc update --json` as
  `cd /homeassistant && env -i <core env> hc update` so the restarted core keeps the marker, tokens and PATH. A release
  of another protocol generation is not installed (no `--force`). Afterwards the new binary is copied to the store.
- **Adoption:** `--adopt` compares the live mtime of hc / hc-tui with a stamp (one `stat` per tick) and stores a version
  that was installed by hand, so `hc update` and `hc-tui --upgrade` are persisted too.
- `versions.json` and the MOTD are refreshed after every change. Errors (network, checksum, layout) leave the running
  install untouched. `flock` keeps two runs apart.
- No background auto-update. The login hint (daily cached check) is NOT built: it needs a timer, an option and a network
  call on a schedule; reported as an open point.

## Steps (atomic commits)

1. `feat(coding-assistants): tool-update` — script, Dockerfile COPY, run.sh (`--boot`, watchdog `--adopt`), backup_exclude.
2. `test(coding-assistants): verify scenario tools-update` — stub release host, all scenarios below.
3. `docs(coding-assistants): runtime updates` + `chore(coding-assistants): bump to 1.3.3-9` (via `make update-version`).
4. `docs(quick-261205-rtu): summary`.

## Verify scenario `tools-update` (internal/verify-coding-assistants.sh)

- seed vs persisted: persisted older -> seed active; persisted newer -> persisted active; equal; after a re-creation on
  the same `/data` the persisted update survives; stale pointers are corrected.
- stub release host (private docker network): wrong checksum -> abort, install unchanged; correct -> active
  (`codex --version`, `hc-tui --version`), `--check` changes nothing, rollback, never more than two versions.
- hc: running terminal with a program, `tool-update hc` (patched copy served through `HERDR_RELEASES_URL`) -> program PID
  and terminal unchanged, core restarted, core env still carries the marker and the add-on env, watchdog does not
  replace it, new hc persisted and active after a re-creation.
- PATH: `codex`/`hc-tui`/`hc` resolve to the same binary in `ssh -tt`, `ssh <cmd>`, a ttyd shell, run.sh processes
  and the Ovis environment (`OVIS_HC_BIN`).

## Done when

`make lint`, `make check-all`, local amd64 `docker build`, `verify-coding-assistants.sh` (all scenarios) are green, the
PR (base `feat/coding-assistants-slim`) is open, nothing merged or tagged, test images/containers removed.

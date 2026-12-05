---
quick_id: 261204-ssh
mode: quick
scope: coding-assistants/ SSH round trip of the hc-attach scenario (internal/verify-coding-assistants.sh)
---

# Quick 261204-ssh: verify the SSH round trip of hc-attach

Port 2222 clashed with the host sshd under `--network host`, so the real SSH round trip was never verified.
Executed inline (no subagents, user constraint). STATE.md/state.json/ROADMAP.md stay untouched in this worktree.

## Task 1 - verify against a real container (no host network)

- `docker build` of the add-on from this branch (own tag), container with a published FREE host port -> 2222.
- Run `run.sh` against a stub Supervisor API (as the verify script does), log in with `ssh` from the host.
- (1) login hook attaches to the shared hc session (hc-tui); (2) `HC_TERMINAL_ID` / `CODING_ASSISTANTS_NO_ATTACH`
  guards (no nesting) and no attach for non-interactive commands; (3) terminals survive disconnect/reconnect.
- Clean up containers, image, keys, scratch dir.

## Task 2 - fix what is broken (own atomic commit per fix)

- Fix add-on or verify script (e.g. port choice) only if a check fails or the test itself is flawed.
- `make lint` + `make check-all` green; Dockerfile changes only after a green local build.

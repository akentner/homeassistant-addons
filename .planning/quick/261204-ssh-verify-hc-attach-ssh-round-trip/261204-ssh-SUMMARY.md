---
status: complete
quick_id: 261204-ssh
---

# Quick 261204-ssh: SSH round trip of hc-attach

Executed inline (no subagents). STATE.md/state.json/ROADMAP.md untouched.

## Result: the SSH round trip works

Verified by hand against a real container built from this branch (no `--network host`, SSH published on free host port
`127.0.0.1:22222` -> 2222, `ssh -tt` from the host through a PTY), then again by the verify script:

1. Interactive login: the login shell is replaced by `hc-tui` (parent `sshd`, `SSH_CONNECTION` set, no
   `HC_TERMINAL_ID`); the client renders terminal `main` (screen incl. a running program) once its terminal queries
   (OSC 10/11/4, DA) are answered. Two concurrent logins give two `hc-tui` clients on one core.
2. Guards: `ssh host cmd` (with and without `-tt`) runs a plain non-interactive shell, no `hc-tui`;
   `CODING_ASSISTANTS_NO_ATTACH=1`, `HC_TERMINAL_ID` and missing `SSH_CONNECTION` keep the login shell.
3. Survival: SIGKILL/SIGTERM of the SSH clients leaves no `hc-tui`, the core pid and terminal `main` (and `sleep 4242`
   started in it) are unchanged; a reconnect attaches again.

## Findings

- Test flaw 1: the harness reached its stub Supervisor via `host.docker.internal`; this host's firewall drops
  container -> host traffic, so the container never became ready (hence `--network host` and the 2222 clash).
  Fixed: stub runs as a sidecar container on a private docker network.
- Test flaw 2: the bind-mounted `/data` belongs to the host user, sshd (StrictModes) rejected `authorized_keys`
  (`Permission denied (publickey)`), and the old "produced output" check counted that error as success. Fixed.
- Add-on bug (found by the full suite, scenario codex-state): `/data/.codex` ended up with mode 755 because
  `cp -a /root/.codex/. /data/.codex/` copies the source directory mode after the `chmod 700`. Fixed in run.sh
  (chmod after the merge) + CHANGELOG line.

## Commits

- `fix(coding-assistants): keep /data/.codex private after merging /root/.codex`
- `test(coding-assistants): verify the hc-attach SSH round trip without host network`

## Verification

- Local `docker build` green (twice); `make lint`, `make check-all` green; shellcheck clean.
- verify script `all` against the final image: 230 PASS, 0 FAIL (hc-attach incl. the new checks).
- Cleanup: test containers, sidecar stub, network, images and keys removed.

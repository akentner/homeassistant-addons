---
status: complete
quick_id: 261204-om7
---

# Quick 261204-om7: herdr -> herdr-core (hc) + hc-tui

Ovis was dropped by user decision (no base-path support upstream); the herdr plugins and herdr-web-service were removed
without replacement.

## Done

- hc 0.1.23 and hc-tui 0.1.27 replace herdr (SHA256-pinned, amd64 only, no API call at build time).
- run.sh starts the hc core and a watchdog; coding-assistants-attach attaches every client with hc-tui.
- Removed: herdr plugins, herdr-web-service with its subpath patch, the option `herdr_web_password`, the nginx
  `/services/` route, the Services tab, the spike script.
- DOCS, README, CHANGELOG (1.3.3-6) and tests updated; the web UI is documented as missing until an Ovis solution exists.

## Verification

- Local amd64 `docker build` green for both Dockerfile states; `nginx -t` ok in the image.
- `make lint`, `make check-all`, node tests (all files) and python unittests green.
- verify script: drift, docs, hc-core, surface, hc-attach pass against the built image with `--network host`, except
  the sshd round trip (host port 2222 is taken on this machine, the check hit the host's sshd).

## Findings

- hc commands start a stopped core with the caller's environment; clients probe the socket directly.
- A core respawned by hc's holder has no add-on environment; the watchdog replaces it (marker variable).

## Open

- Version bumped to `1.3.3-6` (add-on-only subpatch) instead of `VERSION=<current upstream>`, because the latter would
  reset the subpatch to `-0` and push a tag.

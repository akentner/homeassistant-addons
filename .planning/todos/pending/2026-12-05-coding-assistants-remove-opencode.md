---
created: 2026-12-05T10:21:25.493Z
title: coding-assistants - remove OpenCode completely from the add-on
area: coding-assistants
severity: major
files:
  - coding-assistants/Dockerfile (OpenCode download, ARG pin + SHA256)
  - coding-assistants/build.yaml (OPENCODE_VERSION / pin args)
  - coding-assistants/config.yaml (description, port 4096/tcp, opencode cache excludes, opencode_password)
  - coding-assistants/run.sh (~59 references: server start, password, config/MCP sync)
  - coding-assistants/DOCS.md, README.md, TOOLS.md
  - coding-assistants/app/web/static/app.mjs, strings.de.mjs, strings.en.mjs
  - coding-assistants/tests/app.test.mjs, tests/test_build_metadata.py
  - .github/renovate.json, .github/workflows/opencode.yml
  - internal/update-opencode-pins.sh, internal/refresh-pins-ci.sh, internal/verify-opencode-gate.py,
    internal/verify-coding-assistants.sh
---

## Problem

The user decided (2026-12-05, brainstorming session) to remove OpenCode completely from the coding-assistants add-on.
Only Claude Code and Codex are used (Homelab-KB decision "coding-assistants: nur Claude Code und Codex"); OpenCode still
ships on `main` and on branch `coding-assistants`: binary in the image, OpenCode server on port 4096, the
`opencode_password` option, MCP sync, Renovate tracking, a pin-refresh workflow and verify scripts.

Port 4096 is also exposed publicly as `opencode.akentner.de` through the `webhook-tunnel` (homelab-infra,
`tofu/main.tf` ingress rule). It sits behind a live Cloudflare Access app that Tofu does not manage (homelab-infra
issue #5). Removing it shrinks the image and closes an unused public entry point.

## Solution

Own branch `fix/coding-assistants-remove-opencode` from `origin/main`, via `/gsd:quick`.

1. **Order:** homelab-infra side first (see its `.planning/TODO.md`, section "coding-assistants: OpenCode removal"):
   remove the ingress rule and the Gatus probe on Tailscale:4096, otherwise the probe alerts once the port is gone.
2. Remove OpenCode from Dockerfile, build.yaml pins, config.yaml (port 4096, `opencode_password`, cache excludes,
   description), run.sh, web app strings, tests, docs.
3. Remove repo tooling: `.github/workflows/opencode.yml`, Renovate rule, `internal/update-opencode-pins.sh`,
   `internal/verify-opencode-gate.py`, OpenCode parts of `refresh-pins-ci.sh` and `verify-coding-assistants.sh`.
4. CHANGELOG: list `opencode_password` and port 4096 as breaking removals (no backward compatibility needed, sole user).
5. Bump the subpatch via `make update-version`; local `docker build` before commit (Dockerfile change).
6. Leftover user data under `/data` (`.config/opencode`, `.local/share/opencode`): decide whether `run.sh` deletes it
   once or leaves it.

Out of scope: GitHub Copilot CLI (the KB decision also mentions it; the user only asked for OpenCode).

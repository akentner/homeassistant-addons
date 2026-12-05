---
quick_id: 261205-uvc
version: 1.3.3-8
---

# Quick 261205-uvc: keep the uv cache out of the coding-assistants image

- Origin: `uv pip install --system` and `uv tool install graphifyy` fill `/root/.cache/uv` (~330 MB, two layers).
  The uv installer itself writes no cache.
- Change: `UV_NO_CACHE=1` as a prefix of both `RUN` steps (not `ENV`), so the cache never enters the layer and runtime
  uv keeps caching. Claude Code and Codex are untouched. No version bump; CHANGELOG line under 1.3.3-8.
- Verify: local amd64 build, graphify runs, system packages import, runtime `uv` works, lint, check-all, verify script.

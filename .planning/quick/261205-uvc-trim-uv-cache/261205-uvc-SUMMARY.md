---
quick_id: 261205-uvc
status: complete
version: 1.3.3-8
---

# Quick 261205-uvc: uv cache trimmed — summary

Executed inline, STATE.md/state.json/ROADMAP.md untouched.

| Step | Layer before | Layer after |
| ---- | ------------ | ----------- |
| `uv pip install --system …` | ~171 MB + cache | 171 MB (`docker history`) |
| `uv tool install graphifyy` | ~173 MB + cache | 173 MB (`docker history`) |

- Size: unpacked 4.10 GB → 3.67 GB, compressed (`docker save | gzip -c | wc -c`) 1.012 GB → 0.930 GB.
- `/root/.cache/uv` does not exist in the image. At runtime `uv` recreates it on demand (184 KB after one tool
  install); `graphify` runs, `yaml websockets paho dotenv pymysql cryptography` import, `http`/`mycli` run.
- Checks: local build green, `make lint`, `make check-all`, `verify-coding-assistants.sh` all green (reused the built
  image via `CA_VERIFY_IMAGE`).

---
status: complete
---

# Quick: authentik `email_password` as password field (2026.11.0-1)

- `config.yaml` schema: `email_password` is `password?` (default `""` unchanged). Other email keys unchanged.
- Review: `email_password` is a genuine SMTP credential. `email_username` is a login name, stays `str?`.
- Read path: `run.sh:102` uses `bashio::config 'email_password' ''` (Supervisor API, real value), so it is
  type independent. `run.sh` unchanged.
- Docs: `DOCS.md` option table, `CHANGELOG.md` entry 2026.11.0-1 (Security + Breaking).
- Version via `make update-version`: config `2026.11.0-1`, build `2026.11.0`, README badge `v2026.11.0`.
- Deviation: base was origin/main 569f7ee (plan: same version 2026.11.0-0), no change in effect.
- Not done: live check of the Supervisor options API (no running instance touched).

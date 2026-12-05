---
status: planned
addon: authentik
base: origin/main 569f7ee (authentik 2026.11.0-0)
---

# Quick: authentik `email_password` as password field

- Goal: the SMTP password is no longer returned in plain text by the Supervisor API. Reference: coding-assistants
  `f38db22` (PR #160): `str` options come back in clear text from the API, only `password` fields are masked.
- Scope: one option, `email_password`. Plan only, nothing is implemented here.

## Facts found (origin/main 569f7ee)

- `authentik/config.yaml:31` default `email_password: ""`; `:42` schema `email_password: "str?"` (all neighbours stay
  `str?`/`int?`/`bool?`: `email_host`, `email_from`, `email_username`).
- `authentik/run.sh:102` reads it with `bashio::config 'email_password' ''` and exports `AUTHENTIK_EMAIL__PASSWORD`
  (only inside the `EMAIL_HOST` branch, lines 93-103). No jq, no direct options.json parsing.
- `authentik/DOCS.md:14` documents the option in the options table; `authentik/CHANGELOG.md` is upstream release notes
  (top entry 2026.11), no add-on-only entries yet.
- Other secret-like options: none found (`email_username` is an SMTP login name, not secret; keep `str?`).
- Doc check: <https://contributors.home-assistant.io/apps/guides/options/> (schema types): `password` = "Text, shown
  hidden", optional with the usual `?` suffix; the example schema uses `password` inside a list of objects. Note: the
  Supervisor checks `password` values against Have I Been Pwned and only warns, it does not block.

## Tasks

1. Review: confirm `email_password` is a genuine secret (SMTP credential, yes). Result recorded in SUMMARY.md.
2. `authentik/config.yaml:42`: `email_password: "str?"` -> `"password?"`. Keep the default `""` at line 31 and leave the
   other email keys unchanged.
3. Check run.sh: `bashio::config` asks the Supervisor API for the real value of the add-on's own options, so the type
   does not matter (verified at `run.sh:102`). Nothing to change; record the finding.
4. `authentik/DOCS.md:14`: describe `email_password` as a password field (masked in the UI, not returned in plain text
   by the Supervisor API); keep the table within 120 columns.
5. `authentik/CHANGELOG.md`: add an add-on-only entry on top, heading in the `## 2026.11.0-1` style used by
   phone-logger. Content: Security (`email_password` is a password field now) and Breaking (UI masks it; stored value
   unchanged, no migration; check in YAML mode). The file is replaced by upstream notes on the next upstream bump, so
   keep the entry short.
6. Version: re-read `authentik/config.yaml` at execution time (auto-update may have moved it); with 2026.11.0-0 run
   `make update-version ADDON=authentik VERSION=2026.11.0-1`. Never edit versions by hand.
7. Verify: `make validate-addons`, `make validate-versions`, `make lint` (or `pre-commit run` on the changed files).

## Goal-backward verification (observable truths)

- `grep -n email_password authentik/config.yaml` shows `"password?"` in the schema and `""` as default.
- `yq eval --unsafe '.schema.email_password' authentik/config.yaml` prints `password?`.
- `run.sh` is unchanged in the diff; `git diff --stat` touches only `authentik/{config.yaml,build.yaml,README.md,
  DOCS.md,CHANGELOG.md}` and `.planning/quick/`.
- `make validate-versions` passes: config `2026.11.0-1`, build `2026.11.0`, README badge `v2026.11.0`.
- Optional live check after release (not done in this plan, no running instance is touched): Supervisor options API
  shows the value masked.

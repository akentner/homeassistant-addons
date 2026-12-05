---
status: executed
addon: litellm
base: origin/main 569f7ee (litellm 1.112.1-0)
---

# Quick: litellm `env.*[].value` as password fields

- Goal: env var values are no longer returned in plain text by the Supervisor API. Reference: coding-assistants
  `f38db22` (PR #160, `env_vars[].value` -> `password`).
- Scope: `env.valkey[].value` as requested; **decision needed** for `env.litellm[]` and `env.postgres[]` (see below).
  Plan only, nothing is implemented here.

## Facts found (origin/main 569f7ee)

- `litellm/config.yaml:53-62` schema `env.{litellm,postgres,valkey}` are lists of `name: match(^[A-Z][A-Z0-9_]*$)` plus
  `value: "str"`. Defaults at line ~39-42 (`env: litellm: [] ... valkey: []`). `master_key`/`salt_key` already are
  `password?` (lines 50-51).
- `litellm/run.sh:110-119`: `env.valkey[]` entries are exported with
  `jq` from `/data/options.json` (`_name`/`_value`), only logged as `env.valkey: <name> set` (no value). Same for
  `env.litellm` (83-89) and `env.postgres` (99-106). Schema type is irrelevant for jq.
- `litellm/DOCS.md:108,117-161`: `env.valkey` is documented as "future expansion and operator experimentation";
  only example `VALKEY_PASSWORD` (not translated into `--requirepass`, valkey is bound to 127.0.0.1). The add-on
  itself consumes no valkey env value, so today `valkey` entries hold either a secret (`VALKEY_PASSWORD`) or arbitrary
  experimental knobs. Nothing guarantees only secrets.
- Mixed content in the sibling lists: the DOCS example puts `LITELLM_LOG=DEBUG` (not secret) next to
  `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY` (secret) in `env.litellm`; `env.postgres` example is
  `POSTGRES_INITDB_ARGS` (not secret). **Finding:** `env.litellm[].value` is the most likely place for real secrets
  (cloud and provider keys) and is not covered by the original scan.
- Doc check: <https://contributors.home-assistant.io/apps/guides/options/> (schema types): `password` = "Text, shown
  hidden", valid in list-of-objects entries (the docs' own `logins` example). Repo precedent: coding-assistants
  `env_vars: - name: str / value: password` (f38db22). `name` keeps the `match(...)` regex (separate key).

## Tasks

1. Review (record result in SUMMARY.md): `env.valkey[].value` is only secret-bearing in practice, but unused by the
   add-on; `env.litellm[].value` mixes secrets and plain values; `env.postgres[].value` mostly plain.
2. Decide scope (ask the maintainer one question): recommended = all three lists as `password` (one consistent
   schema, mirrors coding-assistants `env_vars`; cost: all values masked incl. `LITELLM_LOG=DEBUG`, review in YAML
   mode). Alternative = `valkey` and `litellm` only. Minimal (`valkey` only) leaves the AWS-key leak open.
3. `litellm/config.yaml`: `value: "str"` -> `"password"` for the chosen lists (lines ~55, 58, 61). `name` regex and
   defaults unchanged.
4. Check code: `run.sh` reads values via `jq -r '.value'` from options.json; confirm no `bashio::config` call on
   `env.*[].value` and that values are never echoed to the log (current lines only log the name).
5. `litellm/DOCS.md` (options table line ~106-108 and the "Each `env.*` list entry" sentence at line 113): state that
   `value` is a password field, masked in the UI and not returned in plain text by the Supervisor API.
6. `litellm/CHANGELOG.md`: add `## 1.112.1-1` on top: Security (value fields) and Breaking (UI masks all `env.*`
   values, including non-secret ones; stored values unchanged; no migration; review in YAML mode). File is upstream
   notes, replaced on the next upstream bump, so keep it short.
7. Version: re-read `config.yaml` at execution time (auto-update moves litellm often); with 1.112.1-0 run
   `make update-version ADDON=litellm VERSION=1.112.1-1`. Never edit versions by hand.
8. Verify: `make validate-addons`, `make validate-versions`, `make lint`.

## Goal-backward verification (observable truths)

- `yq eval --unsafe '.schema.env.valkey[0].value' litellm/config.yaml` prints `password` (and the same for the other
  lists if included in scope); `name` still prints the `match(^[A-Z][A-Z0-9_]*$)` regex.
- `run.sh` unchanged in the diff; `git diff --stat` touches only `litellm/{config.yaml,build.yaml,README.md,DOCS.md,
  CHANGELOG.md}` and `.planning/quick/`.
- `make validate-versions` passes: config `1.112.1-1`, build `1.112.1`, README badge `v1.112.1`.
- Empty `env.*: []` defaults still validate (no entry means no password field to fill).

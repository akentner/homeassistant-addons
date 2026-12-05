---
status: done
addon: litellm
version: 1.112.2-1
---

# Summary: litellm `env.*[].value` as password fields

## Done

- `litellm/config.yaml`: `schema.env.litellm[].value` and `schema.env.valkey[].value` changed from `str` to
  `password`. `env.postgres[].value` unchanged (scope decision: mostly plain values). `name` regex and defaults
  unchanged.
- `litellm/DOCS.md`: documented the masked `value` fields.
- `litellm/CHANGELOG.md`: `## 1.112.2-1` entry (Security, Breaking: UI masks all values of both lists).
- Version via `make update-version ADDON=litellm VERSION=1.112.2-1` (config `1.112.2-1`; rebased onto main 1.112.2-0).

## Review result (task 1 / 4)

- `run.sh` reads values only via `jq -r '.value'` from `/data/options.json` (lines 83-119); no `bashio::config` call
  on `env.*[].value`, values never logged (only names). Reading is type independent, `run.sh` is unchanged.
- `env.valkey[].value` is unused by the add-on itself; `env.litellm[].value` mixes secrets (cloud keys) and plain
  values (`LITELLM_LOG`).

## Deviations

- Scope decision by the maintainer: `litellm` + `valkey` only (plan recommended all three lists).
- `run.sh:~72` comment still says `value` is an unconstrained string; left untouched on purpose (`run.sh` unchanged).

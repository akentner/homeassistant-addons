---
status: planned
addon: phone-logger
base: origin/main 569f7ee (phone-logger 1.0.6-1)
---

# Quick: phone-logger `mqtt.password` and webhook header values as password fields

- Goal: no MQTT password and no webhook header value is returned in plain text by the Supervisor API. Reference:
  coding-assistants `f38db22` (PR #160).
- Scope: `mqtt.password`, `output_webhooks[].headers[].value`. Plan only, nothing is implemented here.

## Facts found (origin/main 569f7ee)

- `phone-logger/config.yaml:39` default `mqtt.password: ""`; `:99` schema `password: str?` (inside `mqtt:`, next to
  `username: str?`, `host: str?`).
- `phone-logger/config.yaml:64-69` schema `output_webhooks: - url: url / method: list(GET|POST)? / headers: - key: str /
  value: str`. Default `output_webhooks: []` (line 31). Header `value` is required, `key` is plain text.
- `phone-logger/generate_config.py` reads `/data/options.json` as JSON (`OPTIONS_PATH`, line 13): `mqtt.password` is
  copied if truthy (`for key in ("client_id", "username", "password")`, line ~126), `headers` is passed through
  unchanged as `wh.get("headers", [])` (line ~113). No schema-type dependence. `run.sh` only calls the generator.
- `phone-logger/DOCS.md` documents neither `mqtt` nor `headers` (it describes the old adapter format, e.g. `url`
  only for webhooks). `phone-logger/CHANGELOG.md` top entry is `## 1.0.6-1` (add-on-only style).
- Side findings: `generate_config.py:104` reads `wh.get("name")` but the schema has no `name` key; the webhook `url`
  (type `url`) may carry a token but cannot be a `password` type, so it stays visible: note in DOCS, do not fix here.
- Doc check: <https://contributors.home-assistant.io/apps/guides/options/> (schema types): `password` = "Text, shown
  hidden", also valid inside a list of objects (the docs' own example `logins: - username: str / password: password`)
  and as `password?`. Repo precedent: `coding-assistants/config.yaml` `mycli.connections[].password: password?`.

## Tasks

1. Review `mqtt.password`: genuine secret (broker credential, yes). `mqtt.username` stays `str?`.
2. Review `headers[].value`: only partly secret. `Authorization`/`X-Api-Key` values are secrets, `Content-Type` or
   `Accept` are not. Consequence of `password`: every header value is masked in the UI, including harmless ones, and
   the Supervisor never returns any of them in clear text. `key` stays `str` (header names are not secret, and this
   keeps the entry recognisable in the masked list). Alternative (not recommended): keep `str` and accept the leak.
   Record the decision in SUMMARY.md.
3. `phone-logger/config.yaml`: `mqtt.password: str?` -> `password?` (line 99); `headers[].value: str` -> `password`
   (line ~69, stays required to avoid changing validation). Defaults unchanged.
4. Check code: `generate_config.py` reads both values from options.json by key (see Facts); confirm with a local run
   against a fixture options.json that the generated YAML contains `password` and the header values unchanged
   (`python3 phone-logger/generate_config.py` with `OPTIONS_PATH` patched or a temp copy; do not print values).
5. `phone-logger/DOCS.md`: add a short "MQTT and webhook secrets" section: `mqtt.password` and header `value` are
   password fields (masked in the UI, not returned in plain text by the Supervisor API); `url` is not masked, so do not
   put tokens in it.
6. `phone-logger/CHANGELOG.md`: new `## 1.0.6-2` entry on top: Security (the two fields) and Breaking (UI masks all
   header values, including non-secret ones; stored values unchanged, no migration; use YAML mode to review).
7. Version: re-read `config.yaml` at execution time; with 1.0.6-1 run
   `make update-version ADDON=phone-logger VERSION=1.0.6-2`. Never edit versions by hand.
8. Verify: `make validate-addons`, `make validate-versions`, `make lint`.

## Goal-backward verification (observable truths)

- `yq eval --unsafe '.schema.mqtt.password' phone-logger/config.yaml` prints `password?`;
  `yq eval --unsafe '.schema.output_webhooks[0].headers[0].value' ...` prints `password`.
- Fixture run of `generate_config.py` produces the same `output_adapters` as before the change (diff of generated
  YAML is empty; values compared via hash or `diff`, not printed).
- `git diff --stat` touches only `phone-logger/{config.yaml,build.yaml,README.md,DOCS.md,CHANGELOG.md}` and
  `.planning/quick/`; `generate_config.py` and `run.sh` unchanged.
- `make validate-versions` passes: config `1.0.6-2`, build `1.0.6`, README badge `v1.0.6`.
- Existing installs with `output_webhooks: []` and empty `mqtt.password` still validate (optional/empty values).

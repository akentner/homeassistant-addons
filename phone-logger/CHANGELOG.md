## 1.0.6-2

### Security

- **Secret options are now `password` fields.** With the type `str`, the Supervisor API returned these values in plain
  text. Changed: `mqtt.password` and the `value` of every `output_webhooks[].headers` entry.

### Changed

- **Breaking:** the options UI masks every webhook header `value`, including non-secret ones such as `Content-Type`.
  Stored values stay unchanged and `generate_config.py` reads them as before; check the values in YAML mode if the
  masked field is hard to verify. No migration needed.

## 1.0.6-1

- Use the `app_config` map type (requires Supervisor >= 2026.07.1)

**Full Changelog**: <https://github.com/akentner/phone-logger/compare/v1.0.5...v1.0.6>

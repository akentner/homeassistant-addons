---
status: complete
---

# Summary

`mqtt.password` and `output_webhooks[].headers[].value` are `password` fields now (1.0.6-2). Header `key` stays `str`.
Decision: all header values are masked, including harmless ones such as `Content-Type`, so the Supervisor never returns
any of them in clear text. Verified: `generate_config.py` reads `/data/options.json` as plain JSON, so it is independent
of the schema type; `generate_config.py` and `run.sh` are unchanged.
Side findings (not fixed): the webhook `url` stays type `url` (may carry a token, cannot be `password`);
`generate_config.py:104` reads `wh.get("name")` but the schema has no `name` key.

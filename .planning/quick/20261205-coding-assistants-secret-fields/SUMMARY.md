---
status: complete
---

# Summary

`ha_token`, `env_vars[].value` and `mcp_servers[].url` are `password` fields now (1.3.3-16). `mcp_servers[].url` is
feasible: list-of-objects `password?` already works for `mycli.connections[].password`, and run.sh is unaffected.
Side finding: DOCS.md documents `args`/`env` for `mcp_servers`, but the schema has no such keys.

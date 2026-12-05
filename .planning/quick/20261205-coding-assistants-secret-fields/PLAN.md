# Quick: coding-assistants secret options as password

- Goal: no secret option is returned in plain text by the Supervisor API.
- Tasks: `ha_token`, `env_vars[].value`, `mcp_servers[].url` -> `password` in `coding-assistants/config.yaml`;
  DOCS.md and CHANGELOG.md; subpatch bump to 1.3.3-16 via `make update-version`.
- Verify: `pre-commit run` on the changed files, `make validate-versions`. run.sh reads values through jq/bashio from
  `/data/options.json`, which is independent of the schema type.
- Out of scope: other add-ons (report only), `hassio_role` (analysis only), `STATE.md` (main worktree).

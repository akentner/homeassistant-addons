# Home Assistant Add-on: Coding Assistants

[![Release][release-shield]][release] ![Project Stage][project-stage-shield] ![Project Maintenance][maintenance-shield]

Terminal environment with Claude Code, OpenCode, OpenAI Codex and GitHub Copilot CLI in hc sessions — accessible via SSH
and web terminal.

## About

This add-on provides a persistent development terminal inside Home Assistant with four AI coding assistants
pre-installed:

- **Claude Code** (`claude`) — Anthropic's coding agent in the terminal
- **OpenCode** (`opencode`) — OpenCode 2 AI agent (web/API server on port 4096)
- **OpenAI Codex** (`codex`) — OpenAI's coding agent in the terminal (`codex login --device-auth`)
- **GitHub Copilot CLI** (`copilot`) — GitHub Copilot in the terminal

Sessions are managed by **herdr-core (hc)** and shown with **hc-tui**: SSH and the web terminal attach to one shared
session that survives disconnects. The terminal is reachable via HA ingress (web) and SSH on a published port; Ovis
shows the same terminals in a web UI.

Access to your HA configuration directory (`/homeassistant`) is included so the assistants can read and modify your
automations, scripts, and configs directly.

## Features

- SSH server with public-key authentication (port configurable via HA network settings)
- Web terminal via HA ingress (no port forwarding needed)
- **Services** tab with the [Ovis](https://github.com/devswha/ovis) web UI for the hc terminals and agents (a fork with
  base-path support, token login via the `ovis_token` option)
- Shared Admin UI shell with Home Assistant theme sync and compact navigation with icons
- Persistent hc session (spaces, tabs, panes) shared between SSH and web terminal
- Claude Code with a persistent, self-updating install, persisted login state and the add-on's MCP servers registered
- Environment variables injected into every session (API keys, tokens)
- Full tool suite: `git`, `gh`, `jq`, `yq`, `rg`, `fd`, `fzf`, `bat`, `lazygit`, `bun`, `uv`, `task`, `httpie`,
  `shellcheck`

## Configuration

See [DOCS.md][docs] for all configuration options.

Quick start — minimal config:

```yaml
authorized_keys:
  - "ssh-ed25519 AAAAC3... user@host"
# claude_code_oauth_token: "<token>"
env_vars:
  - name: ANTHROPIC_API_KEY
    value: sk-ant-...
  - name: GITHUB_TOKEN
    value: ghp_...
```

[docs]: https://github.com/akentner/homeassistant-addons/blob/main/coding-assistants/DOCS.md
[release-shield]: https://img.shields.io/badge/version-v1.3.3-orange.svg
[release]: https://github.com/akentner/homeassistant-addons/tree/v1.3.3
[maintenance-shield]: https://img.shields.io/maintenance/yes/2026.svg
[project-stage-shield]: https://img.shields.io/badge/project%20stage-experimental-orange.svg

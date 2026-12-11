# Coding Assistants — Configuration

## Options

### `log_level`

Log verbosity: `debug`, `info` (default), `warning`, `error`.

### `authorized_keys`

List of SSH public keys allowed to log in. One key per list entry.

```yaml
authorized_keys:
  - "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI... user@host"
  - "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAAB... user2@host"
```

At least one key is required to use SSH. The web terminal (ingress) is always available.

For outbound SSH, the add-on stores `~/.ssh` under `/data/.ssh`. Host aliases in `~/.ssh/config`, trusted hosts in
`~/.ssh/known_hosts` and client keys stored in that directory survive add-on updates. Add-on backups can therefore
contain private SSH keys. The add-on regenerates `~/.ssh/authorized_keys` from the option above at startup.

### `terminal_font_size`

Font size for the web terminal. Default: `16`.

### `terminal_theme`

Color theme for the web terminal. Options:

- `default` — browser default
- `solarized-dark`
- `solarized-light`
- `monokai`
- `tomorrow-night`
- `zenburn`

### `ha_url` and `ha_token`

`ha_url` (default `http://homeassistant:8123`) and `ha_token` (a Home Assistant long-lived access token) are exported as
`HA_URL` and `HA_TOKEN` for `ha-api` and `ha-ws`. `ha_token` is a password field: masked in the UI and not returned in
plain text by the Supervisor API.

### `env_vars`

Environment variables injected into every session (SSH and web terminal). Use this for API keys and tool configuration.
`value` is a password field: masked in the UI and not returned in plain text by the Supervisor API.

```yaml
env_vars:
  - name: ANTHROPIC_API_KEY
    value: sk-ant-...
  - name: GITHUB_TOKEN
    value: ghp_...
  - name: OPENAI_API_KEY
    value: sk-...
```

Every entry is also written to the shell profile files (`/etc/profile.d/00-coding-assistants.sh` and the fish `conf.d`
file in `/data/.config/fish`). For Claude Code credentials use the dedicated password options below instead: they are
exported into the process environment only and never reach a file.

### `claude_code_oauth_token`

Optional password. A long-lived Claude Code OAuth token (for example created with `claude setup-token` on a machine with
a browser). When set, it is exported as `CLAUDE_CODE_OAUTH_TOKEN` into the process environment of the processes the
add-on starts: the web terminal and the hc core, and with it every hc terminal (SSH logins attach to those terminals).
Claude Code then runs without an interactive login. A plain SSH shell obtained with the
[escape hatch](#plain-shell-instead-of-hc-tui) is not started by the add-on and should not be expected to have it.

The value is never written to the profile files, to `/data` or to the add-on log (the log only states that the variable
was exported). Leave the option empty to log in interactively with `claude login` instead, see
[Claude Code](#claude-code).

### `anthropic_api_key`

Optional password. An Anthropic API key, exported as `ANTHROPIC_API_KEY` into the same process environment as above
(and, like the OAuth token, never written to a file or the log).

Precedence and interplay:

- When both `anthropic_api_key` and `claude_code_oauth_token` are set, Claude Code uses the API key; the first
  interactive start asks once to approve it.
- An `env_vars` entry with the same name (`ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN`) is applied afterwards and
  overrides the option. Such an entry is also written to the profile files, see `env_vars`.
- An empty option exports nothing, so Claude Code falls back to the credentials of `claude login`.

### `openai_api_key`

Optional password. An OpenAI API key, exported as `OPENAI_API_KEY` into the same process environment as the Claude
options (never written to a file or the log). An empty option exports nothing, so Codex uses the ChatGPT login of
`codex login --device-auth`, see [OpenAI Codex](#openai-codex).

### `ovis_token`

Optional password. The token that signs you in to the [Ovis web UI](#web-ui) (Services tab). Ovis is never open: without
this option the add-on generates a token once, stores it in `/data/.ovis-token` (mode 600) and keeps it across restarts;
read it with `cat /data/.ovis-token` in the terminal. The value is passed to the Ovis process only, never exported to
the shells (or to the hc core and its terminals), written to the profile files or logged. An empty option is not "no
login": nginx reaches Ovis as a local client, and Ovis lets a local client in without a login when no token is set,
which would open it to every container that can reach port 8099 (see the note under [Web UI](#web-ui)).

The Ovis login first shows a **Pairing code** field. That is not the token and is not needed: enter the token under
**Have an access token instead?**. The add-on log names the token source at startup (never its value).

### `zigbee2mqtt`

Dedicated integration for the [zigbee2mqtt MCP server](https://github.com/akentner/mcp2zigbee2mqtt). When enabled, the
MCP server is automatically registered in Claude Code and Codex — no manual `mcp_servers` entry required. MQTT
connection variables (`MQTT_BROKER_URL`, `MQTT_USERNAME`, `MQTT_PASSWORD`, `MQTT_BASE_TOPIC`) are also injected into
every session. The Claude Code and Codex entries carry these values in their own `env` object, so they do not depend on
the shell environment.

```yaml
zigbee2mqtt:
  enabled: true
  mqtt_broker_url: "mqtt://homeassistant:1883"
  mqtt_username: ""
  mqtt_password: ""
  mqtt_base_topic: "zigbee2mqtt"
  db_path: "/data/zigbee2mqtt-mcp.db"
  log_level: "info"
```

| Option            | Type     | Default                     | Description                                       |
| ----------------- | -------- | --------------------------- | ------------------------------------------------- |
| `enabled`         | bool     | `false`                     | Enable zigbee2mqtt MCP auto-registration          |
| `mqtt_broker_url` | string   | `mqtt://homeassistant:1883` | MQTT broker URL                                   |
| `mqtt_username`   | string   | `""`                        | MQTT username (leave empty if not required)       |
| `mqtt_password`   | password | `""`                        | MQTT password (masked in UI)                      |
| `mqtt_base_topic` | string   | `zigbee2mqtt`               | MQTT base topic used by your zigbee2mqtt instance |
| `db_path`         | string   | `/data/zigbee2mqtt-mcp.db`  | Path for the MCP server's SQLite database         |
| `log_level`       | string   | `info`                      | Log level: `debug`, `info`, `warning`, `error`    |

### `mycli`

Configures one or more MariaDB/MySQL connections for the bundled `mycli` client and `mcp-server-mysql` MCP server. When
enabled, each connection becomes a DSN alias in `/data/.myclirc` (chmod 600) and an auto-registered MCP server
(`mariadb-<name>`) for Claude Code and Codex. The active default connection is exposed as `MYCLI_HOST` / `MYCLI_PORT` /
`MYCLI_USER` / `MYCLI_PASSWORD` / `MYCLI_DATABASE` env vars in every shell.

Connection names must match `[a-zA-Z0-9_-]+` and must be unique. Names are case-insensitive DSN aliases — pass them to
mycli via `mycli -D <name>`. Without an explicit `default`, the first entry is used.

```yaml
mycli:
  enabled: true
  default: homeassistant # optional; defaults to the first entry
  connections:
    - name: homeassistant
      host: core-mariadb
      port: 3306
      username: hass
      password: !secret mariadb_pw
      database: homeassistant
    - name: analytics
      host: 10.0.1.50
      port: 3306
      username: readonly
      password: !secret analytics_pw
      database: metrics
```

| Option        | Type     | Default     | Description                                                |
| ------------- | -------- | ----------- | ---------------------------------------------------------- |
| `enabled`     | bool     | `false`     | Enable the mycli / MariaDB-MCP integration                 |
| `default`     | string   | first entry | DSN alias used by bare `mycli` and by exported env vars    |
| `connections` | list     | `[]`        | Connection profiles                                        |
| `name`        | string   | —           | Connection name (DSN alias + MCP suffix), `[a-zA-Z0-9_-]+` |
| `host`        | string   | —           | MariaDB/MySQL hostname or IP                               |
| `port`        | int      | `3306`      | TCP port                                                   |
| `username`    | string   | —           | Database user                                              |
| `password`    | password | `""`        | Database password (masked in UI)                           |
| `database`    | string   | `""`        | Default database/schema                                    |

### `mcp_servers`

Manual MCP server registrations. Each entry is merged on startup into the configuration of both assistants: Claude Code
(user scope, `.mcpServers` in `/data/.claude.json`) and Codex (`/data/.codex/config.toml`). Use this for MCP servers
that do not have a dedicated config block above.

For Claude Code an `http` entry becomes `{type, url}`, any other entry a `stdio` server with `command`. Codex receives
an `http` entry as `url`, any other entry as `command`.

**Existing entries win.** The add-on only adds missing servers; an entry that already exists in `/data/.claude.json`
(from an earlier start or edited by you) is never overwritten. Your edits therefore survive restarts, but a changed
add-on option (for example a rotated token in an `http` URL) does not reach an existing Claude Code entry. To refresh an
entry, remove it and restart the add-on:

```bash
claude mcp remove <name> --scope user
```

(or delete the key from `.mcpServers` in `/data/.claude.json`). The add-on re-creates it from the current options on the
next start. Codex entries are merged the same way (your own entries in `config.toml` win).

```yaml
mcp_servers:
  - name: my-server
    type: stdio
    command: /usr/local/bin/my-mcp-server
  - name: remote-server
    type: http
    url: http://192.168.1.10:9000/token
```

| Field     | Required   | Description                                            |
| --------- | ---------- | ------------------------------------------------------ |
| `name`    | yes        | Unique server name (used as key in config files)       |
| `type`    | yes        | `stdio` for local process, `http` for remote endpoint  |
| `command` | stdio only | Executable to run                                      |
| `url`     | http only  | Full URL including auth token (password field, masked) |

## SSH Access

Connect on the port mapped in the add-on's network settings (default: 2222):

```bash
ssh root@<ha-host> -p 2222
```

SSH host keys are generated on first start and stored in `/data/ssh` — they persist across restarts.

An interactive SSH login **automatically attaches to the shared hc session** (shown by hc-tui) — no manual attach
needed. The web terminal and every SSH login attach to the same session, so you see the same spaces, tabs and panes in
all of them, see [herdr-core and hc-tui](#herdr-core-and-hc-tui).

If you detached (`prefix+q`, default prefix `ctrl+b`) and want to attach again without reconnecting:

```bash
coding-assistants-attach
```

### Plain shell instead of hc-tui

The auto-attach only applies to interactive logins. `ssh root@<ha-host> -p 2222 <command>`, `scp` and `sftp` are not
affected. To get a plain shell for an interactive login (for example when hc itself is broken), use one of:

```bash
ssh -t root@<ha-host> -p 2222 'CODING_ASSISTANTS_NO_ATTACH=1 bash -l'
ssh -t root@<ha-host> -p 2222 bash --noprofile
```

`CODING_ASSISTANTS_NO_ATTACH` is also set by the wrapper itself when it falls back to a plain `fish` shell because no hc
core answers (the add-on log then explains why). Inside an hc terminal the variable `HC_TERMINAL_ID` is set, which keeps
nested shells from attaching again.

## Installed Tools

| Tool           | Purpose                |
| -------------- | ---------------------- |
| `claude`       | Claude Code            |
| `codex`        | OpenAI Codex CLI       |
| `git`, `gh`    | Git + GitHub CLI       |
| `jq`, `yq`     | JSON / YAML query      |
| `rg`           | ripgrep — fast search  |
| `fd`           | fast file finder       |
| `fzf`          | fuzzy finder           |
| `bat`          | syntax-highlighted cat |
| `lazygit`      | TUI git client         |
| `bun`          | JavaScript runtime     |
| `uv`, `uvx`    | Python package manager |
| `task`         | Taskfile runner        |
| `httpie`       | HTTP client            |
| `shellcheck`   | Shell script linter    |
| `make`         | Build tool             |
| `hc`, `hc-tui` | Terminal sessions      |
| `tool-update`  | Runtime tool updates   |
| `curl`, `wget` | HTTP utilities         |
| `mycli`        | MariaDB/MySQL client   |
| `sqlite3`      | SQLite CLI for HA      |

## Claude Code

Claude Code (`claude`) is installed with Anthropic's native installer. The add-on sets no Claude settings and no
permission, model or hook defaults: Claude Code runs with its own defaults, and everything you configure in
`~/.claude/settings.json` is yours.

### Login

Either set `claude_code_oauth_token` / `anthropic_api_key` (see [Options](#options)) or log in interactively:

```bash
claude login
```

The credentials of an interactive login are stored in `/data/.claude/.credentials.json` and survive restarts.

### Updates

Claude Code updates itself (background updates and `claude update`). New versions are written to
`/data/.local/share/claude/versions`, and the launcher `~/.local/bin/claude` is re-created on every start so that it
points into that directory. The image only carries a seed of the version that was current at build time
(`/opt/claude-initial`):

- At every start the newest of "seed" and "persisted" wins. A persisted update is therefore kept across add-on updates
  and rebuilds; the seed is only copied in when it is strictly newer than everything persisted.
- The directory `.local/share/claude` is excluded from backups. After a restore the seed of the installed image is used
  until Claude updates itself again.

### Persisted state

| Path                        | Purpose                                                              |
| --------------------------- | -------------------------------------------------------------------- |
| `/data/.claude`             | `~/.claude` (mode 700): credentials, settings, projects, `CLAUDE.md` |
| `/data/.claude.json`        | `~/.claude.json` (mode 600): account state and MCP servers           |
| `/data/.local/share/claude` | installed Claude Code versions                                       |

`~/.claude` and `~/.claude.json` are symlinks into `/data`. Contents of the former layout (`/data/claude/.claude` and
`/data/claude/.claude.json`) are copied once on the first start, when the new paths do not exist yet; the old files are
never deleted.

### Tool context in `CLAUDE.md`

The tool description of the add-on (the same text Codex receives in `/data/.codex/AGENTS.md`) is injected into
`/data/.claude/CLAUDE.md` between the markers `<!-- coding-assistants:begin -->` and `<!-- coding-assistants:end -->`.
The block is rewritten on every start; any text you write outside the markers is preserved.

### MCP servers

Claude Code and Codex receive the same MCP servers: the `mcp_servers` option, the `zigbee2mqtt` integration and the
`mariadb-<name>` servers of `mycli`. They are registered at user scope in `/data/.claude.json`. Existing entries are
never overwritten, which means your edits survive but old add-on values stay frozen; how to refresh an entry is
described under [`mcp_servers`](#mcp_servers). A `/data/.claude.json` that cannot be parsed is left untouched and the
add-on log shows a warning.

## herdr-core and hc-tui

[herdr-core](https://github.com/herdrdev/herdr-core) (`hc`) keeps programs and coding agents in terminals that stay
alive after you leave; [hc-tui](https://github.com/followcat/hc-tui) is the terminal UI on top of it (spaces, tabs,
split panes, mouse support). The web terminal and every interactive SSH login attach to **one shared session** through
`coding-assistants-attach`, so what you start in one client is visible in all others and keeps running after you
disconnect. Both tools replace the earlier herdr; they are unofficial and early (hc-tui 0.1.x), see their READMEs.

- The add-on starts the hc core itself (`hc server start`). The core and therefore every terminal inherits the add-on
  environment: `PATH` (including `~/.local/bin`), `HA_URL`, `HA_TOKEN`, `SUPERVISOR_TOKEN` and the Claude variables from
  the options above. Terminals run `fish`.
- The core listens on `/run/hc/core.sock` (directory mode 700, `HC_SOCKET` is set in every shell). hc has **no
  password**: everybody who reaches the socket can run commands as root. Because `HC_SOCKET` is set, hc-tui never starts
  a core of its own, which keeps the environment of the terminals under the add-on's control.
- Terminal `main` (working directory `/homeassistant`) exists before the first client attaches and is re-created when
  the session was emptied.
- The add-on ships **no hc and no hc-tui configuration**: both run with their defaults. hc-tui reads the Herdr
  configuration for key bindings and theme; if you want to change something, create `/data/.config/herdr/config.toml`
  yourself (it persists, see the [hc-tui docs](https://github.com/followcat/hc-tui/blob/main/docs/keys.md)). hc's own
  settings go into `/data/.config/herdr-core/config.toml`.
- The hc state (kept terminals, logs) lives in `/data/.local/state/herdr-core/`. Terminals started by the add-on use
  `--keep`: when the add-on restarts, they come back as fresh shells in their directories. Running processes and agent
  conversations are not carried over.
- hc-tui's daily release check is switched off (`HC_TUI_NO_UPDATE_CHECK=1`); the versions are pinned in the image.

For agents: `hc --skill` prints the skill file with everything an agent needs to start other agents in terminals
(`hc run --bg`), read them (`hc read`), send them work (`hc send`) and wait (`hc wait`).

### Default keys

The prefix is `ctrl+b`.

| Keys             | Action                                           |
| ---------------- | ------------------------------------------------ |
| `prefix+q`       | Detach (the session and all agents keep running) |
| `prefix+?`       | Search the key bindings                          |
| `prefix+c`       | New tab                                          |
| `prefix+v`       | Split the pane to the right                      |
| `prefix+minus`   | Split the pane downwards                         |
| `prefix+h/j/k/l` | Move between panes                               |
| `prefix+w`       | Navigate workspaces                              |
| `prefix+z`       | Zoom the pane                                    |
| `prefix+[`       | Copy mode                                        |

`ctrl+g` locks the keyboard, so every key goes to the program in the pane.

### Copying text in the browser

Select text inside a pane **without Shift**. hc-tui copies the selection through OSC 52 when you release the mouse; the
browser receives the selected pane text and tries to copy it automatically, without sidebar or pane borders. If the
browser blocks clipboard writes inside ingress, nothing is copied; use copy mode below.

If the program inside the pane handles the mouse itself, use **Ctrl+B, then [** for hc-tui's copy mode: move with
**h/j/k/l**, start a selection with **v** and copy with **y** or Enter. **Shift+drag** deliberately keeps ttyd's
whole-screen selection, which can include hc-tui UI elements.

Clipboard reads are not supported. Received selections stay in browser memory and are cleared when the terminal iframe
reloads. No extra backend endpoint is required.

### Browser shell and shared Admin UI

The outer browser shell uses this repository's shared Admin UI library: a Home Assistant-style topbar with compact
navigation (with icons), a link to the add-on info page and optional HA theme/layout synchronization. The header follows
HA's header height (56 CSS px fallback, including its border); safe-area padding stays outside that height.

The terminal is a separate embedded application: switching views does not recreate its iframe or restart sessions. The
terminal keeps the font and theme from the add-on options; changing the outer HA theme does not change the terminal
palette. The Services tab shows the [Ovis web UI](#web-ui) in a second iframe, opened on first use. The Info view shows
versions, services, documentation and terminal shortcuts; `info.html` still opens that view.

**Old UI still visible after an update:** the HA ingress frame can hold a cached copy of the previous page (releases
before 1.3.2-1 sent no cache headers). A hard reload of the HA tab does not always reach the frame. Open the add-on URL
directly (`<HA URL>/api/hassio_ingress/<token>/`, copy it from the frame's context menu "Open frame in new tab"), hard
reload there (Ctrl+Shift+R), or clear the site data of the HA origin once in the browser. Later updates revalidate
automatically.

Developer notes: `make sync-admin-ui ADDON=coding-assistants` creates the library and skeleton copies. Never edit
`app/web/static/vendor/admin-ui/` or `app/web/admin_ui/` manually. The browser library runs with the existing nginx/ttyd
backend; the synchronized Python skeleton is not used or packaged. nginx serves the relative `api/versions` endpoint and
JavaScript modules with the required MIME type, and keeps library stamps/version metadata private.

Checks: `node --test coding-assistants/tests/*.test.mjs`,
`python3 -m unittest discover -s coding-assistants/tests -p 'test_*.py'`, `make check-admin-ui-sync STRICT=yes` and
`make check-admin-ui-rules`.

### Core watchdog

If the hc core stops or crashes, `run.sh` notices within about 13 seconds and starts it again (the add-on log shows a
warning). `hc server stop` therefore acts as a restart of the core. While no core answers, clients fall back to a plain
`fish` shell instead of a dead connection.

When only the core process dies, hc respawns it on its own within seconds, but with a different environment (no tokens).
The watchdog recognizes such a core and replaces it, together with hc's holder process, by one that has the add-on
environment. In both cases kept terminals come back as fresh shells; running programs are not carried over.

A restart that carries the add-on environment is not touched: `tool-update hc` (and `hc update` or `hc server restart`
run inside an hc terminal) starts the new core with the environment of its caller, which is the core's own. Terminals
and their programs survive it.

## OpenAI Codex

In the browser terminal, **Shift+Enter** sends **Ctrl+J** to insert a newline in Codex. Plain Enter still submits.
Ctrl+J also works directly. Other Enter modifier combinations are passed through to the terminal.

Codex (`codex`) uses the complete musl release package of [openai/codex](https://github.com/openai/codex), without Node.
The package of the image lives in `/opt/codex`, including the code-mode host, exec server and bundled sandbox resources.
The three executables in `/usr/local/bin` are launchers that resolve through
`/data/.local/share/coding-assistants-tools/codex/active` to `/opt/codex` or, after a runtime update, to the newer
package under `/data` (see [Runtime updates](#runtime-updates)). `codex update` does not work for this layout ("could
not detect the installation method"); use `tool-update codex`. State lives in `CODEX_HOME=/data/.codex` (mode 700,
exported for web terminal, SSH and fish): `auth.json`, `config.toml`, `AGENTS.md` and the sessions. `sessions/` and
`log/` are excluded from backups. `/root/.codex` is a symlink to `/data/.codex`. Codex processes started without
`CODEX_HOME` (for example a non-interactive SSH command such as a remote app-server: root's login shell is bash, which
does not read `/etc/profile.d` there) would otherwise write to `/root/.codex`, which is lost on every restart together
with the login and the sessions. A leftover real `/root/.codex` is merged into `/data/.codex` on start without
overwriting files.

- **Login:** `codex login --device-auth` (works without a browser in the container), or set the `openai_api_key` option.
- **Tool context:** TOOLS.md is injected into `/data/.codex/AGENTS.md` as a marked block on every start; text outside
  the markers is preserved.
- **MCP:** the `mcp_servers` option, the Zigbee2MQTT server and the `mariadb-<name>` servers of `mycli` are merged into
  `/data/.codex/config.toml` on every start as `[mcp_servers.NAME]` tables (`http` entries as `url`, others as
  `command`/`args`/`env`). Only tables that do not exist yet are appended: your own entries and settings win and the
  rest of the file stays untouched. If the file cannot be parsed, it is left as is and a warning is logged.
- **Sandbox:** the image ships the system package `bubblewrap` (`/usr/bin/bwrap`). Codex prefers a `bwrap` found in
  `PATH` and falls back to its bundled copy (`/opt/codex/codex-resources/bwrap`). Container restrictions can still
  prevent the namespace and mount operations of either one. If the sandbox fails, run
  `codex --sandbox danger-full-access` or set `sandbox_mode = "danger-full-access"` in `~/.codex/config.toml`. The
  add-on writes no Codex sandbox or approval defaults.

### Updating Codex

`tool-update codex` installs the latest release at runtime, see [Runtime updates](#runtime-updates). The version in the
image is only the seed: `CODEX_VERSION` and the two package SHA256 digests (`CODEX_SHA256_X86_64`,
`CODEX_SHA256_AARCH64`) are `ARG` defaults in the `Dockerfile`, mirrored 1:1 in `build.yaml` (checked by
`internal/verify-coding-assistants.sh drift`). Renovate opens a PR that bumps `CODEX_VERSION` in both files, but it
cannot update the digests; see [Renovate PRs and pins](#renovate-prs-and-pins).

### Renovate PRs and pins

Renovate (GitHub App, no `postUpgradeTasks`) only bumps the `*_VERSION` values in `build.yaml`. On every PR from a
`renovate/*` branch of this repository that touches `coding-assistants/`, the workflow
`.github/workflows/refresh-pins.yml` runs `internal/refresh-pins-ci.sh`:

- `internal/update-tool-pins.sh`, `update-codex-pins.sh` and `update-hc-pins.sh` (Dockerfile ARGs and SHA256 pins),
- scenario `drift` of `internal/verify-coding-assistants.sh`,
- add-on subpatch bump (`make update-version --no-tag` equivalent) plus a CHANGELOG entry, only when the PR has no
  version bump yet,
- one commit as `github-actions[bot]` pushed to the Renovate branch.

Pushes with `GITHUB_TOKEN` start no workflows, so the last step dispatches `lint.yml` on the branch (`workflow_dispatch`
is exempt); the run is attached to the new head commit. `gitIgnoredAuthors` in `.github/renovate.json` keeps Renovate
rebasing the branch despite the bot commit (the workflow then runs again). For a bump outside Renovate run
`BASE_REF=origin/main internal/refresh-pins-ci.sh` (needs `gh` auth) or the single scripts by hand.

### Updating hc and hc-tui

`tool-update hc-tui` and `tool-update hc` update them at runtime, see [Runtime updates](#runtime-updates). The versions
in the image are the seeds (`HC_VERSION`, `HC_TUI_VERSION` and the checksums in the `Dockerfile`, mirrored in
`build.yaml`; the build verifies the SHA256 of both). hc is downloaded from `releases.herdr.dev` (it has no GitHub
releases), hc-tui from its GitHub release.

## Runtime updates

Codex, hc-tui and hc can be updated without an add-on update and without a rebuild. The versions in the image are
**seeds**; a version installed at runtime lives in `/data/.local/share/coding-assistants-tools` and is used at every
start while it is strictly newer than the seed. An add-on update therefore never downgrades it and never loses it. If
the image's version is newer (for example after a Renovate bump), the image wins and the older persisted version is kept
only as the rollback target. Claude Code updates itself as before (see [Claude Code](#updates)).

```bash
tool-update --check              # installed, image and latest version of all three; changes nothing
tool-update                      # update all three (or: tool-update codex | hc-tui | hc)
tool-update --rollback codex     # back to the previous version; a second call goes forward again (also hc-tui)
```

| Tool     | Latest version from                                            | Checksum                                                                |
| -------- | -------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `codex`  | redirect of `github.com/openai/codex/releases/latest` (no API) | digest GitHub lists for the asset on the release page; none: no install |
| `hc-tui` | redirect of `github.com/followcat/hc-tui/releases/latest`      | `sha256sums.txt` of the release                                         |
| `hc`     | `releases.herdr.dev/core/latest.json`                          | checked by `hc update` itself                                           |

- **Safe:** a download, checksum or layout error (Codex and hc-tui are unpacked to a staging directory and must report
  the release's version) leaves the running install untouched. The switch is one rename. Running processes keep their
  old binary; a running hc-tui client keeps the old version until it is restarted.
- **Codex:** the launchers in `/usr/local/bin` point to `.../codex/active/bin/…`, and `active` is one symlink (to the
  seed `/opt/codex` or a version directory), so all three executables switch together. At most two versions are kept
  (current and previous); one Codex package is about 465 MB.
- **hc:** `tool-update hc` runs `hc update`. The core restarts, **terminals and their programs keep running**. hc starts
  the restarted core with the environment of whoever called `hc update`, not with the old core's, so `tool-update`
  passes the running core's own environment (marker, tokens, `PATH`, `HC_SOCKET`) to it; the [watchdog](#core-watchdog)
  then accepts the new core. A release with another protocol generation is not installed. A bare `hc update` inside an
  hc terminal is safe as well (terminals inherit the core's environment). Run from outside a terminal (for example
  `ssh host hc update`) it starts a core without the add-on environment, which the watchdog replaces — kept terminals
  come back as fresh shells; use `tool-update hc` there. hc has no rollback here (`hc update --from <file> --force`
  installs a build).
- **hc-tui and hc:** hc-tui reads the capabilities of the core it talks to; it supports official hc from 0.1.18 on
  (protocol generation 1). `tool-update hc-tui` refuses when the running hc is older.
- **Bare updates:** `hc update` and `hc-tui --upgrade` also work inside the container (root, `/usr/local/bin`) and are
  persisted within seconds by the watchdog, but without a staged check or rollback; prefer `tool-update`.
- **Backups:** `.local/share/coding-assistants-tools` is excluded from backups (size). After a restore the seeds of the
  installed image are used until the next `tool-update`.
- There is no background auto-update. `tool-update --check` is the only thing that contacts the release hosts besides an
  update, and it only runs when you call it. hc-tui's own daily update check stays off (`HC_TUI_NO_UPDATE_CHECK=1`).

Renovate keeps the `hc` pin current: hc has no GitHub releases, so it reads the newest version from
<https://releases.herdr.dev/core/latest.json> (custom datasource `herdr-core` in `.github/renovate.json`) and bumps
`HC_VERSION` in `build.yaml`. On that PR `internal/update-hc-pins.sh` copies the version into the `Dockerfile` and takes
both digests from the manifest of exactly that version (`https://releases.herdr.dev/core/<version>/manifest.json`); it
aborts without writing when no manifest of that version exists. For a bump outside Renovate run
`internal/update-hc-pins.sh [VERSION]` by hand.

## Web UI

The **Services** tab shows [Ovis](https://github.com/devswha/ovis), a browser client for hc: the terminals and agents of
the shared hc core with a chat-style view, in addition to the web terminal (`/terminal/`, hc-tui) and SSH. It replaces
the herdr web service of earlier versions (`herdr_web_password` is gone, see [`ovis_token`](#ovis_token)).

- **Sign in** with the token from [`ovis_token`](#ovis_token) (or `/data/.ovis-token`). The login asks for it once per
  browser; it is kept in a session cookie scoped to the ingress path. Enter it under **Have an access token instead?**;
  the **Pairing code** field shown first is not the token and is not needed. The add-on log repeats this hint.
- **How it runs:** Ovis listens on `127.0.0.1:7317` only; nginx serves it at `<ingress>/services/` and strips that
  prefix. It runs with `OVIS_RUNTIME=herdr-core`, `OVIS_HC_BIN=/usr/local/bin/hc`, state in `/data/.ovis` (persistent,
  included in backups) and `OVIS_TELEMETRY=0`. It starts after the hc core and is restarted by `run.sh` if it exits.
- **The hc core stays the add-on's.** Ovis talks to the core through `hc connect`, and hc would start a missing core
  with the _caller's_ environment. `HC_SOCKET` pins the add-on's socket, Ovis does not pass its own `OVIS_*` settings
  (the token) on to hc, and a core Ovis would start has no add-on marker, so the [watchdog](#core-watchdog) replaces it.
- **Ovis is not upstream's release.** Upstream Ovis cannot run below a path prefix yet (issue devswha/ovis#5316). The
  image therefore builds a fork, `akentner/ovis` branch `feat/base-path` (rebased onto upstream `main`, a few commits on
  top), pinned by the full commit in `OVIS_REF` (`Dockerfile`, mirrored in `build.yaml`; no release tag exists). The
  client is built relative (`base: "./"`), the server sets `<base href>` and its cookie paths from the `X-Ingress-Path`
  header that nginx builds from HA's ingress path. The add-on returns to an upstream release once the base path lands
  there; `OVIS_REF` is not bumped by Renovate. Ovis is built with Bun during the image build (production dependencies
  only, no build cache or `.git` left in the image).
- **The proxy contract:** nginx must strip the prefix (`proxy_pass http://127.0.0.1:7317/;`), pass the browser's host
  and protocol (`X-Forwarded-Host`, `X-Forwarded-Proto`, which Ovis' same-origin check needs) and replace Ovis'
  `frame-ancestors 'none'` with `'self'`, otherwise the add-on page could not frame it. The policy in `nginx.conf` is a
  copy of Ovis' own directives; the verify scenario `ovis` compares it with the pinned checkout, so re-run it when
  `OVIS_REF` changes.
- **Updates and outbound traffic:** Ovis runs without its supervisor, so it does not update itself. Telemetry is off.
  Ovis' optional account and relay features (pairing a phone through `app.ovis.sh`) are not configured by the add-on.

### Known gaps

Verified with the verify scenario `ovis` (Ovis behind the add-on's nginx under an ingress-like prefix: UI shell, asset,
API, cookies, WebSocket, same-origin check, hc core environment) and, by the fork's author, in a browser behind a plain
nginx. **Not verified:**

- **Real Home Assistant ingress.** The Supervisor's header and prefix handling was reproduced (`X-Ingress-Path`,
  `X-Forwarded-Host`), not run against a real Supervisor. If the Services tab stays empty or asks for the token on every
  request, check `X-Ingress-Path` first.
- **HTTPS and `Secure` cookies.** When HA is opened over HTTPS, Ovis should mark its cookies `Secure` from
  `X-Forwarded-Proto`; this was not tried.
- **File viewer and media** (images, video, PDFs inside Ovis): one URL helper was fixed in the fork, but not exercised
  in a browser.
- **PWA install and push notifications** (service worker scope below the ingress path).
- Desktop and phone apps and the relay shell are outside this add-on.

The add-on's nginx listens on port 8099, which is not published on the host. Other containers on the Home Assistant
(`hassio`) network can reach that port directly, **bypassing HA authentication**: `/terminal/` is open to them without a
login. `/services/` (Ovis) still asks for its token there.

## mycli

When at least one connection is configured in the `mycli:` option, the bundled `mycli` client connects on first run. The
default connection is set via `mycli.default` (or the first entry) and is also exposed in the shell as `MYCLI_HOST` /
`MYCLI_PORT` / `MYCLI_USER` / `MYCLI_PASSWORD` / `MYCLI_DATABASE`.

```bash
mycli                       # connect to the default connection
mycli -D analytics          # switch to the 'analytics' alias from /data/.myclirc
mycli schema                # show the schema of the default database
mycli -h db.example.com     # ad-hoc override (any standard mysql CLI flag works)
```

All connections are auto-registered as a `mariadb-<name>` MCP server, so Claude Code and Codex can run SQL against them
without leaving the assistant:

> "Use the `mariadb-homeassistant` MCP tools to list the last 24 hours of `sensor.*` state changes."

The connection credentials live in `/data/.myclirc` (chmod 600) and the per-connection wrapper scripts at
`/usr/local/bin/mariadb-<name>` (chmod 700). Both are recreated on every container start from the current add-on
configuration, so editing `mycli:` in the add-on options and restarting is enough to roll or rotate credentials.

## Migrating from tmux

Earlier versions of this add-on used tmux for the persistent session, later herdr. Both were removed and replaced by
[herdr-core and hc-tui](#herdr-core-and-hc-tui): tmux is no longer installed, no tmux configuration is shipped and there
is no switch to go back. Neither the tmux prefix `Ctrl-a` nor its bindings were ported; hc-tui runs with its own
defaults (prefix `ctrl+b`).

| Before (tmux)                    | Now (hc-tui)                                                               |
| -------------------------------- | -------------------------------------------------------------------------- |
| session `main`                   | the shared hc session, terminal `main`                                     |
| `tmux attach -t main`            | log in via SSH or open the web terminal, or run `coding-assistants-attach` |
| window                           | tab                                                                        |
| `Ctrl-a c` (new window)          | `prefix+c` (new tab)                                                       |
| `Ctrl-a \|` (split side by side) | `prefix+v` (split right)                                                   |
| `Ctrl-a -` (split above/below)   | `prefix+minus` (split down)                                                |
| `Ctrl-a [` (scroll / copy mode)  | `prefix+[` (copy mode)                                                     |
| `Ctrl-a d` (detach)              | `prefix+q`                                                                 |

- A tmux or herdr session that was running during the update ends with the add-on restart; nothing is carried over.
- An own `~/.tmux.conf` is ignored. Custom hc-tui settings go into `/data/.config/herdr/config.toml`, see
  [herdr-core and hc-tui](#herdr-core-and-hc-tui).

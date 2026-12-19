# Changelog

All notable changes to the **Coding Assistants** add-on are documented in this file. The format loosely follows
[Keep a Changelog](https://keepachangelog.com/), and this add-on uses SemVer with add-on subpatch versions (`X.Y.Z.N`).

This add-on has no upstream — every entry below is hand-written by the maintainers.

## [Unreleased]

## [1.3.3.23] - 2026-12-19

### Changed

- yq 4.54.3 → 4.55.1 (SHA256 pin refreshed).
- ha cli 6.1.1 → 6.2.0 (SHA256 pin refreshed).
- fff 0.11.0 → 0.12.1 (SHA256 pin refreshed).
- delta 0.23.0 → 0.25.0 (SHA256 pin refreshed).
- atuin 18.26.0 → 18.29.0 (SHA256 pin refreshed).
- lazygit 0.67.0 → 0.68.0 (SHA256 pin refreshed).

## [1.3.3.22] - 2026-12-08

### Added

- The system package `bubblewrap` (`bwrap`) is now part of the image. Codex prefers a `bwrap` in `PATH`, so it now uses
  this one and falls back to its bundled copy under `/opt/codex/codex-resources/bwrap`; the Codex install and its pins
  are unchanged.

## [1.3.3.21] - 2026-12-07

### Added

- The add-on log now says where the Ovis login token comes from (option `ovis_token` or `/data/.ovis-token`) and that it
  goes under "Have an access token instead?"; the "Pairing code" field is not needed. The token value is never logged.
  The same hint is in `DOCS.md`.

## [1.3.3.20] - 2026-12-06

### Changed

- The add-on version is now written `X.Y.Z.NN` instead of with a dash counter. This release continues the counter
  (`1.3.3-19` → `1.3.3.20`), so Home Assistant can order versions and its update entity switches on when an update is
  available. No functional change.

## [1.3.3-19] - 2026-12-05

### Changed

- ha CLI 6.0.0 → 6.1.1 and atuin 18.25.1 → 18.26.0 (SHA256 pins refreshed).

## [1.3.3-18] - 2026-12-05

### Changed

- codex 0.173.0 → 0.174.0 (SHA256 pin refreshed).

## [1.3.3-17] - 2026-12-05

### Security

- **Secret options are now `password` fields.** With the type `str`, the Supervisor API returned these values in plain
  text. Changed: `ha_token`, the `value` of every `env_vars` entry (API keys, passwords) and the `url` of every
  `mcp_servers` entry (private path tokens).

### Changed

- **Breaking:** the options UI masks `env_vars[].value` and `mcp_servers[].url`, including URLs that carry no secret.
  Stored values stay unchanged and `run.sh` reads them as before; check the values in YAML mode if the masked field is
  hard to verify. No migration needed.

## [1.3.3-16] - 2026-12-05

### Fixed

- **SSH sessions find the hc core socket.** `sshd_config` now sets `HC_SOCKET=/run/hc/core.sock` next to
  `XDG_STATE_HOME` in the same `SetEnv` line. Before, a non-interactive `ssh … hc connect` (e.g. from herdr-app) looked
  for the socket under `/data/.local/state` and the machine showed up as unreachable.
- **No more `bashio::addon.version is deprecated` warning at start.** `run.sh` uses `bashio::app.version` and falls back
  to `bashio::addon.version`, then `unknown`.

## [1.3.3-15] - 2026-12-05

### Added

- **Runtime updates of Codex, hc-tui and hc** with the new command `tool-update` — no add-on update and no rebuild
  needed for a new release of these three (Claude Code already updated itself):
  - `tool-update [codex|hc-tui|hc|all] [--check]` and `tool-update --rollback codex|hc-tui`; see _Runtime updates_ in
    DOCS.md.
  - The versions in the image are seeds. A version installed at runtime lives in
    `/data/.local/share/coding-assistants-tools` and is used at every start while it is strictly newer than the seed; an
    add-on update never downgrades or loses it.
  - Codex and hc-tui: latest release from the GitHub `releases/latest` redirect (no API call), SHA256 check (Codex: the
    digest GitHub lists for the asset; hc-tui: `sha256sums.txt`), staging with a `--version` test, switch by one rename,
    previous version kept for the rollback (at most two versions). A failed download or checksum changes nothing.
  - hc: `tool-update hc` runs `hc update` (the core restarts, terminals and their programs keep running). `hc update`
    and `hc server restart` start the new core with the environment of their **caller**, so `tool-update` passes the
    running core's environment; the core watchdog therefore accepts the new core.
  - A bare `hc update` or `hc-tui --upgrade` is persisted by the watchdog within seconds. `codex update` cannot detect
    this installation layout and stays unusable.
  - hc-tui refuses to update when the running hc is older than 0.1.18; an hc release with another protocol generation is
    not installed.
  - `versions.json` and the MOTD follow the installed versions.
- `backup_exclude`: `.local/share/coding-assistants-tools/*` (one Codex package is about 465 MB).
- Verify scenarios `tools-boot` and `tools-update`.

### Changed

- `/usr/local/bin/codex`, `codex-code-mode-host` and `codex-exec-server` are launchers that resolve through
  `/data/.local/share/coding-assistants-tools/codex/active` (to `/opt/codex` unless a newer version is persisted).
  `hc`/`herdr-core` and `hc-tui` stay regular files at their image paths.

## [1.3.3-14] - 2026-12-05

### Removed (breaking)

The add-on keeps **Claude Code and OpenAI Codex** only. There is no backward compatibility: the options and names below
are gone. If Home Assistant refuses the saved options after the update, remove `opencode_password` from them.

- **GitHub Copilot CLI** (`copilot`, npm `@github/copilot`).
- **OpenCode** (`opencode`) and everything around it:
  - Option **`opencode_password`** and the server on **port `4096/tcp`** (published port and its description). The
    generated password file `/data/.opencode-password` is no longer used.
  - Image: the `opencode` binary (`/usr/local/bin/opencode`, `/root/.opencode/bin` → `/data/opencode/bin`,
    `/opt/opencode-initial`), the build args `OPENCODE_VERSION`, `OPENCODE_SHA256_X86_64` and `OPENCODE_SHA256_AARCH64`
    (`Dockerfile`, `build.yaml`), the `/root/.opencode/bin` entry in `PATH`, the environment variable
    `OPENCODE_PASSWORD` of the server process.
  - Configuration: `/data/.config/opencode/opencode.json` is no longer written or migrated (tool instructions, legacy
    `mcp` layout, MCP registration of `mcp_servers`, `zigbee2mqtt` and `mariadb-<name>`). MCP registration for Claude
    Code and Codex is unchanged. The `backup_exclude` entries `.config/opencode/cache/*` and
    `.local/share/opencode/cache/*`.
  - UI and docs: the OpenCode rows of the Info view, the `opencode` key of `versions.json` and the MOTD segment, the
    DOCS sections _OpenCode_, _Upgrading `opencode`_ and `opencode_password`, the OpenCode lines of `TOOLS.md`.
  - Tooling: `internal/update-opencode-pins.sh`, the OpenCode rules of `.github/renovate.json`, the verify scenario
    `opencode-state` and the OpenCode asserts of `mcp-servers` and `mcp-integrations`.
  - Files already on the `/data` volume (`/data/.config/opencode`, `/data/.local/share/opencode`, `/data/opencode`,
    `/data/.opencode-password`) are left alone; delete them by hand if you do not need them.

### Changed

- **Image is 2.3 GB smaller** (unpacked 6.41 GB → 4.10 GB, compressed `docker save | gzip` 1.76 GB → 1.01 GB):
  - the mcp2zigbee2mqtt layer no longer carries the npm cache, node-gyp's Node headers and better-sqlite3's vendored
    SQLite sources (210 MB → 43 MB; g++ itself was already purged),
  - the Ovis layer is trimmed by reachability (`coding-assistants/ovis-prune.py`: tests, fixtures, dev scripts, `src/`
    and `node_modules` that no entry point of the server reaches; 373 MB → 81 MB), scenario `ovis` stays green,
  - the npm layer holds only `fx` and `mcp-server-mysql` and no npm cache (673 MB → 161 MB),
  - OpenCode binary layer (514 MB) gone.
- `internal/refresh-pins-ci.sh` runs the remaining pin scripts only (tools, Codex, hc).
- The uv wheel cache (`/root/.cache/uv`, ~330 MB in two layers) is no longer written during the build: `uv pip install`
  and `uv tool install graphifyy` run with `UV_NO_CACHE=1` (set per `RUN`, not as `ENV`), so `uv` at runtime still
  caches normally (unpacked 4.10 GB → 3.67 GB, compressed 1.01 GB → 0.93 GB).

## [1.3.3-13] - 2026-12-05

### Added

- **Web UI back under Services: [Ovis](https://github.com/devswha/ovis)**, a browser client for the hc terminals and
  agents, served by nginx at `<ingress>/services/` (new **Services** tab). Ovis comes from the fork `akentner/ovis`
  (branch `feat/base-path`, pinned by the commit `OVIS_REF`) because upstream cannot run below the dynamic Home
  Assistant ingress path yet (issue devswha/ovis#5316); the add-on returns to an upstream release once the base path
  lands there. It is built with Bun during the image build, listens on `127.0.0.1:7317` only, keeps its state in
  `/data/.ovis` and has telemetry off.
- Option **`ovis_token`** (password, optional): the sign-in token for Ovis. When empty, a token is generated once into
  `/data/.ovis-token` (mode 600). Ovis is never open without a token; the value never reaches the log, the shells or the
  hc core.
- Verify scenario `ovis` (Ovis behind nginx under an ingress-like prefix: shell, asset, API, cookies, WebSocket,
  same-origin check, frame policy, hc core environment).
- The Ovis pin is the fork's branch rebased onto upstream Ovis `main` (`71d486632`, 5 fork commits on top; commit
  `b8548237`), no longer on top of the v0.5.15 release. The build steps are unchanged.

### Known gaps

- Not tested against a real Home Assistant ingress, over HTTPS (`Secure` cookies), for the file viewer and media, or for
  installing Ovis as a PWA. See the Web UI section in `DOCS.md`.

## [1.3.3-12] - 2026-12-05

### Changed

- herdr is replaced by [herdr-core](https://github.com/herdrdev/herdr-core) (`hc` 0.1.23) and
  [hc-tui](https://github.com/followcat/hc-tui) (0.1.27). The web terminal and SSH logins still attach to one shared
  session (now an hc terminal `main`), shown by hc-tui. Both binaries are pinned with SHA256 checksums (amd64 only).
- The hc core is started by the add-on (socket `/run/hc/core.sock`) and restarted by a watchdog if it stops. hc-tui
  never starts a core itself, so terminals always get the add-on environment. Without a running core, clients fall back
  to a plain `fish` shell. The nesting guard is now `HC_TERMINAL_ID` instead of `HERDR_ENV`.
- hc-tui uses its own defaults (prefix `ctrl+b`); the add-on no longer ships a herdr configuration. Backup excludes now
  cover `.local/state/herdr-core/`.

### Fixed

- `/data/.codex` (Codex login token) is private (mode 700) again after every start: the merge of a leftover
  `/root/.codex` copied that directory's mode 755 onto it, undoing the earlier `chmod`.

### Removed

- The herdr plugins `herdr-subagent-watch` and `herdr-claude-limits` (`/opt/herdr-plugins`).
- **The web UI for agents at `/services/` (herdr-web-service) and its Services tab, including the option
  `herdr_web_password` and the nginx `/services/` route** (superseded by Ovis in 1.3.3-13). The web terminal and SSH are
  unaffected. A leftover `herdr_web_password` in the add-on configuration is ignored by the Supervisor.
- Terminals of a herdr session running during the update end with the add-on restart.

## [1.3.3-11] - 2026-12-03

### Changed

- delta 0.22.0 → 0.23.0 (SHA256 pin refreshed).
- lazygit 0.66.3 → 0.67.0 (SHA256 pin refreshed).

## [1.3.3-10] - 2026-12-03

### Changed

- opencode 2.4.1 → 2.4.4 (SHA256 pin refreshed).

## [1.3.3-9] - 2026-12-03

### Changed

- codex 0.172.0 → 0.173.0 (SHA256 pin refreshed).

## [1.3.3-8] - 2026-12-02

### Changed

- hc 0.1.22 → 0.1.23 (SHA256 pin refreshed).

## [1.3.3-7] - 2026-11-28

### Changed

- The `map` entries now use the current Home Assistant app map types: `addons` → `local_apps` and `all_addon_configs` →
  `all_app_configs`, both read-write with explicit mount paths `/addons` and `/addon_configs` (unchanged for users). The
  add-on now declares `homeassistant: 2026.7.1` and requires Supervisor >= 2026.07.1.

### Added

- `hc` (herdr-core CLI 0.1.22) is installed in the image, pinned with SHA256 like `herdr` (`herdr-core` plus an `hc`
  symlink in `/usr/local/bin`).
- The `hc` configuration (`~/.config/herdr-core`: `config.toml` and `templates/`) is persisted under
  `/data/.config/herdr-core` (mode 700) and survives container restarts.

## [1.3.3-6] - 2026-11-26

### Changed

- opencode 2.3.2 → 2.4.1 (SHA256 pin refreshed).
- codex 0.171.0 → 0.172.0 (SHA256 pin refreshed).
- delta 0.21.2 → 0.22.0 (SHA256 pin refreshed).
- atuin 18.25.0 → 18.25.1 (SHA256 pin refreshed).

## [1.3.3-5] - 2026-11-22

### Fixed

- Codex login and sessions were lost on every restart when Codex ran without `CODEX_HOME` (for example started by a
  non-interactive SSH command): it then used `/root/.codex` in the ephemeral container layer. `/root/.codex` is now a
  symlink to `/data/.codex`; files left in a real `/root/.codex` are merged into `/data/.codex` without overwriting.

## [1.3.3-4] - 2026-11-22

### Fixed

- MCP servers from the `mcp_servers` option, the Zigbee2MQTT server and the `mariadb-<name>` servers of `mycli` are now
  also registered in Codex (`/data/.codex/config.toml`), not only in OpenCode and Claude Code. Existing entries and user
  settings are kept.

## [1.3.3-3] - 2026-11-20

### Changed

- atuin 18.24.8 → 18.25.0 (SHA256 pin refreshed).

## [1.3.3-2] - 2026-11-20

### Changed

- OpenCode 2.2.6 → 2.3.2 and Codex CLI 0.167.0 → 0.171.0 (SHA256 pins refreshed).

## [1.3.3-1] - 2026-11-19

### Fixed

- Image build no longer fails when the unauthenticated GitHub API rate-limits the CI runner (yq download exited with
  curl 22, so 1.3.3-0 was never published).

### Changed

- yq, ha CLI, ttyd, fff-mcp, eza, delta, difftastic, yazi, atuin, tealdeer and lazygit are pinned to a version with a
  SHA256 check instead of resolving "latest" through the GitHub API (`internal/update-tool-pins.sh` refreshes the pins).

## [1.3.3-0] - 2026-11-19

### Fixed

- Persist saved herdr machines and outbound SSH settings across add-on updates and restarts.

## [1.3.2-2] - 2026-11-18

### Changed

- Use admin-ui lib 0.10.0; no visible change

## [1.3.2-1] - 2026-11-17

### Changed

- Top bar: navigation icons, a link to the add-on info page in HA, and no language switch (the language follows the
  browser). The terminal sub-bar with the **Copy selection** button and the OpenCode link is gone; herdr selections
  still reach the browser clipboard automatically through OSC 52.

### Fixed

- The web UI is served with `Cache-Control: no-cache`, so browsers revalidate it after an update. Before, a browser
  could keep showing the previous UI inside the HA ingress frame. A browser that already holds the old page needs a
  one-time cleanup, see DOCS.md.

## [1.3.2-0] - 2026-11-17

### Fixed

- Browser clipboard receives herdr's pane selections through OSC 52, avoiding sidebar and borders in copied text. A Copy
  selection button and manual text dialog cover browsers that block automatic clipboard writes inside ingress.
- **Shift+Enter** in the browser terminal sends Ctrl+J, allowing newlines in Codex instead of submitting the prompt.
- Install the complete Codex release package, including `codex-code-mode-host`, `codex-exec-server` and bundled
  bubblewrap. Installing only the CLI binary prevented code-mode tool calls and left the Linux sandbox incomplete.

### Changed

- Update bundled herdr from 0.9.3 to 0.9.5 with refreshed SHA256 pins for both architectures. Includes keyboard/prefix
  handling fixes and improved Codex/Claude session detection; the add-on does not modify existing integration settings.
- The browser shell uses shared Admin UI 0.9.1: HA theme/header synchronization, compact navigation and German/English
  translations. Terminal and Services iframes survive view/language switches; terminal colours keep their own theme. The
  Info page uses shared components, and terminal controls remain accessible in a separate toolbar on small screens.
- **amd64 only:** the add-on is no longer built or published for aarch64 (not needed; the emulated aarch64 CI build took
  about 20 minutes). The Dockerfile and the aarch64 pins stay, so re-enabling is a one-line change in `build.yaml`
  (`build_from`) plus `aarch64` in the `arch:` list of `config.yaml`. Existing aarch64 images stay in the registry but
  receive no updates.
- **OpenCode 2** replaces OpenCode 1 as a pinned release binary (`OPENCODE_VERSION`, per-architecture SHA256 digests;
  the 1.x installer cannot install 2.x). A persisted OpenCode 1.x binary in `/data/opencode/bin` is replaced by the
  bundled one on the first start; a newer persisted version is kept. MCP servers are written to `mcp.servers` of
  `opencode.json`; entries of the OpenCode 1 layout are moved there once (`enabled` becomes `disabled`). Renovate bumps
  `OPENCODE_VERSION` (2.x releases); digests are refreshed with `internal/update-opencode-pins.sh`.
- **OpenCode server password:** OpenCode 2 always requires one (basic auth, user `opencode`; it used to be open). The
  new optional `opencode_password` option sets it; otherwise a password is generated once into
  `/data/.opencode-password`. The old `OPENCODE_SERVER_PASSWORD` is not used by OpenCode 2 — if you set it via
  `env_vars`, switch to the option. The image grows by roughly 130 MB (the OpenCode 2 binary is about 260 MB unpacked).

### Added

- **OpenAI Codex CLI** (`codex`) as a pinned complete musl release package (`CODEX_VERSION`, per-architecture SHA256
  digests). `CODEX_HOME=/data/.codex` persists login and config; the TOOLS.md context is injected into
  `/data/.codex/AGENTS.md` as a marked block; new optional `openai_api_key` option (exported as `OPENAI_API_KEY` only
  when set); sessions and logs are excluded from backups. Version shown in the greeting and web UI. Renovate bumps
  `CODEX_VERSION`; digests are refreshed with `internal/update-codex-pins.sh`. MCP sync and sandbox defaults for Codex
  are not part of this change.
- **MariaDB / MySQL client with autocompletion** via a new `mycli:` add-on option (one or more named connections,
  persisted to `/data/.myclirc`). The bundled `mycli` TUI client connects on first run, with per-connection DSN aliases
  (`mycli -D <name>`) and `MYCLI_HOST/PORT/USER/PASSWORD/DATABASE` env vars. Each connection also auto-registers a
  `mariadb-<name>` MCP server (`mcp-server-mysql`) so OpenCode can run SQL against the configured databases without
  leaving the assistant. The MCP server is wired through per-connection wrapper scripts at
  `/usr/local/bin/mariadb-<name>` (chmod 700) so the assistant only sees the connections you configured.
- **Claude Code** (`claude`) is bundled again, installed with the native installer. Updates (`claude update` and
  background updates) are persisted under `/data/.local/share/claude/versions` and the launcher points into that
  directory on every start; the image only carries a seed that is used when it is newer than the persisted version.
  `~/.claude` and `~/.claude.json` live in `/data/.claude` and `/data/.claude.json`. Legacy `/data/claude/.claude*`
  contents are copied there once when the new paths do not exist and are not deleted. The TOOLS.md context is injected
  into `/data/.claude/CLAUDE.md` as a marked block that is rewritten on every start (text outside the markers is
  preserved). The add-on sets no Claude settings or permission defaults.
- **Claude Code authentication options** `claude_code_oauth_token` and `anthropic_api_key` (optional passwords). They
  are exported as `CLAUDE_CODE_OAUTH_TOKEN` / `ANTHROPIC_API_KEY` into the process environment only, never written to a
  file or the log. With both set the API key wins; an `env_vars` entry of the same name overrides the option.
- **MCP registration for Claude Code**: the `mcp_servers` option, the `zigbee2mqtt` integration and the `mariadb-<name>`
  servers of `mycli` are now also registered in `/data/.claude.json` (user scope). Existing entries win, so edits
  survive but changed add-on values do not reach an existing entry; remove the entry
  (`claude mcp remove <name> --scope user`) and restart to refresh it.
- **herdr** 0.9.5 (checksum-pinned release binary) as the terminal workspace manager. The add-on starts the herdr server
  (restarted automatically if it stops) with the add-on environment; SSH and the web terminal attach to one shared
  session with workspace `main` at `/homeassistant`. No herdr configuration or key bindings are shipped.
- **herdr plugins** linked at every start from commit-pinned checkouts below `/opt/herdr-plugins/`: subagent-watch,
  claude-limits and web-service. They are not configured by the add-on; DOCS.md documents the opt-in steps.
- **Web UI at `/services/`** (new **Services** tab) through the existing ingress port, served by the herdr-web-service
  plugin with a client patched for the ingress sub-path. The login password is set by the new optional password option
  `herdr_web_password`; without it the login is refused.
- Escape hatch for SSH: `CODING_ASSISTANTS_NO_ATTACH=1` or `bash --noprofile` give a plain shell instead of herdr.

### Changed

- SSH logins and the web terminal attach to the shared **herdr** session instead of the previous terminal multiplexer
  session. The MOTD, the landing page and `versions.json` show the Claude Code and herdr versions.

### Removed

- **tmux** — the package, its system-wide configuration and the `Ctrl-a` key bindings are gone; nothing is ported and
  there is no fallback. See "Migrating from tmux" in DOCS.md.

## [1.0.0-alpha45] - 2026-08-21

### Added

- Initial public pre-alpha. Bundles Claude Code, OpenCode and the GitHub Copilot CLI into a single container exposed via
  SSH and the `ttyd` web terminal.

[Unreleased]: https://github.com/akentner/homeassistant-addons/compare/coding-assistants/v1.3.2-0...HEAD
[1.3.2-0]:
  https://github.com/akentner/homeassistant-addons/compare/coding-assistants/v1.0.0-alpha45...coding-assistants/v1.3.2-0
[1.0.0-alpha45]: https://github.com/akentner/homeassistant-addons/tree/coding-assistants/v1.0.0-alpha45

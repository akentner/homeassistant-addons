ARG BUILD_FROM=ghcr.io/home-assistant/amd64-base-debian:bookworm
FROM $BUILD_FROM

# System packages (Debian Bookworm) — nodejs is installed separately below
# to pin to Node 24.x via NodeSource (Bookworm's main repo only ships Node 18).
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash bubblewrap \
    openssh-server openssh-client \
    nginx \
    curl wget git jq make \
    ripgrep fd-find fzf bat shellcheck \
    python3 \
    gh \
    tig ncdu btop direnv sqlite3 zoxide unzip \
    fish mc \
    mosquitto-clients \
    ca-certificates \
    locales \
    && sed -i '/en_US.UTF-8/s/^# //' /etc/locale.gen \
    && locale-gen \
    && rm -rf /var/lib/apt/lists/*

# Node.js 24.x via NodeSource — gsd-core@1.12.0 requires Node >=24
# (Debian Bookworm's main repo only ships Node 18, and Debian does not backport newer Node).
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends gnupg \
    && curl -fsSL https://deb.nodesource.com/setup_24.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && rm -rf /var/lib/apt/lists/* \
    && node --version \
    && npm --version

# Pinned release tools (yq, ha CLI, ttyd, herdr-core, hc-tui, fff-mcp, eza, delta, difftastic, yazi, atuin, tealdeer,
# lazygit).
# No GitHub API call at build time: the unauthenticated API is rate limited on shared CI runners and returned an empty
# tag (curl exit 22). Every tool is an ARG version plus the SHA256 of its x86_64 asset (the add-on builds for amd64
# only); the ARG defaults are mirrored 1:1 in build.yaml (verify scenario `drift`). Renovate bumps the *_VERSION values;
# on Renovate PRs the workflow refresh-pins.yml refreshes the digests (internal/refresh-pins-ci.sh, which runs
# internal/update-*-pins.sh) and pushes to the branch; run that script by hand only for non-Renovate bumps. A digest
# mismatch fails the build. Codex, hc-tui and hc are SEEDS: `tool-update` installs newer releases at runtime under /data,
# which win at every start while they are newer than the version pinned here (see tool-update and DOCS.md).

# yq — not in Debian repos, install from GitHub
ARG YQ_VERSION=4.54.3
ARG YQ_SHA256_X86_64=129534601871538efe0ba4c5e62a34fb1d5f469bcb975c4fddeb467d82974973
RUN curl -fsSL "https://github.com/mikefarah/yq/releases/download/v${YQ_VERSION}/yq_linux_amd64" -o /usr/local/bin/yq \
    && echo "${YQ_SHA256_X86_64}  /usr/local/bin/yq" | sha256sum -c - \
    && chmod +x /usr/local/bin/yq \
    && [ "$(yq --version | grep -oE '[0-9]+[.][0-9]+[.][0-9]+' | head -n 1)" = "${YQ_VERSION}" ]

# uv — Python package manager (used for all Python package installs)
RUN curl -LsSf https://astral.sh/uv/install.sh | sh \
    && ln -sf /root/.local/bin/uv /usr/local/bin/uv \
    && ln -sf /root/.local/bin/uvx /usr/local/bin/uvx

# Python packages via uv. UV_NO_CACHE (this RUN only, not ENV) keeps the wheel cache (~300 MB) out of the layer.
RUN UV_NO_CACHE=1 uv pip install --system --break-system-packages \
    httpie websockets pyyaml python-dotenv paho-mqtt \
    mycli pymysql cryptography

# Debian installs fd as fdfind and bat as batcat — create standard aliases
RUN ln -sf /usr/bin/fdfind /usr/local/bin/fd \
    && ln -sf /usr/bin/batcat /usr/local/bin/bat

# Fisher plugin manager + tide prompt (installed to /root/.config/fish — persisted at runtime)
RUN fish -c "curl -sL https://raw.githubusercontent.com/jorgebucaran/fisher/main/functions/fisher.fish | source \
    && fisher install jorgebucaran/fisher \
    && fisher install IlanCosman/tide@v6"

# HA API tools
COPY ha-api ha-ws lovelace-sync ha-check-logs ha-check-repairs \
     generate-commit-prompt git-commit-with-ai git-submodule-changes codex-mcp-merge \
     /usr/local/bin/
RUN chmod +x \
    /usr/local/bin/ha-api \
    /usr/local/bin/ha-ws \
    /usr/local/bin/lovelace-sync \
    /usr/local/bin/ha-check-logs \
    /usr/local/bin/ha-check-repairs \
    /usr/local/bin/codex-mcp-merge \
    /usr/local/bin/generate-commit-prompt \
    /usr/local/bin/git-commit-with-ai \
    /usr/local/bin/git-submodule-changes

# Home Assistant CLI — uses $SUPERVISOR_TOKEN injected by HA supervisor
ARG HA_CLI_VERSION=6.1.1
ARG HA_CLI_SHA256_X86_64=15abe91b943025a0625e2d1cef3b38d04249e4d27dc00a315db3098c05f9533e
RUN curl -fsSL "https://github.com/home-assistant/cli/releases/download/${HA_CLI_VERSION}/ha_amd64" -o /usr/local/bin/ha \
    && echo "${HA_CLI_SHA256_X86_64}  /usr/local/bin/ha" | sha256sum -c - \
    && chmod +x /usr/local/bin/ha

# ttyd — static web terminal binary
ARG TTYD_VERSION=1.7.7
ARG TTYD_SHA256_X86_64=8a217c968aba172e0dbf3f34447218dc015bc4d5e59bf51db2f2cd12b7be4f55
RUN curl -fsSL "https://github.com/tsl0922/ttyd/releases/download/${TTYD_VERSION}/ttyd.x86_64" -o /usr/local/bin/ttyd \
    && echo "${TTYD_SHA256_X86_64}  /usr/local/bin/ttyd" | sha256sum -c - \
    && chmod +x /usr/local/bin/ttyd

# hc-tui — terminal UI for herdr-core (spaces, tabs, panes); the entry point of the web terminal and of SSH logins
# (via coding-assistants-attach). Static musl release binary, Apache-2.0. The digest is the GitHub release asset digest
# of tag v<version> (also listed in the release's sha256sums.txt).
ARG HC_TUI_VERSION=0.1.27
ARG HC_TUI_SHA256_X86_64=673a1fa453c5be593057db7edbdcded98f99a9ecbb2072b4e71bd1e4c16a90f9
RUN mkdir -p /tmp/hc-tui /usr/share/doc/hc-tui \
    && curl -fsSL \
        "https://github.com/followcat/hc-tui/releases/download/v${HC_TUI_VERSION}/hc-tui-${HC_TUI_VERSION}-x86_64-unknown-linux-musl.tar.gz" \
        -o /tmp/hc-tui/hc-tui.tar.gz \
    && echo "${HC_TUI_SHA256_X86_64}  /tmp/hc-tui/hc-tui.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/hc-tui/hc-tui.tar.gz -C /tmp/hc-tui \
    && install -m 0755 /tmp/hc-tui/hc-tui /usr/local/bin/hc-tui \
    && install -m 0644 /tmp/hc-tui/LICENSE /tmp/hc-tui/NOTICE /usr/share/doc/hc-tui/ \
    && rm -rf /tmp/hc-tui \
    && [ "$(hc-tui --version | grep -oE '[0-9]+[.][0-9]+[.][0-9]+' | head -n 1)" = "${HC_TUI_VERSION}" ]

# herdr-core (hc) — terminals for coding agents that outlive their viewers (static-pie release binary, no libc
# dependency; replaces herdr). Pinned, mirrored 1:1 in build.yaml (verify scenario `drift`). Not installed via the
# upstream curl|sh installer. `hc` is a symlink to `herdr-core`. Licence texts (Apache-2.0) are kept next to the binary.
# hc has no GitHub releases: Renovate reads the newest version from https://releases.herdr.dev/core/latest.json (custom
# datasource `herdr-core`) and bumps HC_VERSION in build.yaml; on the Renovate PR refresh-pins.yml runs
# internal/update-hc-pins.sh, which copies the version here and takes both digests from the version's manifest.json
# (url + sha256 per platform). For a bump outside Renovate run that script by hand.
ARG HC_VERSION=0.1.23
ARG HC_SHA256_X86_64=c2779a183d8dae5183e08a3492b7fcb24e95d5da26386428365a884a9c02066d
ARG HC_SHA256_AARCH64=7ea2d4a3ed1d5b8b93331f72666aabf6e219dc73c1791a84ab4ff4a6ef93483d
RUN ARCH=$(uname -m) \
    && case "${ARCH}" in \
        x86_64) HC_SHA256="${HC_SHA256_X86_64}" ;; \
        aarch64) HC_SHA256="${HC_SHA256_AARCH64}" ;; \
        *) echo "hc: unsupported architecture ${ARCH}" >&2; exit 1 ;; \
    esac \
    && mkdir -p /tmp/hc /usr/share/doc/herdr-core \
    && curl -fsSL \
        "https://releases.herdr.dev/core/${HC_VERSION}/herdr-core-linux-${ARCH}.tar.gz" \
        -o /tmp/hc/hc.tar.gz \
    && echo "${HC_SHA256}  /tmp/hc/hc.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/hc/hc.tar.gz -C /tmp/hc \
    && install -m 0755 /tmp/hc/herdr-core /usr/local/bin/herdr-core \
    && ln -s herdr-core /usr/local/bin/hc \
    && install -m 0644 /tmp/hc/LICENSE /tmp/hc/THIRD-PARTY-NOTICES /usr/share/doc/herdr-core/ \
    && rm -rf /tmp/hc \
    && [ "$(hc --version | cut -d' ' -f2)" = "${HC_VERSION}" ]

# fff-mcp — fast file search MCP server for AI agents (glibc build for Debian)
ARG FFF_VERSION=0.11.0
ARG FFF_SHA256_X86_64=1b645947cfa086f8080cd6419899e32cb2c531b122618c1141d9155e449ce647
RUN curl -fsSL \
        "https://github.com/dmtrKovalenko/fff/releases/download/v${FFF_VERSION}/fff-mcp-x86_64-unknown-linux-gnu" \
        -o /usr/local/bin/fff-mcp \
    && echo "${FFF_SHA256_X86_64}  /usr/local/bin/fff-mcp" | sha256sum -c - \
    && chmod +x /usr/local/bin/fff-mcp

# MCP2ZigBee2MQTT — Zigbee2MQTT MCP server for AI assistants (TypeScript, no releases — build from main)
# g++ is the only extra build dep (python3 and make are already installed above). The final layer must hold nothing but
# the built server: g++ is purged again, and everything the build leaves behind outside /opt/mcp2zigbee2mqtt is removed
# in the same RUN (npm cache ~80 MB, node-gyp's Node headers ~60 MB, V8 compile cache). better-sqlite3 is compiled from
# source here; only its .node binary is loaded at runtime, so its vendored SQLite sources and the object files of the
# build are dropped. The final check opens an in-memory database through the compiled binding.
# hadolint ignore=DL3003,DL3008
RUN apt-get update && apt-get install -y --no-install-recommends g++ \
    && mkdir -p /opt/mcp2zigbee2mqtt \
    && curl -fsSL "https://github.com/ichbinder/MCP2ZigBee2MQTT/archive/refs/heads/main.tar.gz" \
        | tar xz -C /opt/mcp2zigbee2mqtt --strip-components=1 \
    && (cd /opt/mcp2zigbee2mqtt \
        && npm install \
        && npm run build \
        && npm prune --omit=dev \
        && test -f node_modules/better-sqlite3/build/Release/better_sqlite3.node \
        && rm -rf node_modules/better-sqlite3/deps node_modules/better-sqlite3/src \
            node_modules/better-sqlite3/build/Release/obj* node_modules/better-sqlite3/build/Release/.deps \
            node_modules/better-sqlite3/build/deps node_modules/better-sqlite3/build/Makefile \
            node_modules/better-sqlite3/build/*.target.mk node_modules/better-sqlite3/build/gyp-mac-tool \
        && node -e "new (require('better-sqlite3'))(':memory:').close()") \
    && apt-get purge -y --auto-remove g++ \
    && rm -rf /var/lib/apt/lists/* /root/.npm /root/.cache/node-gyp /tmp/node-compile-cache

# eza — modern ls replacement, glibc build for Debian
ARG EZA_VERSION=0.23.5
ARG EZA_SHA256_X86_64=35c70c5c43c29108075e58b893234c67ef585f0b53a7eaf8e9e7d4eec9f339b4
RUN mkdir -p /tmp/eza \
    && curl -fsSL \
        "https://github.com/eza-community/eza/releases/download/v${EZA_VERSION}/eza_x86_64-unknown-linux-gnu.tar.gz" \
        -o /tmp/eza/eza.tar.gz \
    && echo "${EZA_SHA256_X86_64}  /tmp/eza/eza.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/eza/eza.tar.gz -C /tmp/eza \
    && mv /tmp/eza/eza /usr/local/bin/ \
    && rm -rf /tmp/eza

# delta — git diff pager with syntax highlighting (glibc build)
ARG DELTA_VERSION=0.23.0
ARG DELTA_SHA256_X86_64=eca9c305f0164bc51413f68aa0722c5bf9d879881fe006a65464ff4325519f26
RUN mkdir -p /tmp/delta \
    && curl -fsSL \
        "https://github.com/dandavison/delta/releases/download/${DELTA_VERSION}/delta-${DELTA_VERSION}-x86_64-unknown-linux-gnu.tar.gz" \
        -o /tmp/delta/delta.tar.gz \
    && echo "${DELTA_SHA256_X86_64}  /tmp/delta/delta.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/delta/delta.tar.gz -C /tmp/delta \
    && mv /tmp/delta/delta-*/delta /usr/local/bin/ \
    && rm -rf /tmp/delta

# difftastic — structural diff (understands syntax), glibc build
ARG DIFFTASTIC_VERSION=0.72.0
ARG DIFFTASTIC_SHA256_X86_64=33ea1f003081e9f2422299a434e6040c89085bd9f102b08f3fe30393720d5d4a
RUN mkdir -p /tmp/difft \
    && curl -fsSL \
        "https://github.com/Wilfred/difftastic/releases/download/${DIFFTASTIC_VERSION}/difft-${DIFFTASTIC_VERSION}-x86_64-unknown-linux-gnu.tar.gz" \
        -o /tmp/difft/difft.tar.gz \
    && echo "${DIFFTASTIC_SHA256_X86_64}  /tmp/difft/difft.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/difft/difft.tar.gz -C /tmp/difft \
    && mv /tmp/difft/difft /usr/local/bin/ \
    && rm -rf /tmp/difft

# yazi — terminal file manager; glibc release requires GLIBC_2.39 (Bookworm has 2.36), use musl build
ARG YAZI_VERSION=26.9.1
ARG YAZI_SHA256_X86_64=9b9c39decccf8cb0ff53a7d637d38f8a79d93bbd0099f4ea9c619ef6bb392f5d
RUN curl -fsSL \
        "https://github.com/sxyazi/yazi/releases/download/v${YAZI_VERSION}/yazi-x86_64-unknown-linux-musl.zip" \
        -o /tmp/yazi.zip \
    && echo "${YAZI_SHA256_X86_64}  /tmp/yazi.zip" | sha256sum -c - \
    && unzip -j /tmp/yazi.zip '*/yazi' '*/ya' -d /usr/local/bin \
    && rm /tmp/yazi.zip

# atuin — shell history with TUI search; glibc release requires GLIBC_2.39 (Bookworm has 2.36), use musl build
ARG ATUIN_VERSION=18.28.0
ARG ATUIN_SHA256_X86_64=f497f5c9af88c45f2015683330d292939ede572283f86b11bf97102d221e0119
RUN mkdir -p /tmp/atuin \
    && curl -fsSL \
        "https://github.com/atuinsh/atuin/releases/download/v${ATUIN_VERSION}/atuin-x86_64-unknown-linux-musl.tar.gz" \
        -o /tmp/atuin/atuin.tar.gz \
    && echo "${ATUIN_SHA256_X86_64}  /tmp/atuin/atuin.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/atuin/atuin.tar.gz -C /tmp/atuin \
    && mv /tmp/atuin/atuin-*/atuin /usr/local/bin/ \
    && rm -rf /tmp/atuin

# tealdeer — fast tldr client; only musl builds available upstream, but musl binaries work fine on glibc
ARG TEALDEER_VERSION=1.9.1
ARG TEALDEER_SHA256_X86_64=5a9c3f0691b9cf375ee5c99de802885f3d50498cf686a539e2ddda028eb6b4f6
RUN curl -fsSL \
        "https://github.com/tealdeer-rs/tealdeer/releases/download/v${TEALDEER_VERSION}/tealdeer-linux-x86_64-musl" \
        -o /usr/local/bin/tldr \
    && echo "${TEALDEER_SHA256_X86_64}  /usr/local/bin/tldr" | sha256sum -c - \
    && chmod +x /usr/local/bin/tldr

# lazygit — Go binary, statically compiled, works everywhere
ARG LAZYGIT_VERSION=0.67.0
ARG LAZYGIT_SHA256_X86_64=0347b058ceccd067f412e6db1a40217a4161fca53663183ffe34d0ac429a3f87
RUN curl -fsSL \
        "https://github.com/jesseduffield/lazygit/releases/download/v${LAZYGIT_VERSION}/lazygit_${LAZYGIT_VERSION}_linux_x86_64.tar.gz" \
        -o /tmp/lazygit.tar.gz \
    && echo "${LAZYGIT_SHA256_X86_64}  /tmp/lazygit.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/lazygit.tar.gz -C /usr/local/bin lazygit \
    && rm /tmp/lazygit.tar.gz

# task — taskfile.dev task runner
RUN curl -fsSL https://taskfile.dev/install.sh | sh -s -- -d -b /usr/local/bin

# bun — JavaScript runtime
RUN curl -fsSL https://bun.sh/install | bash \
    && ln -sf /root/.bun/bin/bun /usr/local/bin/bun \
    && ln -sf /root/.bun/bin/bun /usr/local/bin/bunx

# Ovis — web UI for the hc terminals and agents, served below the Home Assistant ingress path by nginx (/services/).
# Upstream (devswha/ovis) cannot run below a prefix yet; this is the fork akentner/ovis, branch feat/base-path (relative
# build, `<base href>` from the X-Ingress-Path header), rebased onto upstream main 71d486632 (5 commits on top; the
# earlier pin is kept in the fork as tag base-path-pin-628a60d89). Pinned by the full commit, no release tag exists and no
# GitHub API call is made: the commit is fetched directly (git init / fetch --depth 1 / checkout --detach) and asserted
# with rev-parse.
# The ARG default is mirrored 1:1 in build.yaml (verify scenario `drift`). Return to an upstream release once the base
# path lands there (issue devswha/ovis#5316). Built with Bun (already installed above): dev dependencies only for the
# Vite build, then a production-only install; the Bun cache, .git and the parts of the repository the server does not
# read (docs, sites, the desktop/phone apps, the Rust crates) are removed in the same layer. ovis-prune.py then trims
# the rest by reachability: it bundles every entry Ovis can start (`bun build --metafile`), deletes tests, fixtures,
# fakes, dev-only regression scripts, src/ files and node_modules packages that nothing reachable uses (server/ and
# shared/ import a few files from scripts/ and integrations/; src/ is only needed for a handful of files of the plugin
# CLI, the UI itself is the built dist/), and bundles again to prove that every import still resolves. The checkout
# shrinks from ~415 MB to ~80 MB.
ARG OVIS_REF=b8548237e09ab531a5f5c6679c1d0d6a01487cec
COPY ovis-prune.py /tmp/ovis-prune.py
# hadolint ignore=DL3003
RUN export BUN_INSTALL_CACHE_DIR=/tmp/bun-cache \
    && mkdir -p /opt/ovis && cd /opt/ovis \
    && git init -q . \
    && git remote add origin https://github.com/akentner/ovis.git \
    && git fetch -q --depth 1 origin "${OVIS_REF}" \
    && git checkout -q --detach FETCH_HEAD \
    && [ "$(git rev-parse HEAD)" = "${OVIS_REF}" ] \
    && bun install --frozen-lockfile \
    && bun --bun vite build \
    && test -f dist/index.html \
    && rm -rf node_modules \
    && bun install --frozen-lockfile --production \
    && rm -rf .git docs site ovis-site crates push-relay app patches /tmp/bun-cache /root/.bun/install/cache \
    && python3 /tmp/ovis-prune.py /opt/ovis \
    && rm -f /tmp/ovis-prune.py \
    && test -f server/index.ts

# graphify — knowledge graph skill for AI coding assistants (no uv cache in the layer)
RUN UV_NO_CACHE=1 uv tool install graphifyy

# Claude Code — native installer (no Node dependency). The installer places the versioned binary in
# /root/.local/share/claude/versions/<ver> and a launcher symlink in /root/.local/bin/claude; both are moved out
# of /root so no per-user state is baked into the image. The single binary (~250 MB) is kept once, as a seed in
# /opt/claude-initial. run.sh seeds it into the persistent /data/.local/share/claude/versions (only when it is
# newer than what is persisted) and re-creates the launcher /root/.local/bin/claude on EVERY start, pointing it
# into that directory. This works because the updater honours XDG_DATA_HOME=/data/.local/share and writes new
# versions to $XDG_DATA_HOME/claude/versions, so `claude update` really replaces the running version and
# survives image rebuilds. This replaces the originally locked /data/claude/bin layout (phase 23, user decision
# 1): with a launcher symlink pointing outside versions/, `claude update` was reproduced as a silent no-op.
# The seed is executed once with --version so a broken download fails the build.
RUN curl -fsSL https://claude.ai/install.sh | bash \
    && mkdir -p /opt/claude-initial \
    && mv /root/.local/share/claude/versions/* /opt/claude-initial/ \
    && set -- /opt/claude-initial/* \
    && [ "$#" -eq 1 ] \
    && "$1" --version \
    && rm -rf /root/.local/bin/claude /root/.local/share/claude /root/.claude /root/.claude.json

# fx JSON viewer + MariaDB/MySQL MCP server (backs the mariadb-<name> wrappers of Claude Code and Codex) via npm; the
# npm cache stays out of the layer
# hadolint ignore=DL3016
RUN npm install -g fx mcp-server-mysql \
    && rm -rf /root/.npm

# OpenAI Codex CLI — complete musl release package (no Node needed). Pinned like the tools above: ARG defaults are
# mirrored 1:1 in build.yaml (verify scenario `drift`); the digests are the GitHub release asset digests of tag
# rust-v<version>.
# Renovate bumps CODEX_VERSION only — refresh the digests with internal/update-codex-pins.sh. Keep the package layout:
# bin/ contains the CLI and tool hosts; codex-resources/ includes bubblewrap. State lives in CODEX_HOME=/data/.codex.
ARG CODEX_VERSION=0.174.0
ARG CODEX_SHA256_X86_64=c354d08714521549f1b7f68de00c1eceab1672ef621f421e803ba056a7a51013
ARG CODEX_SHA256_AARCH64=9f1bb312a958178ac3e08a1cadb39a9f1a7eaa8db49de69108e53c4500a5e90a
RUN ARCH=$(uname -m) \
    && case "${ARCH}" in \
        x86_64) CODEX_SHA256="${CODEX_SHA256_X86_64}" ;; \
        aarch64) CODEX_SHA256="${CODEX_SHA256_AARCH64}" ;; \
        *) echo "codex: unsupported architecture ${ARCH}" >&2; exit 1 ;; \
    esac \
    && ASSET="codex-package-${ARCH}-unknown-linux-musl" \
    && mkdir -p /tmp/codex \
    && curl -fsSL \
        "https://github.com/openai/codex/releases/download/rust-v${CODEX_VERSION}/${ASSET}.tar.gz" \
        -o /tmp/codex/codex.tar.gz \
    && echo "${CODEX_SHA256}  /tmp/codex/codex.tar.gz" | sha256sum -c - \
    && tar xzf /tmp/codex/codex.tar.gz -C /tmp/codex \
    && mkdir -p /opt/codex \
    && cp -a /tmp/codex/bin /tmp/codex/codex-path /tmp/codex/codex-resources \
        /tmp/codex/codex-package.json /opt/codex/ \
    && ln -s /opt/codex/bin/codex /usr/local/bin/codex \
    && ln -s /opt/codex/bin/codex-code-mode-host /usr/local/bin/codex-code-mode-host \
    && ln -s /opt/codex/bin/codex-exec-server /usr/local/bin/codex-exec-server \
    && test -x /opt/codex/codex-resources/bwrap \
    && test -x /usr/local/bin/codex-code-mode-host \
    && test -x /usr/local/bin/codex-exec-server \
    && rm -rf /tmp/codex \
    && [ "$(codex --version | awk '{print $NF}')" = "${CODEX_VERSION}" ]

# Web UI + nginx config
RUN mkdir -p /opt/coding-assistants
COPY index.html info.html icon.png /opt/coding-assistants/
COPY app/web/static/ /opt/coding-assistants/static/
COPY nginx.conf /etc/nginx/nginx.conf

# Tool context for AI assistants
RUN mkdir -p /etc/coding-assistants
COPY TOOLS.md /etc/coding-assistants/TOOLS.md

# SSH config
COPY sshd_config /etc/ssh/sshd_config
RUN mkdir -p /run/sshd

# Attach-or-create wrapper — the only way into the shared hc session (ttyd and the SSH login hooks call it).
# Kept next to the end of the file on purpose: a change here must not invalidate the download layers above.
COPY coding-assistants-attach /usr/local/bin/coding-assistants-attach
RUN chmod +x /usr/local/bin/coding-assistants-attach

# tool-update — runtime updates of Codex, hc-tui and hc (the pinned versions above are the seeds; see the script header)
COPY tool-update /usr/local/bin/tool-update
RUN chmod +x /usr/local/bin/tool-update

ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_DESCRIPTION
ARG BUILD_NAME
ARG BUILD_REF
ARG BUILD_REPOSITORY
ARG BUILD_VERSION

LABEL \
    io.hass.name="${BUILD_NAME}" \
    io.hass.description="${BUILD_DESCRIPTION}" \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="addon" \
    io.hass.version=${BUILD_VERSION} \
    maintainer="akentner (https://github.com/akentner)" \
    org.opencontainers.image.title="${BUILD_NAME}" \
    org.opencontainers.image.description="${BUILD_DESCRIPTION}" \
    org.opencontainers.image.vendor="Home Assistant Add-ons" \
    org.opencontainers.image.authors="akentner (https://github.com/akentner)" \
    org.opencontainers.image.licenses="MIT" \
    org.opencontainers.image.url="https://github.com/akentner" \
    org.opencontainers.image.source="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.documentation="https://github.com/${BUILD_REPOSITORY}/blob/main/README.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version=${BUILD_VERSION}

COPY run.sh /run.sh
RUN chmod +x /run.sh

CMD ["/run.sh"]

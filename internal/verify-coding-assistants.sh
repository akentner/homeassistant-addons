#!/usr/bin/env bash
# verify-coding-assistants.sh -- Docker verify harness for the coding-assistants/ add-on (phase 23).
#
# Builds the add-on image once, then starts real containers that execute the real run.sh against a stub
# Supervisor API (bashio reads the add-on options from the Supervisor, not from /data/options.json), so every
# behaviour is proven against a running add-on instead of by reading code.
#
# This script BUILDS IMAGES AND STARTS CONTAINERS. Never run it in two worktrees at the same time (repo CLAUDE.md).
#
# Usage: bash internal/verify-coding-assistants.sh [--keep] [SCENARIO...]
#   --keep               keep containers, image and scratch dir for debugging
#   SCENARIO             one or more scenario names, a group prefix (e.g. `claude` = every claude-* scenario) or
#                        `all` (default)
#   CA_VERIFY_IMAGE=TAG  environment knob: reuse an existing image and skip the build (development loop only)
#   CA_VERIFY_DOCKER_ARGS  environment knob: extra `docker run` options for every container (development only)
#
# Scenarios:
#   claude-launcher  Claude Code seeded into /data/.local/share/claude/versions, launcher points into it,
#                    `claude --version` works from a login shell, versions.json carries the version
#   claude-state     ~/.claude state persistence (+ legacy migration), TOOLS.md block in CLAUDE.md rewritten on
#                    every start with user text preserved, seed/newest selection against real re-creations
#   claude-auth      claude_code_oauth_token / anthropic_api_key exported into the ttyd process environment only
#                    when set and non-empty; never written to profile files or logs
#   mcp-servers      `mcp_servers` option merged into /data/.claude.json `.mcpServers` (existing entries win, other
#                    keys survive, a corrupt file is never clobbered, no secret in the log)
#   mcp-integrations zigbee2mqtt (explicit env) and mariadb-<name> wrapper entries in .mcpServers, user edits win
#                    across a container re-creation, no MQTT/database secret in either container log
#   drift            (static, no Docker) build.yaml args mirror the Dockerfile ARG defaults 1:1; a deliberately
#                    changed copy must FAIL the comparison (negative control)
#   hc-core          hc core owned by run.sh (terminal main at /homeassistant, fish terminals with the add-on
#                    environment, watchdog restart after kill -9), two concurrent clients share ONE session, a missing
#                    core degrades to a plain fish shell
#   hc-attach        SSH login hooks (bash + fish) and the ttyd command go through coding-assistants-attach, the
#                    escape variables keep scripted/nested shells out, a real sshd round trip lands in hc-tui (also
#                    two concurrent logins), ssh with a command is not captured, terminals and the core survive a
#                    client disconnect, no hc config.toml is written, the previous multiplexer is gone from image
#                    and code
#   ovis             Ovis (pinned fork commit, base path support) behind nginx /services/ under an ingress-like prefix:
#                    <base href> and cookie path from X-Ingress-Path (a forged value is neutralised), token required
#                    (generated into /data/.ovis-token when the option is empty, the option wins when set, never in
#                    a log or in another process), same-origin check passes only with the browser's host, the UI shell,
#                    an asset, the API and the WebSocket work through the proxy, the CSP allows the add-on's iframe, Ovis
#                    listens on localhost only, hc core keeps its environment (and is replaced by the watchdog after a
#                    kill) with Ovis running
#   surface          versions.json carries claude, hc and hc-tui, MOTD shows them, info.html has the version rows,
#                    backup_exclude lists the hc runtime files, no previous-multiplexer text in TOOLS.md/info.html
#   tools-boot       runtime updates, start side: the image's Codex/hc-tui/hc are active on a fresh volume; a persisted
#                    version strictly newer than the image survives the next start (and the core runs on it), an older
#                    or dangling one never wins (no downgrade, pointers corrected, stale versions pruned); codex, hc and
#                    hc-tui resolve to the same file in ssh, ssh -tt, login bash/fish, ttyd, Ovis and an hc terminal
#   tools-update     tool-update against a stub release host on the private network: --check changes nothing, a wrong or
#                    missing checksum aborts with the install untouched, the right one installs (all Codex launchers,
#                    versions.json, MOTD), rollback and roll-forward, at most two versions, no downgrade; hc: a release of
#                    another protocol generation is refused, `tool-update hc` restarts the core while the terminal and
#                    its program keep running, the core keeps the marker and the add-on environment and the watchdog does
#                    not replace it (also after a bare `hc update` inside a terminal), a bare update to another version
#                    is persisted; everything survives a container re-creation
#   docs             (static, no Docker) DOCS.md carries the headings, commands and paths of the add-on, the removed
#                    herdr plugins and web service are gone from the Dockerfile, build.yaml, config.yaml and nginx.conf,
#                    and the add-on documentation (DOCS.md without its migration section, README.md, the root README
#                    entry, TOOLS.md) no longer names the previous multiplexer; the sweep must fail on a fixture that does
#
# Container model: every add-on start is a NEW container on the same /data volume (Supervisor semantics), so a
# "restart" is `docker rm -f` followed by a fresh `docker run` (restart_ca), never `docker restart`. Containers
# use the image's own s6 /init entrypoint (`with-contenv bashio` needs it), never `--entrypoint bash`.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
ADDON_DIR="${REPO_ROOT}/coding-assistants"

STAMP="$(date +%s)"
IMAGE_NAME="${CA_VERIFY_IMAGE:-coding-assistants-verify:${STAMP}}"
REUSE_IMAGE=0
[[ -n "${CA_VERIFY_IMAGE:-}" ]] && REUSE_IMAGE=1
KEEP=0
# Private network: the stub Supervisor runs as a sidecar container on it, so no container needs a host port, the host
# gateway (blocked by many host firewalls) or `--network host` (shares the host's ports, e.g. with its own sshd).
NET_NAME="ca-verify-${STAMP}"
# CA_VERIFY_DOCKER_ARGS: development knob, extra `docker run` options for every container (word-split), e.g. a
# `-v mutated-run.sh:/run.sh:ro` mount to prove that a check can fail.
read -r -a DEV_EXTRA_ARGS <<<"${CA_VERIFY_DOCKER_ARGS:-}"

SCRATCH_DIR="$(mktemp -d)"
STUB_PY="${SCRATCH_DIR}/stub_supervisor.py"

if [[ -t 1 ]]; then
    red() { printf '\033[0;31m%s\033[0m\n' "$*"; }
    green() { printf '\033[0;32m%s\033[0m\n' "$*"; }
    yellow() { printf '\033[0;33m%s\033[0m\n' "$*"; }
else
    red() { printf '%s\n' "$*"; }
    green() { printf '%s\n' "$*"; }
    yellow() { printf '%s\n' "$*"; }
fi

FAIL=0
CONTAINERS=()
declare -A CA_STUB_UP=()
declare -A CA_DATA=()
declare -A CA_OPTS=()
declare -A CA_EXTRA=()

# Registered scenarios: NAME -> function scenario_<NAME with - replaced by _>
SCENARIOS=(claude-launcher claude-state claude-auth codex-state mcp-servers mcp-integrations drift hc-core hc-attach ovis
    surface tools-boot tools-update docs)
# Scenarios that need neither Docker nor the image: when only these are selected the image build is skipped.
STATIC_SCENARIOS=(drift docs)

cleanup() {
    local c
    if [[ "${KEEP}" == "0" ]]; then
        for c in "${CONTAINERS[@]:-}"; do
            [[ -n "${c}" ]] && docker rm -f "${c}" >/dev/null 2>&1
        done
        [[ "${NET_CREATED:-0}" == "1" ]] && docker network rm "${NET_NAME}" >/dev/null 2>&1
        # Rootful engines leave root-owned files in the scratch dir; remove them through the image if needed.
        rm -rf "${SCRATCH_DIR}" >/dev/null 2>&1
        if [[ -d "${SCRATCH_DIR}" ]]; then
            docker run --rm --entrypoint sh -v "${SCRATCH_DIR}:/scratch" "${IMAGE_NAME}" \
                -c 'rm -rf /scratch/* /scratch/.[!.]*' >/dev/null 2>&1
            rm -rf "${SCRATCH_DIR}" >/dev/null 2>&1
        fi
        [[ "${REUSE_IMAGE}" == "0" ]] && docker rmi "${IMAGE_NAME}" >/dev/null 2>&1
    fi
    return 0
}
trap cleanup EXIT

# --- Scenario selection --------------------------------------------------------------------------------------------
valid_scenarios() { printf '%s ' "${SCENARIOS[@]}" all; echo; }

# expand_scenario NAME -> prints the registered scenario names it stands for (exit 2 when unknown)
expand_scenario() {
    local want="$1" s found=0
    if [[ "${want}" == "all" ]]; then
        printf '%s\n' "${SCENARIOS[@]}"
        return 0
    fi
    for s in "${SCENARIOS[@]}"; do
        if [[ "${s}" == "${want}" || "${s}" == "${want}-"* ]]; then
            printf '%s\n' "${s}"
            found=1
        fi
    done
    [[ "${found}" == "1" ]]
}

SELECTED=()
REQUESTED=()
for arg in "$@"; do
    case "${arg}" in
        --keep) KEEP=1 ;;
        *) REQUESTED+=("${arg}") ;;
    esac
done
[[ ${#REQUESTED[@]} -eq 0 ]] && REQUESTED=(all)
for want in "${REQUESTED[@]}"; do
    if ! expanded_out=$(expand_scenario "${want}"); then
        echo "unknown scenario: ${want}; valid: $(valid_scenarios)" >&2
        exit 2
    fi
    mapfile -t expanded <<<"${expanded_out}"
    for s in "${expanded[@]}"; do
        [[ " ${SELECTED[*]:-} " == *" ${s} "* ]] || SELECTED+=("${s}")
    done
done

NEEDS_IMAGE=0
for s in "${SELECTED[@]}"; do
    [[ " ${STATIC_SCENARIOS[*]} " == *" ${s} "* ]] || NEEDS_IMAGE=1
done
for tool in jq python3; do
    if ! command -v "${tool}" >/dev/null 2>&1; then
        red "${tool} not found in PATH"
        exit 2
    fi
done
if [[ "${NEEDS_IMAGE}" == "1" ]] && ! command -v docker >/dev/null 2>&1; then
    red "docker not found in PATH"
    exit 2
fi
if [[ ! -d "${ADDON_DIR}" ]]; then
    red "coding-assistants/ add-on directory not found: ${ADDON_DIR}"
    exit 2
fi

# --- Image build (mirrors CI, which forwards only the standard build args) --------------------------------------
if [[ "${NEEDS_IMAGE}" == "0" ]]; then
    REUSE_IMAGE=1 # nothing built, nothing to remove in cleanup
    yellow "Only static scenarios selected -- image build skipped"
elif [[ "${REUSE_IMAGE}" == "1" ]]; then
    yellow "Reusing image ${IMAGE_NAME} (CA_VERIFY_IMAGE) -- build skipped"
else
    BUILD_FROM=$(grep -E '^\s*amd64:' "${ADDON_DIR}/build.yaml" | sed -E 's/^\s*amd64: "(.*)"/\1/')
    VERSION=$(grep -E '^\s*VERSION:' "${ADDON_DIR}/build.yaml" | sed -E 's/^\s*VERSION: "(.*)"/\1/')
    yellow "Building ${IMAGE_NAME} from ${ADDON_DIR}/ (BUILD_FROM=${BUILD_FROM} VERSION=${VERSION})"
    if ! docker build -t "${IMAGE_NAME}" \
        --build-arg "BUILD_FROM=${BUILD_FROM}" \
        --build-arg "VERSION=${VERSION}" \
        "${ADDON_DIR}" >"${SCRATCH_DIR}/build.log" 2>&1; then
        red "docker build failed -- see ${SCRATCH_DIR}/build.log"
        tail -60 "${SCRATCH_DIR}/build.log"
        KEEP=1
        exit 1
    fi
    green "image built"
fi

# --- Stub Supervisor -------------------------------------------------------------------------------------------------
# bashio::config -> GET /addons/self/options/config, bashio::app.version (or addon.version) -> GET
# /addons/self/info. The options file (argv[2]) is re-read on every request so a scenario can change options between
# restarts.
cat >"${STUB_PY}" <<'PYEOF'
import json
import re
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

OPTIONS_FILE = sys.argv[1]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _handle(self):
        length = int(self.headers.get("Content-Length", 0) or 0)
        if length:
            self.rfile.read(length)
        path = self.path.split("?", 1)[0]
        data = {}
        if self.command == "GET" and path == "/addons/self/options/config":
            with open(OPTIONS_FILE) as handle:
                data = json.load(handle)
        elif self.command == "GET" and re.fullmatch(r"/addons/[^/]+/info", path):
            data = {"version": "1.0.0-verify", "slug": "coding_assistants"}
        body = json.dumps({"result": "ok", "data": data}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = do_PUT = do_DELETE = _handle


server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
server.serve_forever()
PYEOF

# --- Helpers -----------------------------------------------------------------------------------------------------
ca_cname() { printf 'ca-verify-%s-%s' "${STAMP}" "$1"; }

# write_options FILE [JQ_FILTER] -- base options object, optionally modified by a jq filter
write_options() {
    local file="$1" filter="${2:-.}"
    jq -n '{
        log_level: "info", authorized_keys: [], terminal_font_size: 16, terminal_theme: "default",
        terminal_font_family: "monospace", ha_url: "http://homeassistant:8123", ha_token: "verify-ha-token",
        zigbee2mqtt: {enabled: false}, mycli: {enabled: false, connections: []},
        mcp_servers: [], env_vars: [], bash_aliases: []
    }' | jq "${filter}" >"${file}"
}

# start_ca NAME DATA_DIR OPTIONS_FILE [EXTRA_DOCKER_ARGS...]
start_ca() {
    local name="$1" data="$2" opts="$3"
    shift 3
    local cname ha_dir
    cname="$(ca_cname "${name}")"
    mkdir -p "${data}"
    if [[ "$(realpath "${opts}")" != "$(realpath -m "${data}/options.json")" ]]; then
        cp "${opts}" "${data}/options.json"
    fi
    ha_dir="$(dirname "${data}")/homeassistant-${name}"
    mkdir -p "${ha_dir}"

    if [[ "${NET_CREATED:-0}" != "1" ]]; then
        docker network create "${NET_NAME}" >/dev/null
        NET_CREATED=1
    fi
    # One stub per container name (it re-reads the options file from the mounted data dir on every request).
    if [[ -z "${CA_STUB_UP[${name}]:-}" ]]; then
        CONTAINERS+=("${cname}-stub")
        docker run -d --name "${cname}-stub" --network "${NET_NAME}" --entrypoint python3 \
            -v "${STUB_PY}:/stub.py:ro" -v "${data}:/data:ro" "${IMAGE_NAME}" /stub.py /data/options.json >/dev/null
        CA_STUB_UP[${name}]=1
    fi

    CA_DATA[${name}]="${data}"
    CA_OPTS[${name}]="${opts}"
    CA_EXTRA[${name}]="$(printf '%s\n' "$@")"

    CONTAINERS+=("${cname}")
    docker run -d --name "${cname}" --network "${NET_NAME}" \
        -e "SUPERVISOR_API=http://${cname}-stub:8000" \
        -e SUPERVISOR_TOKEN=verify-supervisor-token \
        -v "${data}:/data" \
        -v "${ha_dir}:/homeassistant" \
        "${DEV_EXTRA_ARGS[@]}" \
        "$@" \
        "${IMAGE_NAME}" >/dev/null
}

# wait_ca NAME -- nginx starts last in run.sh, so a 200 on versions.json proves run.sh reached its end
wait_ca() {
    local cname i
    cname="$(ca_cname "$1")"
    for i in $(seq 1 120); do
        if docker exec "${cname}" curl -fsS http://127.0.0.1:8099/versions.json >/dev/null 2>&1; then
            return 0
        fi
        if [[ "$(docker inspect -f '{{.State.Running}}' "${cname}" 2>/dev/null)" != "true" ]]; then
            red "FAIL: container ${1} exited before nginx answered"
            docker logs "${cname}" 2>&1 | tail -60
            FAIL=1
            return 1
        fi
        sleep 1
    done
    red "FAIL: container ${1} did not become ready within 120 s"
    docker logs "${cname}" 2>&1 | tail -60
    FAIL=1
    return 1
}

# restart_ca NAME -- new container on the same /data (Supervisor semantics), same parameters as before
restart_ca() {
    local name="$1" extra=()
    docker rm -f "$(ca_cname "${name}")" >/dev/null 2>&1
    if [[ -n "${CA_EXTRA[${name}]}" ]]; then
        mapfile -t extra <<<"${CA_EXTRA[${name}]}"
    fi
    start_ca "${name}" "${CA_DATA[${name}]}" "${CA_OPTS[${name}]}" "${extra[@]}"
}

ca_exec() { docker exec "$(ca_cname "$1")" "${@:2}"; }
ca_logs() { docker logs "$(ca_cname "$1")" 2>&1; }

# ca_pid NAME COMM -- first PID whose /proc/PID/comm equals COMM (procps may be absent in the image)
ca_pid() {
    # shellcheck disable=SC2016
    ca_exec "$1" sh -c 'for d in /proc/[0-9]*; do
        if [ "$(cat "$d/comm" 2>/dev/null)" = "$1" ]; then echo "${d#/proc/}"; break; fi
    done' sh "$2"
}

# ca_environ NAME PID -- the process environment, one VAR=value per line
# shellcheck disable=SC2016
ca_environ() { ca_exec "$1" sh -c 'tr "\0" "\n" < "/proc/$1/environ"' sh "$2"; }

pass() { green "PASS: $*"; }
fail() {
    red "FAIL: $*"
    FAIL=1
}

# assert_eq DESC ACTUAL EXPECTED
assert_eq() {
    if [[ "$2" == "$3" ]]; then pass "$1"; else fail "$1 (expected '$3', got '$2')"; fi
}
# assert_match DESC ACTUAL REGEX
assert_match() {
    if [[ "$2" =~ $3 ]]; then pass "$1"; else fail "$1 (expected match of '$3', got '$2')"; fi
}
# assert_ok DESC CMD... / assert_fail DESC CMD...
assert_ok() {
    local desc="$1"
    shift
    if "$@" >/dev/null 2>&1; then pass "${desc}"; else fail "${desc} (command failed: $*)"; fi
}
assert_fail() {
    local desc="$1"
    shift
    if "$@" >/dev/null 2>&1; then fail "${desc} (command unexpectedly succeeded: $*)"; else pass "${desc}"; fi
}

# =============================================================================
# Scenario claude-launcher
# =============================================================================
scenario_claude_launcher() {
    local data="${SCRATCH_DIR}/launcher/data" opts out ver link versions_json json_ver
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}"
    start_ca launcher "${data}" "${opts}"
    wait_ca launcher || return 0

    out=$(ca_exec launcher bash -lc 'claude --version')
    ver="${out%% *}"
    assert_match "claude --version works in a login shell and starts with a semver" "${ver}" '^[0-9]+\.[0-9]+\.[0-9]+'

    link=$(ca_exec launcher readlink /root/.local/bin/claude)
    assert_match "launcher points into the persistent versions directory" "${link}" \
        '^/data/\.local/share/claude/versions/'
    assert_ok "launcher target exists and is executable" ca_exec launcher test -x "${link}"
    # shellcheck disable=SC2016
    assert_eq "XDG_DATA_HOME in a login shell" "$(ca_exec launcher bash -lc 'echo $XDG_DATA_HOME')" \
        "/data/.local/share"

    versions_json=$(ca_exec launcher curl -fsS http://127.0.0.1:8099/versions.json)
    json_ver="$(jq -r '.claude' <<<"${versions_json}" 2>/dev/null)"
    assert_match "versions.json carries a claude semver" "${json_ver}" '^[0-9]+\.[0-9]+\.[0-9]+'
    assert_eq "versions.json claude field equals the launcher version" "${json_ver}" "${ver}"
}

# =============================================================================
# Scenario claude-state
# =============================================================================
# ca_count NAME PATTERN FILE -- number of lines matching PATTERN (grep -c, never fails)
ca_count() { ca_exec "$1" grep -c -- "$2" "$3" || true; }

# claude_block_equals_tools NAME -- the span between the markers equals coding-assistants/TOOLS.md
claude_block_equals_tools() {
    diff -B <(ca_exec "$1" sed -n '/^<!-- coding-assistants:begin -->$/,/^<!-- coding-assistants:end -->$/p' \
        /data/.claude/CLAUDE.md | sed '1d;$d') "${ADDON_DIR}/TOOLS.md"
}

# claude_write_fake_version NAME VERSION -- executable stub "claude" inside the persistent versions dir
claude_write_fake_version() {
    # shellcheck disable=SC2016
    ca_exec "$1" sh -c 'printf "#!/bin/sh\necho \"%s (Claude Code)\"\n" "$1" > "/data/.local/share/claude/versions/$1" \
        && chmod +x "/data/.local/share/claude/versions/$1"' sh "$2"
}

scenario_claude_state() {
    local data="${SCRATCH_DIR}/state/data" opts note1 note2 seed link
    mkdir -p "${data}/claude/.claude"
    opts="${data}/options.json"
    write_options "${opts}"

    # Stage 1: legacy volume (/data/claude/.claude*) with a user CLAUDE.md holding a stale block
    printf 'legacy\n' >"${data}/claude/.claude/legacy.txt"
    printf 'USER-NOTE-1\n<!-- coding-assistants:begin -->\nstale\n<!-- coding-assistants:end -->\n' \
        >"${data}/claude/.claude/CLAUDE.md"
    printf '{"legacyKey":true}\n' >"${data}/claude/.claude.json"
    start_ca state "${data}" "${opts}"
    wait_ca state || return 0

    assert_ok "legacy .claude content was migrated" ca_exec state test -f /data/.claude/legacy.txt
    assert_eq "legacy .claude.json was migrated" "$(ca_exec state jq -r '.legacyKey' /data/.claude.json)" "true"
    assert_eq "/root/.claude points to /data/.claude" "$(ca_exec state readlink /root/.claude)" "/data/.claude"
    assert_eq "/root/.claude.json points to /data/.claude.json" "$(ca_exec state readlink /root/.claude.json)" \
        "/data/.claude.json"
    assert_eq "/data/.claude mode is 700" "$(ca_exec state stat -c %a /data/.claude)" "700"
    assert_eq "/data/.claude.json mode is 600" "$(ca_exec state stat -c %a /data/.claude.json)" "600"
    assert_ok "CLAUDE.md block equals TOOLS.md" claude_block_equals_tools state
    assert_eq "stale block text is gone" "$(ca_count state '^stale$' /data/.claude/CLAUDE.md)" "0"
    assert_eq "USER-NOTE-1 appears exactly once" "$(ca_count state '^USER-NOTE-1$' /data/.claude/CLAUDE.md)" "1"
    assert_ok "legacy .claude file still exists" ca_exec state test -f /data/claude/.claude/legacy.txt
    assert_ok "legacy .claude.json still exists" ca_exec state test -f /data/claude/.claude.json

    # Stage 2: user text after the block survives a re-creation; the block is rewritten, not duplicated
    ca_exec state sh -c 'echo USER-NOTE-2 >> /data/.claude/CLAUDE.md'
    restart_ca state
    wait_ca state || return 0
    note1="$(ca_count state '^USER-NOTE-1$' /data/.claude/CLAUDE.md)"
    note2="$(ca_count state '^USER-NOTE-2$' /data/.claude/CLAUDE.md)"
    assert_eq "USER-NOTE-1 still appears exactly once after a restart" "${note1}" "1"
    assert_eq "USER-NOTE-2 appears exactly once after a restart" "${note2}" "1"
    assert_eq "exactly one begin marker after a restart" \
        "$(ca_count state '^<!-- coding-assistants:begin -->$' /data/.claude/CLAUDE.md)" "1"
    assert_ok "CLAUDE.md block still equals TOOLS.md after a restart" claude_block_equals_tools state

    # Stage 3: a newer persisted version wins over the image seed
    claude_write_fake_version state 99.0.0
    restart_ca state
    wait_ca state || return 0
    link="$(ca_exec state readlink /root/.local/bin/claude)"
    assert_match "launcher targets the newer persisted version" "${link}" '/99\.0\.0$'
    assert_eq "claude --version prints the persisted version" \
        "$(ca_exec state bash -lc 'claude --version' | head -n 1 | cut -d' ' -f1)" "99.0.0"

    # Stage 4: a strictly newer image seed is copied in when the persisted set is older
    seed="$(docker run --rm --entrypoint sh "${IMAGE_NAME}" -c 'ls /opt/claude-initial' | head -n 1)"
    ca_exec state sh -c 'rm -rf /data/.local/share/claude/versions/* /data/.local/share/claude/versions/.[!.]*'
    claude_write_fake_version state 0.0.1
    restart_ca state
    wait_ca state || return 0
    link="$(ca_exec state readlink /root/.local/bin/claude)"
    assert_eq "launcher targets the image seed version" "${link}" "/data/.local/share/claude/versions/${seed}"
    assert_ok "seed binary was copied into the persistent versions dir" \
        ca_exec state test -x "/data/.local/share/claude/versions/${seed}"
    assert_ok "older persisted 0.0.1 was left in place" ca_exec state test -f /data/.local/share/claude/versions/0.0.1
}

# =============================================================================
# Scenario claude-auth
# =============================================================================
# Fixture values deliberately do not look like real provider keys (keeps secret scanners quiet).
CA_OAUTH_FIXTURE="verify-oauth-token-value"
CA_APIKEY_FIXTURE="verify-api-key-value"

# claude_auth_env_count NAME PID VAR -- number of VAR=... lines in the process environment
claude_auth_env_count() { ca_environ "$1" "$2" | grep -c "^$3=" || true; }

scenario_claude_auth() {
    local data opts pid env logs

    # Container A: both options set
    data="${SCRATCH_DIR}/auth-a/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" ".claude_code_oauth_token=\"${CA_OAUTH_FIXTURE}\" | .anthropic_api_key=\"${CA_APIKEY_FIXTURE}\""
    start_ca auth-a "${data}" "${opts}"
    if wait_ca auth-a; then
        pid="$(ca_pid auth-a ttyd)"
        if [[ -z "${pid}" ]]; then
            fail "ttyd process not found in container A"
        else
            env="$(ca_environ auth-a "${pid}")"
            assert_ok "ttyd environment has CLAUDE_CODE_OAUTH_TOKEN with the option value" \
                grep -qxF "CLAUDE_CODE_OAUTH_TOKEN=${CA_OAUTH_FIXTURE}" <<<"${env}"
            assert_ok "ttyd environment has ANTHROPIC_API_KEY with the option value" \
                grep -qxF "ANTHROPIC_API_KEY=${CA_APIKEY_FIXTURE}" <<<"${env}"
        fi
        assert_eq "oauth token value is absent from /etc/profile.d/00-coding-assistants.sh" \
            "$(ca_count auth-a "${CA_OAUTH_FIXTURE}" /etc/profile.d/00-coding-assistants.sh)" "0"
        assert_eq "api key value is absent from /etc/profile.d/00-coding-assistants.sh" \
            "$(ca_count auth-a "${CA_APIKEY_FIXTURE}" /etc/profile.d/00-coding-assistants.sh)" "0"
        assert_eq "oauth token value is absent from the fish conf.d file" \
            "$(ca_count auth-a "${CA_OAUTH_FIXTURE}" /data/.config/fish/conf.d/00-coding-assistants.fish)" "0"
        assert_eq "api key value is absent from the fish conf.d file" \
            "$(ca_count auth-a "${CA_APIKEY_FIXTURE}" /data/.config/fish/conf.d/00-coding-assistants.fish)" "0"
        logs="$(ca_logs auth-a)"
        assert_eq "neither secret value appears in the container log" \
            "$(grep -c -e "${CA_OAUTH_FIXTURE}" -e "${CA_APIKEY_FIXTURE}" <<<"${logs}" || true)" "0"
    fi

    # Containers B1 / B2: options absent, then empty strings -- nothing may be exported, not even empty
    local variant filter
    for variant in absent empty; do
        data="${SCRATCH_DIR}/auth-b-${variant}/data"
        mkdir -p "${data}"
        opts="${data}/options.json"
        filter="."
        [[ "${variant}" == "empty" ]] && filter='.claude_code_oauth_token="" | .anthropic_api_key=""'
        write_options "${opts}" "${filter}"
        start_ca "auth-b-${variant}" "${data}" "${opts}"
        wait_ca "auth-b-${variant}" || continue
        pid="$(ca_pid "auth-b-${variant}" ttyd)"
        if [[ -z "${pid}" ]]; then
            fail "ttyd process not found in container B (${variant})"
            continue
        fi
        assert_eq "no CLAUDE_CODE_OAUTH_TOKEN in the ttyd environment (options ${variant})" \
            "$(claude_auth_env_count "auth-b-${variant}" "${pid}" CLAUDE_CODE_OAUTH_TOKEN)" "0"
        assert_eq "no ANTHROPIC_API_KEY in the ttyd environment (options ${variant})" \
            "$(claude_auth_env_count "auth-b-${variant}" "${pid}" ANTHROPIC_API_KEY)" "0"
    done
}

# =============================================================================
# Scenario codex-state
# =============================================================================
CA_OPENAI_FIXTURE="verify-openai-key-value"

# shellcheck disable=SC2016
scenario_codex_state() {
    local data opts pid env agents="/data/.codex/AGENTS.md"

    # Container A: user AGENTS.md with a stale block, OPENAI_API_KEY set
    data="${SCRATCH_DIR}/codex-a/data"
    mkdir -p "${data}/.codex"
    opts="${data}/options.json"
    write_options "${opts}" ".openai_api_key=\"${CA_OPENAI_FIXTURE}\""
    printf 'USER-NOTE-1\n<!-- coding-assistants:begin -->\nstale\n<!-- coding-assistants:end -->\n' >"${data}/.codex/AGENTS.md"
    start_ca codex-a "${data}" "${opts}"
    wait_ca codex-a || return 0

    assert_match "codex --version prints the pinned version" \
        "$(ca_exec codex-a codex --version)" "codex-cli $(build_yaml_args "${ADDON_DIR}/build.yaml" |
            awk -F'\t' '$1 == "CODEX_VERSION" { print $2 }')\$"
    assert_ok "Codex code-mode host is executable" ca_exec codex-a test -x /usr/local/bin/codex-code-mode-host
    assert_ok "Codex exec server is executable" ca_exec codex-a test -x /usr/local/bin/codex-exec-server
    assert_ok "Codex package metadata is preserved" ca_exec codex-a test -f /opt/codex/codex-package.json
    assert_match "bundled Codex bubblewrap starts" \
        "$(ca_exec codex-a /opt/codex/codex-resources/bwrap --version)" '^bubblewrap '
    assert_eq "/data/.codex mode is 700" "$(ca_exec codex-a stat -c %a /data/.codex)" "700"
    assert_eq "stale block text is gone" "$(ca_count codex-a '^stale$' "${agents}")" "0"
    assert_eq "USER-NOTE-1 appears exactly once" "$(ca_count codex-a '^USER-NOTE-1$' "${agents}")" "1"
    assert_ok "AGENTS.md block equals TOOLS.md" diff -B \
        <(ca_exec codex-a sed -n '/^<!-- coding-assistants:begin -->$/,/^<!-- coding-assistants:end -->$/p' "${agents}" |
            sed '1d;$d') "${ADDON_DIR}/TOOLS.md"
    assert_eq "login shell has CODEX_HOME" "$(ca_exec codex-a bash -lc 'echo $CODEX_HOME')" "/data/.codex"
    assert_eq "attach wrapper defaults CODEX_HOME" \
        "$(ca_count codex-a '^: "${CODEX_HOME:=/data/.codex}"$' /usr/local/bin/coding-assistants-attach)" "1"
    assert_eq "fish conf.d sets CODEX_HOME" \
        "$(ca_count codex-a '^set -x CODEX_HOME /data/.codex$' /data/.config/fish/conf.d/00-coding-assistants.fish)" "1"
    pid="$(ca_pid codex-a ttyd)"
    if [[ -z "${pid}" ]]; then
        fail "ttyd process not found in codex container A"
    else
        env="$(ca_environ codex-a "${pid}")"
        assert_ok "ttyd environment has OPENAI_API_KEY with the option value" \
            grep -qxF "OPENAI_API_KEY=${CA_OPENAI_FIXTURE}" <<<"${env}"
        assert_ok "ttyd environment has CODEX_HOME" grep -qxF "CODEX_HOME=/data/.codex" <<<"${env}"
    fi
    assert_eq "api key value is absent from /etc/profile.d/00-coding-assistants.sh" \
        "$(ca_count codex-a "${CA_OPENAI_FIXTURE}" /etc/profile.d/00-coding-assistants.sh)" "0"
    assert_eq "api key value is absent from the fish conf.d file" \
        "$(ca_count codex-a "${CA_OPENAI_FIXTURE}" /data/.config/fish/conf.d/00-coding-assistants.fish)" "0"
    assert_eq "api key value is absent from the container log" \
        "$(ca_logs codex-a | grep -c -e "${CA_OPENAI_FIXTURE}" || true)" "0"
    assert_match "versions.json carries the codex version" \
        "$(ca_exec codex-a jq -r .codex /opt/coding-assistants/versions.json)" '^[0-9]+\.[0-9]+\.[0-9]+'

    # Restart: user text after the block survives, the block is rewritten, not duplicated
    ca_exec codex-a sh -c "echo USER-NOTE-2 >> ${agents}"
    restart_ca codex-a
    wait_ca codex-a || return 0
    assert_eq "USER-NOTE-1 still appears exactly once after a restart" "$(ca_count codex-a '^USER-NOTE-1$' "${agents}")" "1"
    assert_eq "USER-NOTE-2 appears exactly once after a restart" "$(ca_count codex-a '^USER-NOTE-2$' "${agents}")" "1"
    assert_eq "exactly one begin marker after a restart" \
        "$(ca_count codex-a '^<!-- coding-assistants:begin -->$' "${agents}")" "1"

    # Container B: option absent / empty -- nothing may be exported, not even an empty OPENAI_API_KEY
    docker rm -f "$(ca_cname codex-a)" >/dev/null 2>&1
    local variant filter
    for variant in absent empty; do
        docker rm -f "$(ca_cname codex-b-absent)" >/dev/null 2>&1
        data="${SCRATCH_DIR}/codex-b-${variant}/data"
        mkdir -p "${data}"
        opts="${data}/options.json"
        filter="."
        [[ "${variant}" == "empty" ]] && filter='.openai_api_key=""'
        write_options "${opts}" "${filter}"
        start_ca "codex-b-${variant}" "${data}" "${opts}"
        wait_ca "codex-b-${variant}" || continue
        pid="$(ca_pid "codex-b-${variant}" ttyd)"
        if [[ -z "${pid}" ]]; then
            fail "ttyd process not found in codex container B (${variant})"
            continue
        fi
        assert_eq "no OPENAI_API_KEY in the ttyd environment (option ${variant})" \
            "$(ca_environ "codex-b-${variant}" "${pid}" | grep -c '^OPENAI_API_KEY=' || true)" "0"
    done
}

# =============================================================================
# Scenario mcp-servers
# =============================================================================
# Fixture values deliberately do not look like real credentials (keeps secret scanners quiet).
CA_MCP_URL_SECRET="private_verify_secret"
CA_MCP_API_KEY="verify-api-key"
CA_MCP_SERVERS_FIXTURE='[
    {"name":"ha-mcp","type":"http","url":"http://ha-mcp.invalid:9583/private_verify_secret"},
    {"name":"fff","type":"stdio","command":"/usr/local/bin/fff-mcp"},
    {"name":"with-extras","type":"stdio","command":"node","args":["/opt/x/index.js","--flag"],
     "env":[{"name":"API_KEY","value":"verify-api-key"}]}
]'

# json_check DESC JSON JQ_EXPR -- PASS when `jq -e EXPR` is truthy on JSON
json_check() {
    if jq -e "$3" <<<"$2" >/dev/null 2>&1; then pass "$1"; else fail "$1 (jq: $3)"; fi
}

# ca_sha256 NAME FILE -- sha256 of a file inside the container
ca_sha256() { ca_exec "$1" sha256sum "$2" | cut -d' ' -f1; }

scenario_mcp_servers() {
    local data opts cj logs seed_sha

    # Container A: pre-seeded Claude state with a user-edited ha-mcp entry
    data="${SCRATCH_DIR}/mcp-a/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" ".mcp_servers=${CA_MCP_SERVERS_FIXTURE}"
    printf '%s' '{"oauthAccount":{"emailAddress":"verify@example.invalid"},"projects":{"/homeassistant":{"allowedTools":[]}},"mcpServers":{"ha-mcp":{"type":"http","url":"http://user-edited.invalid/"}}}' \
        >"${data}/.claude.json"
    start_ca mcp-a "${data}" "${opts}"
    if wait_ca mcp-a; then
        cj="$(ca_exec mcp-a cat /data/.claude.json)"
        json_check "A: oauthAccount survived" "${cj}" '.oauthAccount.emailAddress == "verify@example.invalid"'
        json_check "A: projects survived" "${cj}" '.projects["/homeassistant"].allowedTools == []'
        json_check "A: user-edited ha-mcp entry wins over the add-on default" "${cj}" \
            '.mcpServers["ha-mcp"].url == "http://user-edited.invalid/"'
        json_check "A: fff entry has Claude's stdio shape" "${cj}" \
            '.mcpServers.fff == {"type":"stdio","command":"/usr/local/bin/fff-mcp","args":[],"env":{}}'
        json_check "A: with-extras carries args and env" "${cj}" \
            '.mcpServers["with-extras"].args == ["/opt/x/index.js","--flag"] and .mcpServers["with-extras"].env.API_KEY == "verify-api-key"'
        assert_ok "A: /root/.claude.json is still a symlink" ca_exec mcp-a test -L /root/.claude.json
        assert_eq "A: /data/.claude.json mode is 600" "$(ca_exec mcp-a stat -c %a /data/.claude.json)" "600"

        logs="$(ca_logs mcp-a)"
        assert_eq "A: no MCP secret in the container log" \
            "$(grep -c -e "${CA_MCP_URL_SECRET}" -e "${CA_MCP_API_KEY}" <<<"${logs}" || true)" "0"
    fi

    # Container B: fresh volume, no pre-seed
    data="${SCRATCH_DIR}/mcp-b/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" ".mcp_servers=${CA_MCP_SERVERS_FIXTURE}"
    start_ca mcp-b "${data}" "${opts}"
    if wait_ca mcp-b; then
        cj="$(ca_exec mcp-b cat /data/.claude.json)"
        json_check "B: ha-mcp gets the add-on default http entry" "${cj}" \
            '.mcpServers["ha-mcp"] == {"type":"http","url":"http://ha-mcp.invalid:9583/private_verify_secret"}'
        json_check "B: exactly three servers registered" "${cj}" '.mcpServers | length == 3'
    fi

    # Container C: corrupt .claude.json must stay byte-identical and must not stop run.sh
    data="${SCRATCH_DIR}/mcp-c/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" ".mcp_servers=${CA_MCP_SERVERS_FIXTURE}"
    printf '%s' '{not json' >"${data}/.claude.json"
    seed_sha="$(sha256sum "${data}/.claude.json" | cut -d' ' -f1)"
    start_ca mcp-c "${data}" "${opts}"
    if wait_ca mcp-c; then
        assert_eq "C: corrupt .claude.json is byte-identical after the start" \
            "$(ca_sha256 mcp-c /data/.claude.json)" "${seed_sha}"
        logs="$(ca_logs mcp-c)"
        assert_eq "C: the failed merge is logged as a warning" \
            "$(grep -c 'WARNING.*Could not merge MCP servers' <<<"${logs}" || true)" "1"
        assert_eq "C: no MCP secret in the container log" \
            "$(grep -c -e "${CA_MCP_URL_SECRET}" -e "${CA_MCP_API_KEY}" <<<"${logs}" || true)" "0"
        pass "C: run.sh still reached its end (nginx answered)"
    fi
}

# =============================================================================
# Scenario mcp-integrations
# =============================================================================
CA_MQTT_PASS_FIXTURE="verify-mqtt-pass"
CA_DB_PASS_FIXTURE="verify-db-pass"

scenario_mcp_integrations() {
    local data opts cj logs1 logs2
    data="${SCRATCH_DIR}/mcpi/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" '
        .zigbee2mqtt = {enabled: true, mqtt_broker_url: "mqtt://mqtt.invalid:1883", mqtt_username: "verify-mqtt-user",
            mqtt_password: "verify-mqtt-pass", mqtt_base_topic: "z2m-verify", db_path: "/data/zigbee2mqtt-mcp.db",
            log_level: "info"}
        | .mycli = {enabled: true, default: "homeassistant", connections: [
            {name: "homeassistant", host: "db.invalid", port: 3306, username: "verify-db-user",
             password: "verify-db-pass", database: "verify"},
            {name: "analytics", host: "db.invalid", port: 3306, username: "verify-db-user",
             password: "verify-db-pass", database: "verify"}]}
        | .mcp_servers = []'
    start_ca mcpi "${data}" "${opts}"
    wait_ca mcpi || return 0

    cj="$(ca_exec mcpi cat /data/.claude.json)"
    json_check "zigbee2mqtt command and args" "${cj}" \
        '.mcpServers.zigbee2mqtt.type == "stdio" and .mcpServers.zigbee2mqtt.command == "node"
         and .mcpServers.zigbee2mqtt.args == ["/opt/mcp2zigbee2mqtt/dist/index.js"]'
    json_check "zigbee2mqtt carries an explicit env object with the MQTT values" "${cj}" \
        '.mcpServers.zigbee2mqtt.env.MQTT_PASSWORD == "verify-mqtt-pass"
         and .mcpServers.zigbee2mqtt.env.MQTT_BASE_TOPIC == "z2m-verify"
         and .mcpServers.zigbee2mqtt.env.DB_PATH == "/data/zigbee2mqtt-mcp.db"'
    local conn
    for conn in homeassistant analytics; do
        json_check "mariadb-${conn} is a stdio entry pointing at its wrapper" "${cj}" \
            ".mcpServers[\"mariadb-${conn}\"].type == \"stdio\" and .mcpServers[\"mariadb-${conn}\"].command == \"/usr/local/bin/mariadb-${conn}\""
        assert_ok "wrapper script mariadb-${conn} exists and is executable" ca_exec mcpi test -x "/usr/local/bin/mariadb-${conn}"
    done

    # User edits win across a container re-creation (written through a temp file + cp, like run.sh does)
    ca_exec mcpi sh -c 'jq ".mcpServers[\"mariadb-analytics\"].command = \"user-edited\"
        | .mcpServers.zigbee2mqtt.env.MQTT_BASE_TOPIC = \"user-topic\"" /data/.claude.json > /tmp/edit.json \
        && cp /tmp/edit.json /data/.claude.json'
    logs1="$(ca_logs mcpi)"
    restart_ca mcpi
    wait_ca mcpi || return 0
    cj="$(ca_exec mcpi cat /data/.claude.json)"
    json_check "edited mariadb-analytics command survived the re-creation" "${cj}" \
        '.mcpServers["mariadb-analytics"].command == "user-edited"'
    json_check "edited zigbee2mqtt MQTT_BASE_TOPIC survived the re-creation" "${cj}" \
        '.mcpServers.zigbee2mqtt.env.MQTT_BASE_TOPIC == "user-topic"'
    json_check "unedited entries are still present after the re-creation" "${cj}" \
        '.mcpServers | has("mariadb-homeassistant") and has("zigbee2mqtt")'

    logs2="$(ca_logs mcpi)"
    assert_eq "no MQTT/database secret in the first container log" \
        "$(grep -c -e "${CA_MQTT_PASS_FIXTURE}" -e "${CA_DB_PASS_FIXTURE}" <<<"${logs1}" || true)" "0"
    assert_eq "no MQTT/database secret in the second container log" \
        "$(grep -c -e "${CA_MQTT_PASS_FIXTURE}" -e "${CA_DB_PASS_FIXTURE}" <<<"${logs2}" || true)" "0"
}

# =============================================================================
# Scenario drift (static: no container, no image)
# =============================================================================
# CI forwards only the standard build args, so the hc, hc-tui and codex pins live as Dockerfile ARG defaults and are
# mirrored in build.yaml `args:`. Every build.yaml arg except VERSION must equal the Dockerfile default, and every
# Dockerfile `ARG HC_*=` / `ARG CODEX_*=` default must exist in build.yaml.

# build_yaml_args FILE -- the `args:` block as KEY<TAB>VALUE lines (quotes stripped)
build_yaml_args() {
    awk '
        /^args:/ { in_args = 1; next }
        in_args && /^[^[:space:]#]/ { in_args = 0 }
        in_args && /^[[:space:]]+[A-Za-z0-9_]+:/ {
            line = $0
            sub(/^[[:space:]]+/, "", line)
            key = substr(line, 1, index(line, ":") - 1)
            value = substr(line, index(line, ":") + 1)
            gsub(/^[[:space:]]+|[[:space:]]+$/, "", value)
            gsub(/^"|"$/, "", value)
            printf "%s\t%s\n", key, value
        }' "$1"
}

# drift_compare BUILD_YAML DOCKERFILE -- prints every mismatch, returns 1 when there is at least one
drift_compare() {
    local build_yaml="$1" dockerfile="$2" rc=0 key value default keys=""
    while IFS=$'\t' read -r key value; do
        keys="${keys} ${key} "
        [[ "${key}" == "VERSION" ]] && continue
        default="$(grep -E "^ARG ${key}=" "${dockerfile}" | head -n 1 | cut -d= -f2-)"
        if [[ -z "${default}" ]]; then
            echo "drift: build.yaml arg ${key} has no 'ARG ${key}=' default in the Dockerfile"
            rc=1
        elif [[ "${default}" != "${value}" ]]; then
            echo "drift: ${key} differs (build.yaml '${value}', Dockerfile '${default}')"
            rc=1
        fi
    done < <(build_yaml_args "${build_yaml}")
    while IFS= read -r key; do
        [[ "${keys}" == *" ${key} "* ]] || {
            echo "drift: Dockerfile ARG ${key} has no key in build.yaml args"
            rc=1
        }
    done < <(grep -E '^ARG [A-Z0-9]+(_[A-Z0-9]+)*_(VERSION|SHA256_[A-Z0-9_]+|REF)=' "${dockerfile}" | sed -E 's/^ARG ([A-Z0-9_]+)=.*/\1/')
    return "${rc}"
}

scenario_drift() {
    local by="${ADDON_DIR}/build.yaml" df="${ADDON_DIR}/Dockerfile" tmp="${SCRATCH_DIR}/drift"
    mkdir -p "${tmp}"
    if out="$(drift_compare "${by}" "${df}")"; then
        pass "build.yaml args mirror the Dockerfile ARG defaults"
    else
        fail "build.yaml and the Dockerfile ARG defaults drifted: ${out}"
    fi
    local key
    for key in HC_VERSION HC_SHA256_X86_64 HC_SHA256_AARCH64 HC_TUI_VERSION HC_TUI_SHA256_X86_64 \
        CODEX_VERSION CODEX_SHA256_X86_64 CODEX_SHA256_AARCH64 YQ_VERSION YQ_SHA256_X86_64 \
        HA_CLI_VERSION TTYD_VERSION FFF_VERSION EZA_VERSION DELTA_VERSION DIFFTASTIC_VERSION YAZI_VERSION ATUIN_VERSION \
        TEALDEER_VERSION LAZYGIT_VERSION; do
        assert_eq "build.yaml carries the pin ${key}" \
            "$(build_yaml_args "${by}" | grep -c "^${key}"$'\t')" "1"
    done
    assert_match "hc (x86_64, aarch64) and hc-tui digests are 64-character hex SHA256 values" \
        "$(build_yaml_args "${by}" | awk -F'\t' '$1 ~ /^HC(_TUI)?_SHA256_/ { print $2 }' | tr '\n' ' ')" '^([0-9a-f]{64} ){3}$'

    assert_match "codex digests are 64-character hex SHA256 values" \
        "$(build_yaml_args "${by}" | awk -F'\t' '$1 ~ /^CODEX_SHA256_/ { print $2 }' | tr '\n' ' ')" '^([0-9a-f]{64} ){2}$'

    # Negative controls: the comparison must fail on a changed value and on a pin missing from build.yaml.
    sed -E 's/^(  HC_VERSION: ").*(")$/\10.0.0-drift\2/' "${by}" >"${tmp}/changed-value.yaml"
    if drift_compare "${tmp}/changed-value.yaml" "${df}" >/dev/null; then
        fail "negative control: a changed HC_VERSION did not fail the drift check"
    else
        pass "negative control: a changed HC_VERSION fails the drift check"
    fi
    grep -v '^  HC_TUI_SHA256_X86_64:' "${by}" >"${tmp}/missing-key.yaml"
    if drift_compare "${tmp}/missing-key.yaml" "${df}" >/dev/null; then
        fail "negative control: a pin missing from build.yaml did not fail the drift check"
    else
        pass "negative control: a pin missing from build.yaml fails the drift check"
    fi
    sed -E 's/^(  CODEX_SHA256_X86_64: ").*(")$/\1deadbeef\2/' "${by}" >"${tmp}/changed-codex-digest.yaml"
    if drift_compare "${tmp}/changed-codex-digest.yaml" "${df}" >/dev/null; then
        fail "negative control: a changed CODEX_SHA256_X86_64 did not fail the drift check"
    else
        pass "negative control: a changed CODEX_SHA256_X86_64 fails the drift check"
    fi
    sed -E 's/^(  YQ_SHA256_X86_64: ").*(")$/\1deadbeef\2/' "${by}" >"${tmp}/changed-yq-digest.yaml"
    if drift_compare "${tmp}/changed-yq-digest.yaml" "${df}" >/dev/null; then
        fail "negative control: a changed YQ_SHA256_X86_64 did not fail the drift check"
    else
        pass "negative control: a changed YQ_SHA256_X86_64 fails the drift check"
    fi
    grep -v '^  CODEX_VERSION:' "${by}" >"${tmp}/missing-codex.yaml"
    if drift_compare "${tmp}/missing-codex.yaml" "${df}" >/dev/null; then
        fail "negative control: CODEX_VERSION missing from build.yaml did not fail the drift check"
    else
        pass "negative control: CODEX_VERSION missing from build.yaml fails the drift check"
    fi
}

# =============================================================================
# Scenario herdr-core
# =============================================================================
# ca_pty_probe CONTAINER SECONDS COUNT CMD... -- run CMD COUNT times concurrently, each in its own pseudo-terminal
# (120 columns by 40 rows) inside the container, let them run for SECONDS, then print one line per client:
#   comm=<comm of the pty child after the wait> alive=<0|1> bytes=<bytes read> text=<first 400 printable chars>
# and kill the children. The script is piped to `docker exec -i` (stdin of the exec is the script, the children get
# the pty as stdin).
CA_PTY_PROBE_PY='
import fcntl
import os
import pty
import select
import signal
import struct
import sys
import termios
import time

seconds = float(sys.argv[1])
count = int(sys.argv[2])
cmd = sys.argv[3:]
winsize = struct.pack("HHHH", 40, 120, 0, 0)

clients = []
for _ in range(count):
    pid, fd = pty.fork()
    if pid == 0:
        fcntl.ioctl(0, termios.TIOCSWINSZ, winsize)
        os.environ.setdefault("TERM", "xterm-256color")
        try:
            os.execvp(cmd[0], cmd)
        except OSError as exc:
            os.write(2, ("exec failed: %s\n" % exc).encode())
            os._exit(127)
    clients.append({"pid": pid, "fd": fd, "open": True, "data": b""})

end = time.time() + seconds
while time.time() < end:
    fds = [c["fd"] for c in clients if c["open"]]
    if not fds:
        time.sleep(0.2)
        continue
    ready, _, _ = select.select(fds, [], [], 0.2)
    for client in clients:
        if client["open"] and client["fd"] in ready:
            try:
                chunk = os.read(client["fd"], 65536)
            except OSError:
                chunk = b""
            if chunk:
                client["data"] += chunk
            else:
                client["open"] = False

for client in clients:
    pid = client["pid"]
    try:
        with open("/proc/%d/comm" % pid) as handle:
            comm = handle.read().strip()
    except OSError:
        comm = "gone"
    done, _ = os.waitpid(pid, os.WNOHANG)
    alive = 1 if done == 0 else 0
    text = []
    for char in client["data"].decode("utf-8", "replace"):
        if char == "\n":
            text.append("\\n")
        elif " " <= char <= "~":
            text.append(char)
        if len(text) >= 400:
            break
    print("comm=%s alive=%d bytes=%d text=%s" % (comm, alive, len(client["data"]), "".join(text)[:400]), flush=True)

for client in clients:
    for sig in (signal.SIGKILL,):
        try:
            os.killpg(client["pid"], sig)
        except OSError:
            try:
                os.kill(client["pid"], sig)
            except OSError:
                pass
    try:
        os.waitpid(client["pid"], 0)
    except OSError:
        pass
'

ca_pty_probe() {
    local container="$1" seconds="$2" count="$3"
    shift 3
    printf '%s' "${CA_PTY_PROBE_PY}" | docker exec -i "${container}" python3 -I - "${seconds}" "${count}" "$@"
}

# probe_field LINE FIELD -- value of comm|alive|bytes from a ca_pty_probe line
probe_field() { sed -nE "s/^.*\b$2=([^ ]*).*$/\1/p" <<<"$1" | head -n 1; }
# probe_text LINE -- everything after "text="
probe_text() { sed -nE 's/^.* text=(.*)$/\1/p' <<<"$1"; }

# ca_hc NAME ARGS... -- hc CLI with the add-on's socket and state dirs (docker exec does not carry run.sh's exports)
ca_hc() {
    ca_exec "$1" env XDG_CONFIG_HOME=/data/.config XDG_STATE_HOME=/data/.local/state HC_SOCKET=/run/hc/core.sock \
        hc "${@:2}"
}

# hc_core_up NAME -- the core answers on its socket (a plain connect: hc commands would start a stopped core)
hc_core_up() {
    ca_exec "$1" python3 -I -c 'import socket, sys
s = socket.socket(socket.AF_UNIX)
s.settimeout(1)
s.connect(sys.argv[1])' /run/hc/core.sock
}

# hc_core_pid NAME -- PID of the running core (`herdr-core serve`; found without any hc command, because hc commands
# start a stopped core with the caller's environment and would race the watchdog)
hc_core_pid() { ca_exec "$1" pgrep -f '^/usr/local/bin/herdr-core serve' 2>/dev/null | head -n 1; }

# hc_tui_count NAME -- number of hc-tui client processes
hc_tui_count() {
    # shellcheck disable=SC2016
    ca_exec "$1" sh -c 'n=0; for d in /proc/[0-9]*; do
        [ "$(cat "$d/comm" 2>/dev/null)" = hc-tui ] && n=$((n + 1))
    done; echo "$n"'
}

# hc_wait_core NAME [NOT_PID] -- wait up to 30 s for a running core (with a pid different from NOT_PID)
hc_wait_core() {
    local i pid
    for i in $(seq 1 60); do
        if hc_core_up "$1" >/dev/null 2>&1; then
            pid="$(hc_core_pid "$1")"
            if [[ -n "${pid}" && "${pid}" != "null" && "${pid}" != "${2:-}" ]]; then
                return 0
            fi
        fi
        sleep 0.5
    done
    return 1
}

# hc_terminals NAME FILTER -- jq FILTER over `hc ls --json`
hc_terminals() { ca_hc "$1" ls --json 2>/dev/null | jq -r "$2"; }

scenario_hc_core() {
    local data opts want_ver want_tui out i pid1 pid2 expected got line1 line2 text line
    data="${SCRATCH_DIR}/hc-core/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" ".claude_code_oauth_token=\"${CA_OAUTH_FIXTURE}\""
    start_ca hc-core "${data}" "${opts}"
    wait_ca hc-core || return 0

    want_ver="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_VERSION" { print $2 }')"
    want_tui="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_TUI_VERSION" { print $2 }')"
    assert_eq "hc --version shows the build.yaml pin" "$(ca_exec hc-core hc --version | cut -d' ' -f2)" "${want_ver}"
    assert_match "hc-tui --version shows the build.yaml pin" "$(ca_exec hc-core hc-tui --version)" "${want_tui//./\\.}"

    assert_ok "the hc core answers on /run/hc/core.sock" hc_core_up hc-core
    assert_eq "the socket directory is private (mode 700)" "$(ca_exec hc-core stat -c %a /run/hc)" "700"

    assert_eq "exactly one terminal exists before the first client" "$(hc_terminals hc-core '.terminals | length')" "1"
    assert_eq "that terminal is named main" "$(hc_terminals hc-core '.terminals[0].name')" "main"
    assert_eq "terminal main has cwd /homeassistant" "$(hc_terminals hc-core '.terminals[0].cwd')" "/homeassistant"
    assert_eq "terminal main runs fish" "$(hc_terminals hc-core '.terminals[0].agent')" "fish"

    # The terminal environment is the core's environment: fish, the add-on exports, PATH with the launcher.
    # shellcheck disable=SC2016
    out="$(ca_hc hc-core run --no-parent --json sh -c 'echo "$SHELL|$HA_URL|$CLAUDE_CODE_OAUTH_TOKEN|$(command -v claude)"' 2>&1 | jq -r '.output' | tr -d '\r' | tail -n 1)"
    expected="/usr/bin/fish|http://homeassistant:8123|${CA_OAUTH_FIXTURE}|/root/.local/bin/claude"
    assert_eq "terminal environment (SHELL|HA_URL|oauth token|claude path)" "${out}" "${expected}"

    # Watchdog: kill -9 the core, run.sh's loop must bring up a different one within 30 s.
    # Crash of the core process (the holder survives and respawns a core WITHOUT the add-on environment): the watchdog in
    # run.sh notices that, says so, and replaces holder and core; new terminals have the add-on environment again.
    pid1="$(hc_core_pid hc-core)"
    if [[ -z "${pid1}" ]]; then
        fail "could not find the hc core process"
    else
        ca_exec hc-core kill -9 "${pid1}"
        out=""
        for i in $(seq 1 60); do
            sleep 1
            # shellcheck disable=SC2016
            out="$(ca_hc hc-core run --no-parent --json sh -c 'echo "$SHELL|$HA_URL|$CLAUDE_CODE_OAUTH_TOKEN|$(command -v claude)"' 2>/dev/null | jq -r '.output' 2>/dev/null | tr -d '\r' | tail -n 1)"
            [[ "${out}" == "${expected}" && "$(hc_core_pid hc-core)" != "${pid1}" ]] && break
        done
        assert_eq "terminal environment after the core crash (watchdog replaced the core)" "${out}" "${expected}"
        assert_match "the replacement is logged as a warning" "$(ca_logs hc-core)" 'WARNING.*hc core .*restarting it'
    fi

    # Crash of holder and core together: same result.
    pid1="$(hc_core_pid hc-core)"
    ca_exec hc-core pkill -9 -f '^/usr/local/bin/herdr-core'
    out=""
    for i in $(seq 1 60); do
        sleep 1
        # shellcheck disable=SC2016
        out="$(ca_hc hc-core run --no-parent --json sh -c 'echo "$SHELL|$HA_URL|$CLAUDE_CODE_OAUTH_TOKEN|$(command -v claude)"' 2>/dev/null | jq -r '.output' 2>/dev/null | tr -d '\r' | tail -n 1)"
        [[ "${out}" == "${expected}" && "$(hc_core_pid hc-core)" != "${pid1}" ]] && break
    done
    assert_eq "terminal environment after killing holder and core" "${out}" "${expected}"

    # Shared session: end every terminal, then two simultaneous clients through the wrapper. Both must stay alive in
    # hc-tui, share ONE core and leave exactly one terminal main (the flock in the wrapper).
    for i in $(hc_terminals hc-core '.terminals[].address'); do
        ca_hc hc-core kill "${i}" >/dev/null 2>&1
    done
    assert_eq "the core has no live terminal before the clients attach" "$(hc_terminals hc-core '.terminals | length')" "0"
    out="$(ca_pty_probe "$(ca_cname hc-core)" 6 2 coding-assistants-attach)"
    line1="$(sed -n 1p <<<"${out}")"
    line2="$(sed -n 2p <<<"${out}")"
    for i in 1 2; do
        line="${line1}"
        [[ "${i}" == "2" ]] && line="${line2}"
        assert_eq "client ${i} is alive" "$(probe_field "${line}" alive)" "1"
        assert_eq "client ${i} runs hc-tui" "$(probe_field "${line}" comm)" "hc-tui"
        if [[ "$(probe_field "${line}" bytes)" -gt 0 ]] 2>/dev/null; then
            pass "client ${i} produced output"
        else
            fail "client ${i} produced no output (${line})"
        fi
    done
    assert_eq "exactly one terminal main after two concurrent first clients" \
        "$(hc_terminals hc-core '[.terminals[] | select(.name == "main")] | length')" "1"
    assert_eq "no other terminal was created" "$(hc_terminals hc-core '.terminals | length')" "1"

    # Fallback: no core answers (wrong socket) -> message and a plain fish shell, never a dead terminal.
    out="$(ca_pty_probe "$(ca_cname hc-core)" 14 1 env HC_SOCKET=/tmp/no-hc-here/core.sock coding-assistants-attach)"
    text="$(probe_text "${out}")"
    assert_match "fallback message is shown" "${text}" 'the hc core is not running, starting a plain fish shell'
    assert_eq "fallback shell is fish" "$(probe_field "${out}" comm)" "fish"
    assert_eq "fallback shell stays alive" "$(probe_field "${out}" alive)" "1"
}

# =============================================================================
# Scenario hc-attach
# =============================================================================
# legacy_multiplexer_sweep FILE... -- case-insensitive whole-word search for the previous multiplexer. Shell scripts
# are searched without their comment lines (a comment may explain what was removed); every other file in full.
# Prints each hit, returns 1 when there is at least one.
legacy_multiplexer_sweep() {
    local file hits rc=0
    for file in "$@"; do
        if [[ "${file}" == *.sh ]]; then
            hits="$(grep -v '^[[:space:]]*#' "${file}" | grep -niw 'tmux' || true)"
        else
            hits="$(grep -niw 'tmux' "${file}" || true)"
        fi
        if [[ -n "${hits}" ]]; then
            echo "${file}: ${hits}"
            rc=1
        fi
    done
    return "${rc}"
}

scenario_hc_attach() {
    local data opts cname pid cmdline out line sweep_out bg_out baseline during
    data="${SCRATCH_DIR}/hc-attach/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}"
    start_ca hc-attach "${data}" "${opts}"
    wait_ca hc-attach || return 0
    cname="$(ca_cname hc-attach)"

    # No client has attached yet: the add-on itself must not have written an hc config (hc defaults only).
    assert_fail "no hc config.toml exists before any client attached" \
        ca_exec hc-attach test -e /data/.config/herdr-core/config.toml

    assert_eq "profile.d hook calls the wrapper" \
        "$(ca_count hc-attach 'exec coding-assistants-attach' /etc/profile.d/00-coding-assistants.sh)" "1"
    assert_eq "fish conf hook calls the wrapper" \
        "$(ca_count hc-attach 'exec coding-assistants-attach' /data/.config/fish/conf.d/00-coding-assistants.fish)" "1"

    pid="$(ca_pid hc-attach ttyd)"
    if [[ -z "${pid}" ]]; then
        fail "ttyd process not found"
    else
        # shellcheck disable=SC2016
        cmdline="$(ca_exec hc-attach sh -c 'tr "\0" " " < "/proc/$1/cmdline"' sh "${pid}")"
        assert_match "ttyd command line ends in coding-assistants-attach" "${cmdline}" 'coding-assistants-attach $'
    fi
    assert_ok "the web terminal answers through nginx" \
        ca_exec hc-attach curl -fsS -o /dev/null http://127.0.0.1:8099/terminal/

    # Login-hook guards, exercised with a real login shell in a pseudo-terminal: only an interactive SSH login
    # without the escape variables is captured by the wrapper (the client replaces the login shell: comm hc-tui).
    out="$(ca_pty_probe "${cname}" 5 1 env "SSH_CONNECTION=127.0.0.1 1 127.0.0.1 2222" bash -l)"
    assert_eq "SSH login shell is replaced by the hc-tui client" "$(probe_field "${out}" comm)" "hc-tui"
    out="$(ca_pty_probe "${cname}" 5 1 env "SSH_CONNECTION=127.0.0.1 1 127.0.0.1 2222" CODING_ASSISTANTS_NO_ATTACH=1 bash -l)"
    assert_eq "CODING_ASSISTANTS_NO_ATTACH keeps the login shell" "$(probe_field "${out}" comm)" "bash"
    out="$(ca_pty_probe "${cname}" 5 1 env "SSH_CONNECTION=127.0.0.1 1 127.0.0.1 2222" HC_TERMINAL_ID=t1 bash -l)"
    assert_eq "HC_TERMINAL_ID (inside an hc terminal) keeps the login shell" "$(probe_field "${out}" comm)" "bash"
    out="$(ca_pty_probe "${cname}" 5 1 bash -l)"
    assert_eq "a login shell without SSH_CONNECTION is not captured" "$(probe_field "${out}" comm)" "bash"

    # Real sshd round trip: the profile hook must start an hc-tui client. The bind-mounted /data belongs to the host
    # user here, but sshd (StrictModes) only trusts authorized_keys below a root-owned /data, as in Home Assistant.
    ca_exec hc-attach chown root:root /data
    ca_exec hc-attach sh -c 'rm -f /tmp/verify-ssh-key /tmp/verify-ssh-key.pub \
        && ssh-keygen -q -t ed25519 -N "" -f /tmp/verify-ssh-key \
        && cat /tmp/verify-ssh-key.pub >> /root/.ssh/authorized_keys'
    baseline="$(hc_tui_count hc-attach)"
    bg_out="${SCRATCH_DIR}/hc-attach-ssh.out"
    ca_pty_probe "${cname}" 8 1 ssh -tt -p 2222 -i /tmp/verify-ssh-key -o StrictHostKeyChecking=no \
        -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR root@127.0.0.1 >"${bg_out}" 2>&1 &
    local probe_pid=$!
    sleep 5
    during="$(hc_tui_count hc-attach)"
    wait "${probe_pid}"
    line="$(cat "${bg_out}")"
    if [[ "${during}" -gt "${baseline}" ]]; then
        pass "ssh login started an hc-tui process (${baseline} -> ${during}) through the profile hook"
    else
        fail "ssh login did not start an hc-tui client (processes ${baseline} -> ${during}): ${line}"
    fi
    if [[ "$(probe_field "${line}" bytes)" -gt 0 && "${line}" != *"Permission denied"* ]] 2>/dev/null; then
        pass "ssh round trip produced output"
    else
        fail "ssh round trip produced no output (${line})"
    fi

    # A command given on the ssh command line runs in a non-login, non-interactive shell: never captured by the
    # wrapper, with or without a forced tty (scp/sftp/rsync and `ssh host cmd` depend on it).
    local ssh_opts=(-p 2222 -i /tmp/verify-ssh-key -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null
        -o LogLevel=ERROR)
    baseline="$(hc_tui_count hc-attach)"
    # shellcheck disable=SC2016
    out="$(ca_exec hc-attach ssh "${ssh_opts[@]}" root@127.0.0.1 'echo "flags=$- term=${HC_TERMINAL_ID-unset}"' 2>&1)"
    assert_match "ssh with a command: plain non-interactive shell, no hc-tui" "${out}" '^flags=[^i]* term=unset$'
    out="$(ca_pty_probe "${cname}" 4 1 ssh -tt "${ssh_opts[@]}" root@127.0.0.1 'echo ran-without-attach')"
    assert_match "ssh -tt with a command runs the command, no attach" "$(probe_text "${out}")" 'ran-without-attach'
    assert_eq "no hc-tui client was started by the non-interactive commands" "$(hc_tui_count hc-attach)" "${baseline}"

    # Terminals survive a client disconnect: the SSH client above was killed (SIGKILL), the core and its terminal
    # `main` must be untouched, the client process must be gone, and a reconnect must attach again.
    local core_pid after_pid
    core_pid="$(hc_core_pid hc-attach)"
    ca_hc hc-attach send main 'sleep 4242' >/dev/null 2>&1
    sleep 1
    assert_eq "no hc-tui client is left after the SSH client died" "$(hc_tui_count hc-attach)" "${baseline}"
    ca_pty_probe "${cname}" 6 2 ssh -tt "${ssh_opts[@]}" root@127.0.0.1 >"${bg_out}" 2>&1 &
    probe_pid=$!
    sleep 4
    during="$(hc_tui_count hc-attach)"
    wait "${probe_pid}"
    assert_eq "two concurrent SSH logins share the session (two hc-tui clients)" "${during}" "$((baseline + 2))"
    after_pid="$(hc_core_pid hc-attach)"
    assert_eq "the core survived both disconnects (same pid)" "${after_pid}" "${core_pid}"
    out="$(ca_hc hc-attach ls --json | jq -r '.terminals[] | select(.name == "main") | .state')"
    assert_eq "terminal main is still live" "${out}" "live"
    assert_ok "the program started in main keeps running across disconnects" ca_exec hc-attach pgrep -f 'sleep 4242'
    ca_hc hc-attach interrupt main >/dev/null 2>&1

    # SSH client state (config, known hosts) written by a user survives a container replacement.
    # shellcheck disable=SC2016
    assert_ok "write SSH client fixtures through their normal paths" ca_exec hc-attach bash -lc '
        printf "%s\n" "Host verify-machine" "    HostName verify.example" > ~/.ssh/config
        printf "verify.example %s\n" "$(cat /data/ssh/ssh_host_ed25519_key.pub)" > ~/.ssh/known_hosts
    '
    restart_ca hc-attach
    wait_ca hc-attach || return 0
    assert_eq "SSH resolves the saved alias after container replacement" \
        "$(ca_exec hc-attach ssh -G verify-machine 2>/dev/null | awk '$1 == "hostname" {print $2}')" \
        "verify.example"
    assert_ok "SSH trusts the stored host after container replacement" \
        ca_exec hc-attach ssh-keygen -F verify.example
    assert_ok "authorized_keys is regenerated from the configured options" \
        ca_exec hc-attach bash -c '[[ -f ~/.ssh/authorized_keys && ! -s ~/.ssh/authorized_keys ]]'

    # The previous multiplexer is gone: image and repository.
    assert_fail "the previous multiplexer is not installed in the image" \
        ca_exec hc-attach sh -c 'command -v tmux'
    assert_fail "its system-wide config file is not in the image" ca_exec hc-attach test -e /etc/tmux.conf
    assert_fail "its config file is gone from the repository" test -e "${ADDON_DIR}/tmux.conf"
    if sweep_out="$(legacy_multiplexer_sweep "${ADDON_DIR}/Dockerfile" "${ADDON_DIR}/nginx.conf" "${ADDON_DIR}/run.sh")"; then
        pass "no mention of the previous multiplexer in Dockerfile, nginx.conf and run.sh (code lines)"
    else
        fail "leftover of the previous multiplexer: ${sweep_out}"
    fi
}

# =============================================================================
# Scenario surface
# =============================================================================
# yaml_list_has FILE KEY ENTRY -- the top-level YAML list KEY in FILE contains the quoted entry ENTRY
# =============================================================================
# Scenario ovis
# =============================================================================
# The ingress prefix Home Assistant puts in front of the add-on; its Supervisor strips it and sends it in X-Ingress-Path.
OVIS_INGRESS="/api/hassio_ingress/abc123"
# The host the browser used (HA ingress passes it in X-Forwarded-Host, and the browser's Origin names it).
OVIS_BROWSER_HOST="ha.verify.test"

# ovis_curl NAME ARGS... -- curl inside the container, against nginx (port 8099) as the Supervisor's ingress would call it
ovis_curl() { ca_exec "$1" curl -sS --max-time 20 "${@:2}"; }

# ca_env_has NAME PID LINE -- the process environment has exactly this VAR=value line
ca_env_has() { ca_environ "$1" "$2" | grep -qxF -- "$3"; }

# ovis_pid NAME -- PID of the Ovis server process
ovis_pid() { ca_exec "$1" pgrep -f '^bun --no-env-file server/index.ts' 2>/dev/null | head -n 1; }

# ovis_wait NAME -- Ovis answers on its own port (up to 90 s: Bun starts it, it connects to the hc core)
ovis_wait() {
    local i
    for i in $(seq 1 90); do
        if ca_exec "$1" curl -fsS --max-time 3 http://127.0.0.1:7317/api/health >/dev/null 2>&1; then return 0; fi
        sleep 1
    done
    return 1
}

# ovis_ws NAME TOKEN -- opens /ws through nginx like the browser would (cookie, Origin, forwarded host and ingress path)
# and prints the number of text frames received within 8 s, or the HTTP status of a refused handshake.
OVIS_WS_PY='
import asyncio, sys
import websockets

token, ingress, host = sys.argv[1:4]

async def main():
    headers = {"Origin": f"http://{host}", "X-Forwarded-Host": host, "X-Ingress-Path": ingress}
    if token:
        headers["Cookie"] = f"ovis_token={token}"
    try:
        async with websockets.connect("ws://127.0.0.1:8099/services/ws?surface=web", additional_headers=headers) as ws:
            frames = 0
            try:
                while True:
                    await asyncio.wait_for(ws.recv(), timeout=8)
                    frames += 1
            except (asyncio.TimeoutError, websockets.ConnectionClosed):
                pass
            print(f"frames={frames}")
    except websockets.InvalidStatus as error:
        print(f"status={error.response.status_code}")

asyncio.run(main())
'
ovis_ws() { printf '%s' "${OVIS_WS_PY}" | docker exec -i "$(ca_cname "$1")" python3 -I - "$2" "${OVIS_INGRESS}" "${OVIS_BROWSER_HOST}"; }

scenario_ovis() {
    local data opts token headers body asset cookie code want_csp got_csp pid core i env_out
    data="${SCRATCH_DIR}/ovis/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}"
    start_ca ovis "${data}" "${opts}"
    wait_ca ovis || return 0
    if ovis_wait ovis; then pass "Ovis answers on 127.0.0.1:7317"; else
        fail "Ovis did not answer within 90 s"
        ca_logs ovis | tail -30
        return 0
    fi

    # --- token: empty option -> generated, kept, private, never logged or leaked to other processes -----------------
    assert_eq "an empty ovis_token generates /data/.ovis-token (mode 600)" "$(ca_exec ovis stat -c %a /data/.ovis-token)" "600"
    token="$(ca_exec ovis cat /data/.ovis-token)"
    assert_match "the generated token is long and alphanumeric" "${token}" '^[A-Za-z0-9]{24,}$'
    if ca_logs ovis | grep -qF "${token}"; then fail "the Ovis token appears in the container log"; else pass "the Ovis token is not in the container log"; fi
    pid="$(ovis_pid ovis)"
    assert_ok "the Ovis process has OVIS_TOKEN set to the token" ca_env_has ovis "${pid}" "OVIS_TOKEN=${token}"
    env_out="$(ca_environ ovis "${pid}")"
    for i in "PORT=7317" "HOST=127.0.0.1" "OVIS_STATE_DIR=/data/.ovis" "OVIS_RUNTIME=herdr-core" "OVIS_HC_BIN=/usr/local/bin/hc" \
        "OVIS_TELEMETRY=0" "HC_SOCKET=/run/hc/core.sock"; do
        if grep -qxF "${i}" <<<"${env_out}"; then pass "the Ovis environment has ${i}"; else fail "the Ovis environment lacks ${i}"; fi
    done
    for i in ttyd sshd nginx; do
        if [[ -n "$(ca_pid ovis "${i}")" ]] && ca_environ ovis "$(ca_pid ovis "${i}")" | grep -q '^OVIS_TOKEN='; then
            fail "the Ovis token leaked into the environment of ${i}"
        else
            pass "${i} does not carry the Ovis token"
        fi
    done
    if ca_exec ovis grep -rqF "${token}" /etc/profile.d /data/.config 2>/dev/null; then fail "the Ovis token is written to a profile or config file"; else pass "the Ovis token is not in the profile files or /data/.config"; fi
    assert_ok "Ovis state lives below /data/.ovis" ca_exec ovis test -d /data/.ovis
    # Localhost only: the container's own address must refuse the port.
    # shellcheck disable=SC2016
    if ca_exec ovis sh -c 'curl -sS --max-time 3 "http://$(hostname -i | cut -d" " -f1):7317/api/health" >/dev/null 2>&1'; then
        fail "Ovis is reachable on the container address (must bind 127.0.0.1)"
    else
        pass "Ovis does not listen on the container address"
    fi

    # --- nginx: prefix handling, shell, assets --------------------------------------------------------------------
    headers="$(ovis_curl ovis -D - -o /dev/null "http://127.0.0.1:8099/services")"
    assert_match "/services redirects to /services/ with a relative Location" "${headers}" 'HTTP/1.1 301.*[Ll]ocation: services/'
    body="$(ovis_curl ovis -H "X-Ingress-Path: ${OVIS_INGRESS}" -H "X-Forwarded-Host: ${OVIS_BROWSER_HOST}" "http://127.0.0.1:8099/services/")"
    assert_match "the shell carries <base href> below the ingress path" "${body}" "<base href=\"${OVIS_INGRESS}/services/\""
    assert_match "the shell is Ovis' index.html (module script, relative assets)" "${body}" 'src="\./assets/[^"]+\.js"'
    body="$(ovis_curl ovis "http://127.0.0.1:8099/services/")"
    assert_match "without an ingress header the base is /services/" "${body}" '<base href="/services/"'
    body="$(ovis_curl ovis -H 'X-Ingress-Path: /x"><script>alert(1)</script>' "http://127.0.0.1:8099/services/")"
    if grep -qF '<script>alert' <<<"${body}"; then fail "a forged X-Ingress-Path reached the page"; else pass "a forged X-Ingress-Path does not reach the page"; fi
    assert_match "a forged X-Ingress-Path falls back to base /" "${body}" '<base href="/" />'
    body="$(ovis_curl ovis -H 'X-Forwarded-Prefix: /evil' "http://127.0.0.1:8099/services/")"
    assert_match "a client's X-Forwarded-Prefix is dropped by nginx" "${body}" '<base href="/services/"'
    asset="$(grep -oE 'src="\./assets/[^"]+\.js"' <<<"${body}" | head -n 1 | sed -E 's/^src="\.\/(.*)"$/\1/')"
    assert_eq "an asset is served through the stripped prefix" \
        "$(ovis_curl ovis -o /dev/null -w '%{http_code} %{content_type}' "http://127.0.0.1:8099/services/${asset}" | cut -d';' -f1)" \
        "200 text/javascript"
    assert_eq "the manifest names the prefix" \
        "$(ovis_curl ovis -H "X-Ingress-Path: ${OVIS_INGRESS}" "http://127.0.0.1:8099/services/manifest.webmanifest" | jq -r '.scope')" \
        "${OVIS_INGRESS}/services/"
    # The page may be framed by the add-on page: same directives as Ovis' own policy, only frame-ancestors differs.
    got_csp="$(ovis_curl ovis -D - -o /dev/null "http://127.0.0.1:8099/services/" | tr -d '\r' | grep -i '^content-security-policy:')"
    assert_eq "exactly one Content-Security-Policy header" "$(grep -ci '^content-security-policy:' <<<"${got_csp}")" "1"
    # shellcheck disable=SC2016
    want_csp="$(ca_exec ovis bun --no-env-file -e 'import { CSP_DIRECTIVES } from "/opt/ovis/shared/web-policy.ts"; console.log(CSP_DIRECTIVES.join("; "))' | sed "s/frame-ancestors 'none'/frame-ancestors 'self'/")"
    assert_eq "the CSP equals Ovis' directives with frame-ancestors 'self'" "${got_csp#*: }" "${want_csp}"

    # --- auth: token required, cookie scoped to the prefix, same-origin check -----------------------------------
    assert_eq "the API refuses an anonymous caller" \
        "$(ovis_curl ovis -o /dev/null -w '%{http_code}' -H "X-Ingress-Path: ${OVIS_INGRESS}" "http://127.0.0.1:8099/services/api/session")" "401"
    json_check "/api/health tells an anonymous caller that a token is required" \
        "$(ovis_curl ovis -H "X-Ingress-Path: ${OVIS_INGRESS}" "http://127.0.0.1:8099/services/api/health")" '.auth.required == true and .auth.authenticated == false'
    code="$(ovis_curl ovis -o /dev/null -w '%{http_code}' -X POST -H 'Content-Type: application/json' -H "Origin: http://${OVIS_BROWSER_HOST}" \
        -H "X-Forwarded-Host: ${OVIS_BROWSER_HOST}" -H "X-Ingress-Path: ${OVIS_INGRESS}" -d '{"token":"wrong"}' "http://127.0.0.1:8099/services/api/auth")"
    assert_eq "a wrong token is refused" "${code}" "401"
    code="$(ovis_curl ovis -o /dev/null -w '%{http_code}' -X POST -H 'Content-Type: application/json' -H "Origin: http://evil.example" \
        -H "X-Forwarded-Host: ${OVIS_BROWSER_HOST}" -H "X-Ingress-Path: ${OVIS_INGRESS}" -d "{\"token\":\"${token}\"}" "http://127.0.0.1:8099/services/api/auth")"
    assert_eq "a sign-in from a foreign Origin is refused (same-origin check)" "${code}" "403"
    headers="$(ovis_curl ovis -D - -o /dev/null -X POST -H 'Content-Type: application/json' -H "Origin: http://${OVIS_BROWSER_HOST}" \
        -H "X-Forwarded-Host: ${OVIS_BROWSER_HOST}" -H "X-Ingress-Path: ${OVIS_INGRESS}" -d "{\"token\":\"${token}\"}" "http://127.0.0.1:8099/services/api/auth" | tr -d '\r')"
    assert_match "the right token signs in (the browser's host reaches Ovis through nginx)" "${headers}" '^HTTP/1.1 204'
    cookie="$(sed -nE 's/^[Ss]et-[Cc]ookie: (ovis_token=[^;]+);.*/\1/p' <<<"${headers}" | head -n 1)"
    assert_match "the session cookie is scoped to the ingress path below /services/" "${headers}" "[Ss]et-[Cc]ookie: ovis_token=[^;]+; .*Path=${OVIS_INGRESS}/services/"
    assert_ok "the session cookie is HttpOnly" grep -qiE '^set-cookie: ovis_token=.*; HttpOnly' <<<"${headers}"
    json_check "/api/health with the cookie is authenticated" \
        "$(ovis_curl ovis -H "Cookie: ${cookie}" -H "X-Ingress-Path: ${OVIS_INGRESS}" "http://127.0.0.1:8099/services/api/health")" '.auth.authenticated == true'
    code="$(ovis_curl ovis -o /dev/null -w '%{http_code}' -H "Cookie: ${cookie}" -H "X-Ingress-Path: ${OVIS_INGRESS}" "http://127.0.0.1:8099/services/api/session")"
    assert_eq "the session API answers with the cookie" "${code}" "200"
    json_check "the session lists the hc terminal main (cwd /homeassistant)" \
        "$(ovis_curl ovis -H "Cookie: ${cookie}" -H "X-Ingress-Path: ${OVIS_INGRESS}" "http://127.0.0.1:8099/services/api/session")" \
        '[.snapshot.panes[] | select(.label == "main" and .cwd == "/homeassistant")] | length == 1'

    # --- WebSocket through nginx ---------------------------------------------------------------------------------
    body="$(ovis_ws ovis "${token}")"
    if [[ "${body}" =~ ^frames=([0-9]+)$ && "${BASH_REMATCH[1]}" -gt 0 ]]; then pass "the WebSocket delivers frames through nginx (${body})"; else fail "the WebSocket did not work (${body})"; fi
    body="$(ovis_ws ovis "")"
    assert_eq "the WebSocket without the cookie is refused" "${body}" "status=401"

    # --- hc core: environment intact with Ovis running ------------------------------------------------------------
    core="$(hc_core_pid ovis)"
    assert_ok "the hc core carries the add-on marker" ca_env_has ovis "${core}" CODING_ASSISTANTS_HC_CORE=1
    if ca_environ ovis "${core}" | grep -q '^OVIS_'; then fail "the hc core environment carries an OVIS_ variable"; else pass "the hc core environment carries no OVIS_ variable (the token stays in Ovis)"; fi
    assert_ok "the hc core has the add-on tokens (HA_TOKEN)" ca_env_has ovis "${core}" HA_TOKEN=verify-ha-token
    ca_exec ovis pkill -9 -f '^/usr/local/bin/herdr-core'
    if hc_wait_core ovis "${core}"; then
        pass "the core is replaced after kill -9 while Ovis runs"
        # Ovis may have reconnected first; either way the replacement must carry the marker (the watchdog replaces a core without it).
        for i in $(seq 1 40); do
            core="$(hc_core_pid ovis)"
            [[ -n "${core}" ]] && ca_env_has ovis "${core}" CODING_ASSISTANTS_HC_CORE=1 && break
            sleep 1
        done
        assert_ok "the replacement core carries the add-on marker (no core started by Ovis survives)" \
            ca_env_has ovis "${core}" CODING_ASSISTANTS_HC_CORE=1
    else
        fail "no replacement core within 30 s after kill -9"
    fi
    assert_eq "Ovis survived the core restart (same process)" "$(ovis_pid ovis)" "${pid}"

    # --- explicit token option wins; nothing is generated ---------------------------------------------------------
    data="${SCRATCH_DIR}/ovis-opt/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}" '.ovis_token="verify-ovis-token-0123456789"'
    start_ca ovis-opt "${data}" "${opts}"
    wait_ca ovis-opt || return 0
    if ovis_wait ovis-opt; then pass "Ovis answers with an explicit ovis_token"; else fail "Ovis did not answer with an explicit ovis_token"; return 0; fi
    assert_fail "no /data/.ovis-token is generated when the option is set" ca_exec ovis-opt test -e /data/.ovis-token
    code="$(ovis_curl ovis-opt -o /dev/null -w '%{http_code}' -X POST -H 'Content-Type: application/json' -H "Origin: http://${OVIS_BROWSER_HOST}" \
        -H "X-Forwarded-Host: ${OVIS_BROWSER_HOST}" -d '{"token":"verify-ovis-token-0123456789"}' "http://127.0.0.1:8099/services/api/auth")"
    assert_eq "the configured token signs in" "${code}" "204"
    if ca_logs ovis-opt | grep -qF 'verify-ovis-token-0123456789'; then fail "the configured Ovis token appears in the container log"; else pass "the configured Ovis token is not in the container log"; fi
}

yaml_list_has() {
    awk -v key="$2" '
        $0 ~ "^" key ":" { in_list = 1; next }
        in_list && /^[^[:space:]-]/ { in_list = 0 }
        in_list { print }' "$1" | grep -qxF "  - \"$3\""
}

scenario_surface() {
    local data opts want_ver want_tui vj entry
    want_ver="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_VERSION" { print $2 }')"
    want_tui="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_TUI_VERSION" { print $2 }')"

    # The legacy Info URL now bootstraps the shared shell; version rows live in its Info component.
    assert_ok "info.html opens the Info view" grep -qF 'data-initial-view="info"' "${ADDON_DIR}/info.html"
    # JavaScript template syntax is matched literally.
    # shellcheck disable=SC2016
    for entry in '["claude", "Claude Code"]' '["hc", "hc"]' '["hc_tui", "hc-tui"]' 'id=${`v-${key}`}'; do
        assert_ok "Info component contains ${entry}" grep -qF -- "${entry}" "${ADDON_DIR}/app/web/static/app.mjs"
    done
    for entry in '.local/state/herdr-core/*/*.log' '.local/state/herdr-core/*/*.lock' \
        '.local/state/herdr-core/*/screens/*' '.local/share/claude/*'; do
        assert_ok "backup_exclude contains ${entry}" yaml_list_has "${ADDON_DIR}/config.yaml" backup_exclude "${entry}"
    done
    # shellcheck disable=SC2016
    assert_ok "TOOLS.md mentions hc and hc-tui" grep -qE '^- `hc` ' "${ADDON_DIR}/TOOLS.md"
    if entry="$(legacy_multiplexer_sweep "${ADDON_DIR}/Dockerfile" "${ADDON_DIR}/nginx.conf" "${ADDON_DIR}/run.sh" \
        "${ADDON_DIR}/TOOLS.md" "${ADDON_DIR}/info.html")"; then
        pass "no mention of the previous multiplexer in Dockerfile, nginx.conf, run.sh, TOOLS.md, info.html"
    else
        fail "leftover of the previous multiplexer: ${entry}"
    fi

    # Runtime: versions.json and MOTD of a real container.
    data="${SCRATCH_DIR}/surface/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}"
    start_ca surface "${data}" "${opts}"
    wait_ca surface || return 0
    vj="$(ca_exec surface curl -fsS http://127.0.0.1:8099/versions.json)"
    json_check "versions.json has a non-empty claude field" "${vj}" '(.claude | length) > 0'
    json_check "versions.json hc field equals the build.yaml pin (${want_ver})" "${vj}" ".hc == \"${want_ver}\""
    json_check "versions.json hc_tui field equals the build.yaml pin (${want_tui})" "${vj}" ".hc_tui == \"${want_tui}\""
    assert_ok "/etc/motd shows the hc and hc-tui versions" \
        ca_exec surface grep -q "hc ${want_ver}  |  hc-tui ${want_tui}" /etc/motd
}

# =============================================================================
# Scenario docs (static: no container, no image)
# =============================================================================
# markdown_without_section FILE HEADING -- FILE without the level-2 section that starts at the exact line HEADING (up to
# the next `## ` heading)
markdown_without_section() {
    awk -v heading="$2" '/^## / { skip = ($0 == heading) } !skip' "$1"
}

# readme_entry FILE TITLE -- the lines of the `### [TITLE]` entry of the root README (up to the next `##` heading)
readme_entry() {
    awk -v title="$2" '
        index($0, "### [" title "]") == 1 { on = 1; next }
        on && /^##/ { exit }
        on' "$1"
}

scenario_docs() {
    local docs="${ADDON_DIR}/DOCS.md" tmp="${SCRATCH_DIR}/docs" item name sha key value migration="## Migrating from tmux"
    mkdir -p "${tmp}"

    # Headings of every user-facing part of the phase, and the three option sections.
    # shellcheck disable=SC2016
    for item in '## Claude Code' '## herdr-core and hc-tui' '## Web UI' "${migration}" \
        '### `claude_code_oauth_token`' '### `anthropic_api_key`'; do
        assert_ok "DOCS.md has the heading ${item}" grep -qxF -- "${item}" "${docs}"
    done

    # The exact commands, variables and paths the documentation promises.
    for item in 'hc server stop' 'HC_SOCKET' 'HC_TERMINAL_ID' 'HC_VERSION' 'HC_TUI_VERSION' 'Ovis' \
        'CODING_ASSISTANTS_NO_ATTACH' 'bash --noprofile' 'claude update' \
        '/data/.local/share/claude/versions' 'claude mcp remove' \
        'CLAUDE_CODE_OAUTH_TOKEN' 'ANTHROPIC_API_KEY' 'coding-assistants:begin'; do
        assert_ok "DOCS.md mentions ${item}" grep -qF -- "${item}" "${docs}"
    done

    # Option names match the shipped schema.
    for item in claude_code_oauth_token anthropic_api_key; do
        assert_ok "config.yaml schema declares ${item}" grep -qE "^  ${item}: password\?$" "${ADDON_DIR}/config.yaml"
    done

    # The removed herdr plugins and web service are gone from the image build, the options and the nginx config.
    for item in 'herdr-plugins' 'herdr-web-service' 'HERDR_.*_REF'; do
        assert_fail "Dockerfile and build.yaml no longer carry ${item}" grep -qE -- "${item}" "${ADDON_DIR}/Dockerfile" "${ADDON_DIR}/build.yaml"
    done
    assert_fail "config.yaml no longer declares herdr_web_password" grep -q 'herdr_web_password' "${ADDON_DIR}/config.yaml"
    assert_ok "config.yaml declares ovis_token" grep -qE '^  ovis_token: password\?$' "${ADDON_DIR}/config.yaml"
    assert_ok "nginx.conf routes /services/ to Ovis on 127.0.0.1:7317 (prefix stripped)" \
        grep -qF 'proxy_pass http://127.0.0.1:7317/;' "${ADDON_DIR}/nginx.conf"
    # shellcheck disable=SC2016
    assert_ok "nginx.conf passes the ingress path below /services" \
        grep -qF 'proxy_set_header X-Ingress-Path "$http_x_ingress_path/services";' "${ADDON_DIR}/nginx.conf"
    assert_ok "the Dockerfile pins Ovis by a full commit" grep -qE '^ARG OVIS_REF=[0-9a-f]{40}$' "${ADDON_DIR}/Dockerfile"
    assert_fail "the subpath patch is deleted" test -e "${ADDON_DIR}/patches/herdr-web-service-subpath.patch"

    # No mention of the previous multiplexer outside the migration section (CHANGELOG history is excluded on purpose).
    markdown_without_section "${docs}" "${migration}" >"${tmp}/DOCS.md"
    readme_entry "${REPO_ROOT}/README.md" "Coding Assistants" >"${tmp}/root-readme-entry.md"
    assert_ok "the root README has a Coding Assistants entry" test -s "${tmp}/root-readme-entry.md"
    if item="$(legacy_multiplexer_sweep "${tmp}/DOCS.md" "${ADDON_DIR}/README.md" "${tmp}/root-readme-entry.md" \
        "${ADDON_DIR}/TOOLS.md")"; then
        pass "no mention of the previous multiplexer in DOCS.md (outside the migration section), README.md, the root README entry, TOOLS.md"
    else
        fail "leftover of the previous multiplexer: ${item}"
    fi

    # Negative controls: the sweep sees a mention outside the migration section and ignores one inside it.
    printf '# T\n\n## Intro\n\nUse tmux here.\n\n%s\n\nFrom tmux.\n' "${migration}" >"${tmp}/fixture-outside.md"
    printf '# T\n\n## Intro\n\nNothing.\n\n%s\n\nFrom tmux.\n\n## After\n\nDone.\n' "${migration}" >"${tmp}/fixture-inside.md"
    markdown_without_section "${tmp}/fixture-outside.md" "${migration}" >"${tmp}/stripped-outside.md"
    markdown_without_section "${tmp}/fixture-inside.md" "${migration}" >"${tmp}/stripped-inside.md"
    if legacy_multiplexer_sweep "${tmp}/stripped-outside.md" >/dev/null; then
        fail "negative control: a mention outside the migration section was not found"
    else
        pass "negative control: a mention outside the migration section is found"
    fi
    if legacy_multiplexer_sweep "${tmp}/stripped-inside.md" >/dev/null; then
        pass "negative control: a mention inside the migration section is allowed"
    else
        fail "negative control: a mention inside the migration section was reported"
    fi
}

# =============================================================================
# Scenarios tools-boot and tools-update (runtime updates of Codex, hc-tui and hc: tool-update)
# =============================================================================
TOOLS_STORE="/data/.local/share/coding-assistants-tools"
TOOLS_REL_DIR="${SCRATCH_DIR}/tools-rel"
TOOLS_REL_PY="${SCRATCH_DIR}/tools_release_stub.py"
TOOLS_REL_HOST=""

# A stand-in for github.com and releases.herdr.dev: static files below TOOLS_REL_DIR, plus the `releases/latest`
# redirect (target tag in <repo>/LATEST) and an empty page for `releases/tag/<tag>`.
cat >"${TOOLS_REL_PY}" <<'PYEOF'
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = sys.argv[1]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def special(self):
        path = self.path.split("?", 1)[0]
        if path.endswith("/releases/latest"):
            repo = path[: -len("/releases/latest")]
            with open(ROOT + repo + "/LATEST") as handle:
                tag = handle.read().strip()
            self.send_response(302)
            self.send_header("Location", repo + "/releases/tag/" + tag)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return True
        if "/releases/tag/" in path or path == "/ready":
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return True
        return False

    def do_GET(self):
        if not self.special():
            super().do_GET()

    def do_HEAD(self):
        if not self.special():
            super().do_HEAD()


ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
PYEOF

# tools_release_stub_up NAME -- the release stub as a sidecar on the private network; sets TOOLS_REL_HOST
tools_release_stub_up() {
    local cname i
    cname="$(ca_cname "$1")-rel"
    mkdir -p "${TOOLS_REL_DIR}"
    CONTAINERS+=("${cname}")
    docker run -d --name "${cname}" --network "${NET_NAME}" --entrypoint python3 \
        -v "${TOOLS_REL_PY}:/stub.py:ro" -v "${TOOLS_REL_DIR}:/srv:ro" "${IMAGE_NAME}" /stub.py /srv >/dev/null
    TOOLS_REL_HOST="http://${cname}:8000"
    for i in $(seq 1 30); do
        ca_exec "$1" curl -fsS -o /dev/null "${TOOLS_REL_HOST}/ready" 2>/dev/null && return 0
        sleep 1
    done
    fail "the release stub did not come up"
    return 1
}

# rel_asset_row VERSION ASSET DIGEST -- one asset of GitHub's expanded_assets list (the digest follows the link)
rel_asset_row() {
    printf '<a href="/openai/codex/releases/download/rust-v%s/%s" rel="nofollow"><span>%s</span></a>\n' "$1" "$2" "$2"
    [[ -z "$3" ]] || printf '<span class="Truncate-text">sha256:%s</span>\n' "$3"
}

# rel_codex VERSION [good|bad|none] -- a fake Codex package release (scripts that report VERSION). bad = the page lists a
# wrong digest, none = the page lists no digest for the asset (decoy assets with digests surround it either way)
rel_codex() {
    local ver="$1" mode="${2:-good}" work="${SCRATCH_DIR}/tools-work/codex-$1" asset=codex-package-x86_64-unknown-linux-musl
    local dl="${TOOLS_REL_DIR}/openai/codex/releases/download/rust-v$1" digest n
    rm -rf "${work}" "${dl}"
    mkdir -p "${work}/bin" "${work}/codex-resources" "${work}/codex-path" "${dl}" \
        "${TOOLS_REL_DIR}/openai/codex/releases/expanded_assets"
    for n in codex codex-code-mode-host codex-exec-server; do
        printf '#!/bin/sh\necho "codex-cli %s"\n' "${ver}" >"${work}/bin/${n}"
    done
    printf '#!/bin/sh\necho "bubblewrap fake"\n' >"${work}/codex-resources/bwrap"
    printf '#!/bin/sh\necho rg\n' >"${work}/codex-path/rg"
    chmod +x "${work}"/bin/* "${work}/codex-resources/bwrap" "${work}/codex-path/rg"
    printf '{"layoutVersion":1,"version":"%s","target":"x86_64-unknown-linux-musl","entrypoint":"bin/codex"}\n' "${ver}" \
        >"${work}/codex-package.json"
    tar czf "${dl}/${asset}.tar.gz" -C "${work}" .
    digest="$(sha256sum "${dl}/${asset}.tar.gz" | cut -d' ' -f1)"
    case "${mode}" in
        bad) digest="$(printf 'not the package' | sha256sum | cut -d' ' -f1)" ;;
        none) digest="" ;;
    esac
    {
        rel_asset_row "${ver}" "codex-app-server-package-x86_64-unknown-linux-musl.tar.gz" \
            "$(printf 'decoy-1' | sha256sum | cut -d' ' -f1)"
        rel_asset_row "${ver}" "${asset}.tar.gz" "${digest}"
        rel_asset_row "${ver}" "codex-package-x86_64-unknown-linux-musl.tar.zst" \
            "$(printf 'decoy-2' | sha256sum | cut -d' ' -f1)"
    } >"${TOOLS_REL_DIR}/openai/codex/releases/expanded_assets/rust-v${ver}"
    printf 'rust-v%s\n' "${ver}" >"${TOOLS_REL_DIR}/openai/codex/LATEST"
}

# rel_hctui VERSION [good|bad|none] -- a fake hc-tui release (a script that reports VERSION) with sha256sums.txt
rel_hctui() {
    local ver="$1" mode="${2:-good}" work="${SCRATCH_DIR}/tools-work/hc-tui-$1" asset="hc-tui-$1-x86_64-unknown-linux-musl.tar.gz"
    local dl="${TOOLS_REL_DIR}/followcat/hc-tui/releases/download/v$1" sum decoy
    rm -rf "${work}" "${dl}"
    mkdir -p "${work}" "${dl}"
    printf '#!/bin/sh\necho "hc-tui %s"\n' "${ver}" >"${work}/hc-tui"
    chmod +x "${work}/hc-tui"
    tar czf "${dl}/${asset}" -C "${work}" hc-tui
    sum="$(sha256sum "${dl}/${asset}" | cut -d' ' -f1)"
    decoy="$(printf 'decoy' | sha256sum | cut -d' ' -f1)"
    {
        printf '%s  hc-tui-%s-aarch64-unknown-linux-musl.tar.gz\n' "${decoy}" "${ver}"
        case "${mode}" in
            good) printf '%s  %s\n' "${sum}" "${asset}" ;;
            bad) printf '%s  %s\n' "${decoy}" "${asset}" ;;
        esac
        printf '%s  hc-tui-%s-x86_64-apple-darwin.tar.gz\n' "${decoy}" "${ver}"
    } >"${dl}/sha256sums.txt"
    printf 'v%s\n' "${ver}" >"${TOOLS_REL_DIR}/followcat/hc-tui/LATEST"
}

# rel_hc VERSION [GENERATION] -- an hc release served like releases.herdr.dev. The binary is the image's own hc with its
# version string patched (same length), so hc update really swaps a working core. Needs TOOLS_HC_BASE (image's herdr-core).
rel_hc() {
    local ver="$1" gen="${2:-1}" work="${SCRATCH_DIR}/tools-work/hc-$1" want sha
    want="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_VERSION" { print $2 }')"
    rm -rf "${work}"
    mkdir -p "${work}" "${TOOLS_REL_DIR}/core/${ver}"
    LC_ALL=C sed "s/${want//./\\.}/${ver}/g" "${TOOLS_HC_BASE}" >"${work}/herdr-core"
    chmod +x "${work}/herdr-core"
    printf 'licence\n' >"${work}/LICENSE"
    printf 'notices\n' >"${work}/THIRD-PARTY-NOTICES"
    tar czf "${TOOLS_REL_DIR}/core/${ver}/herdr-core-linux-x86_64.tar.gz" -C "${work}" herdr-core LICENSE THIRD-PARTY-NOTICES
    sha="$(sha256sum "${TOOLS_REL_DIR}/core/${ver}/herdr-core-linux-x86_64.tar.gz" | cut -d' ' -f1)"
    printf '{"version":"%s","generation":%s,"notes":"fixture","targets":{"linux-x86_64":{"url":"%s/core/%s/herdr-core-linux-x86_64.tar.gz","sha256":"%s"}}}\n' \
        "${ver}" "${gen}" "${TOOLS_REL_HOST}" "${ver}" "${sha}" >"${TOOLS_REL_DIR}/core/latest.json"
}

# tools_hc_base -- the image's own herdr-core, copied out of a throw-away container
TOOLS_HC_BASE=""
tools_hc_base() {
    local tmpc="ca-verify-${STAMP}-hcbase"
    mkdir -p "${SCRATCH_DIR}/tools-work"
    TOOLS_HC_BASE="${SCRATCH_DIR}/tools-work/herdr-core-image"
    CONTAINERS+=("${tmpc}")
    docker create --name "${tmpc}" --entrypoint true "${IMAGE_NAME}" >/dev/null &&
        docker cp "${tmpc}:/usr/local/bin/herdr-core" "${TOOLS_HC_BASE}" >/dev/null &&
        docker rm -f "${tmpc}" >/dev/null 2>&1
    [[ -s "${TOOLS_HC_BASE}" ]]
}

# tu NAME ARGS... -- tool-update inside the container, pointed at the release stub; output (stdout+stderr) is printed
tu() {
    docker exec -e "CA_TOOLS_GITHUB=${TOOLS_REL_HOST}" -e "HERDR_RELEASES_URL=${TOOLS_REL_HOST}" "$(ca_cname "$1")" \
        tool-update "${@:2}" 2>&1
}
# tu_rc NAME ARGS... -- the exit code of tu
tu_rc() {
    docker exec -e "CA_TOOLS_GITHUB=${TOOLS_REL_HOST}" -e "HERDR_RELEASES_URL=${TOOLS_REL_HOST}" "$(ca_cname "$1")" \
        tool-update "${@:2}" >/dev/null 2>&1
    echo $?
}

# tools_real NAME TOOL -- the resolved path of TOOL as plain `command -v` finds it in the container's default PATH
# shellcheck disable=SC2016
tools_real() { ca_exec "$1" sh -c 'readlink -f "$(command -v "$1")"' sh "$2"; }
# tools_store_ptr NAME TOOL FILE -- content of STORE/<tool>/<file> (empty when absent)
tools_store_ptr() { ca_exec "$1" cat "${TOOLS_STORE}/$2/$3" 2>/dev/null || true; }
# tools_store_dirs NAME TOOL -- version directories of the store, sorted, space separated
tools_store_dirs() {
    # shellcheck disable=SC2016
    ca_exec "$1" sh -c 'cd "$1" 2>/dev/null && for d in */; do [ -d "${d%/}" ] && [ ! -L "${d%/}" ] && printf "%s " "${d%/}"; done; true' sh \
        "${TOOLS_STORE}/$2" | tr ' ' '\n' | sort -V | tr '\n' ' ' | sed 's/ $//'
}

# tools_ssh_up NAME -- key-based root login on the container's sshd (the same trick as in hc-attach)
tools_ssh_up() {
    ca_exec "$1" chown root:root /data
    ca_exec "$1" sh -c 'rm -f /tmp/verify-ssh-key /tmp/verify-ssh-key.pub \
        && ssh-keygen -q -t ed25519 -N "" -f /tmp/verify-ssh-key \
        && cat /tmp/verify-ssh-key.pub >> /root/.ssh/authorized_keys'
}

# tools_path_matrix NAME LABEL CODEX_REAL -- codex, hc and hc-tui resolve to the SAME file in every way a process can
# be started: ssh command, ssh -tt command, login bash/fish, ttyd's and run.sh's environment, an hc terminal (the
# core's environment), Ovis' hc binary.
tools_path_matrix() {
    local name="$1" label="$2" codex_real="$3" cname probe ctx ctx_pids out pid want_hc want_tui
    cname="$(ca_cname "${name}")"
    want_hc="/usr/local/bin/herdr-core"
    want_tui="/usr/local/bin/hc-tui"
    local ssh_opts=(-p 2222 -i /tmp/verify-ssh-key -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null
        -o LogLevel=ERROR)
    # shellcheck disable=SC2016
    probe='for t in codex hc hc-tui; do printf "%s=%s;" "$t" "$(readlink -f "$(command -v "$t")")"; done'
    local want="codex=${codex_real};hc=${want_hc};hc-tui=${want_tui};"

    out="$(ca_exec "${name}" ssh "${ssh_opts[@]}" root@127.0.0.1 "${probe}" 2>&1)"
    assert_eq "${label}: ssh command resolves codex, hc and hc-tui" "${out}" "${want}"
    out="$(probe_text "$(ca_pty_probe "${cname}" 4 1 ssh -tt "${ssh_opts[@]}" root@127.0.0.1 "${probe}")")"
    assert_match "${label}: ssh -tt command resolves codex, hc and hc-tui" "${out}" "${want//\./\\.}"
    out="$(ca_exec "${name}" bash -lc "${probe}" 2>&1)"
    assert_eq "${label}: login bash resolves codex, hc and hc-tui" "${out}" "${want}"
    # shellcheck disable=SC2016
    out="$(ca_exec "${name}" fish -lc 'for t in codex hc hc-tui; printf "%s=%s;" $t (readlink -f (command -v $t)); end' 2>&1 | tr -d '\r')"
    assert_eq "${label}: login fish resolves codex, hc and hc-tui" "${out}" "${want}"
    # The environment of the processes run.sh starts (ttyd for the web terminal, Ovis' bun) carries the PATH they hand on.
    pid="$(ca_pid "${name}" ttyd)"
    ctx_pids=("ttyd:${pid}" "ovis:$(ca_exec "${name}" pgrep -f '^bun --no-env-file server/index.ts' 2>/dev/null | head -n 1)")
    for ctx in "${ctx_pids[@]}"; do
        pid="${ctx#*:}"
        if [[ -z "${pid}" ]]; then
            fail "${label}: no ${ctx%%:*} process found"
            continue
        fi
        # shellcheck disable=SC2016
        out="$(ca_exec "${name}" sh -c 'env -i PATH="$(tr "\0" "\n" < /proc/$1/environ | sed -n "s/^PATH=//p")" sh -c "$2"' \
            sh "${pid}" "${probe}" 2>&1)"
        assert_eq "${label}: the PATH of the ${ctx%%:*} process resolves codex, hc and hc-tui" "${out}" "${want}"
    done
    out="$(ca_hc "${name}" run --no-parent --json sh -c "${probe}" 2>&1 | jq -r '.output' | tr -d '\r' | tail -n 1)"
    assert_eq "${label}: a terminal of the hc core resolves codex, hc and hc-tui" "${out}" "${want}"
    pid="$(ca_exec "${name}" pgrep -f '^bun --no-env-file server/index.ts' 2>/dev/null | head -n 1)"
    if [[ -n "${pid}" ]]; then
        out="$(ca_environ "${name}" "${pid}" | sed -n 's/^OVIS_HC_BIN=//p')"
        assert_eq "${label}: Ovis' OVIS_HC_BIN is the hc launcher" "${out}" "/usr/local/bin/hc"
        assert_eq "${label}: that launcher is the real herdr-core" "$(ca_exec "${name}" readlink -f "${out}")" "${want_hc}"
    else
        fail "${label}: no Ovis process found"
    fi
}

# tools_fab_fake NAME TOOL VERSION -- a persisted fake version (scripts that report VERSION) with its store pointer
tools_fab_fake() {
    # shellcheck disable=SC2016
    ca_exec "$1" bash -c '
        set -e
        store="$1"; tool="$2"; ver="$3"
        d="${store}/${tool}/${ver}"
        mkdir -p "${d}"
        case "${tool}" in
            codex)
                mkdir -p "${d}/bin" "${d}/codex-resources" "${d}/codex-path"
                for n in codex codex-code-mode-host codex-exec-server; do
                    printf "#!/bin/sh\necho \"codex-cli %s\"\n" "${ver}" > "${d}/bin/${n}"; chmod +x "${d}/bin/${n}"
                done
                printf "{\"version\":\"%s\"}\n" "${ver}" > "${d}/codex-package.json"
                ;;
            hc-tui)
                printf "#!/bin/sh\necho \"hc-tui %s\"\n" "${ver}" > "${d}/hc-tui"; chmod +x "${d}/hc-tui"
                ;;
        esac
        echo "${ver}" > "${store}/${tool}/current"
    ' bash "${TOOLS_STORE}" "$2" "$3"
}

scenario_tools_boot() {
    local data opts want_cx want_tui want_hc out
    data="${SCRATCH_DIR}/tools-boot/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}"
    want_cx="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "CODEX_VERSION" { print $2 }')"
    want_tui="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_TUI_VERSION" { print $2 }')"
    want_hc="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_VERSION" { print $2 }')"
    if ! tools_hc_base; then
        fail "could not copy herdr-core out of the image"
        return 0
    fi
    TOOLS_REL_HOST="http://unused"
    rel_hc "0.1.99"

    # --- fresh volume: the image's versions are active ------------------------------------------------------
    start_ca tools-boot "${data}" "${opts}"
    wait_ca tools-boot || return 0
    tools_ssh_up tools-boot
    assert_match "tool-update --boot logs the image versions" "$(ca_logs tools-boot)" "codex ${want_cx//./\\.} from the image is active"
    assert_eq "codex is the image's version" "$(ca_exec tools-boot codex --version | awk '{print $NF}')" "${want_cx}"
    assert_eq "hc-tui is the image's version" "$(ca_exec tools-boot hc-tui --version | awk '{print $NF}')" "${want_tui}"
    assert_eq "hc is the image's version" "$(ca_exec tools-boot hc --version | cut -d' ' -f2)" "${want_hc}"
    assert_eq "the codex launcher points through the store's active link" \
        "$(ca_exec tools-boot readlink /usr/local/bin/codex)" "${TOOLS_STORE}/codex/active/bin/codex"
    assert_eq "the active link points to the image's package" "$(ca_exec tools-boot readlink "${TOOLS_STORE}/codex/active")" "/opt/codex"
    assert_fail "hc stays a regular file at its image path (hc update writes through symlinks)" \
        ca_exec tools-boot test -L /usr/local/bin/herdr-core
    assert_fail "hc-tui stays a regular file at its image path" ca_exec tools-boot test -L /usr/local/bin/hc-tui
    assert_eq "the store records the codex seed" "$(tools_store_ptr tools-boot codex current)" "${want_cx}"
    assert_eq "the store records the hc seed" "$(tools_store_ptr tools-boot hc seed)" "${want_hc}"
    assert_eq "the store records the hc-tui seed" "$(tools_store_ptr tools-boot hc-tui seed)" "${want_tui}"
    tools_path_matrix tools-boot "image versions" "/opt/codex/bin/codex"

    # --- persisted versions NEWER than the image survive the next start ---------------------------------------------
    tools_fab_fake tools-boot codex 99.0.0
    tools_fab_fake tools-boot hc-tui 99.0.0
    ca_exec tools-boot mkdir -p "${TOOLS_STORE}/hc/0.1.99"
    docker cp "${SCRATCH_DIR}/tools-work/hc-0.1.99/herdr-core" "$(ca_cname tools-boot):${TOOLS_STORE}/hc/0.1.99/herdr-core"
    ca_exec tools-boot sh -c "chmod +x ${TOOLS_STORE}/hc/0.1.99/herdr-core && echo 0.1.99 > ${TOOLS_STORE}/hc/current"
    restart_ca tools-boot
    wait_ca tools-boot || return 0
    tools_ssh_up tools-boot
    out="$(ca_logs tools-boot)"
    assert_match "the log says the persisted codex is newer and stays" "${out}" 'codex 99\.0\.0 \(persisted\) is newer than the image'
    assert_match "the log says the persisted hc-tui is newer and stays" "${out}" 'hc-tui 99\.0\.0 \(persisted\) is newer than the image'
    assert_match "the log says the persisted hc is newer and stays" "${out}" 'hc 0\.1\.99 \(persisted\) is newer than the image'
    assert_eq "codex is the persisted version" "$(ca_exec tools-boot codex --version)" "codex-cli 99.0.0"
    assert_eq "hc-tui is the persisted version" "$(ca_exec tools-boot hc-tui --version)" "hc-tui 99.0.0"
    assert_eq "hc is the persisted version" "$(ca_exec tools-boot hc --version | cut -d' ' -f2)" "0.1.99"
    assert_ok "the hc core runs on the persisted hc" hc_core_up tools-boot
    # shellcheck disable=SC2016
    assert_eq "the core's command line still matches the watchdog's pattern" \
        "$(ca_exec tools-boot sh -c 'tr "\0" " " < /proc/$(pgrep -f "^/usr/local/bin/herdr-core serve" | head -n 1)/cmdline')" \
        "/usr/local/bin/herdr-core serve "
    assert_eq "versions.json carries the persisted codex" \
        "$(ca_exec tools-boot curl -fsS http://127.0.0.1:8099/versions.json | jq -r '.codex')" "99.0.0"
    assert_eq "versions.json carries the persisted hc" \
        "$(ca_exec tools-boot curl -fsS http://127.0.0.1:8099/versions.json | jq -r '.hc')" "0.1.99"
    assert_ok "the MOTD shows the persisted versions" \
        ca_exec tools-boot grep -q "hc 0.1.99  |  hc-tui 99.0.0  |  codex 99.0.0" /etc/motd
    tools_path_matrix tools-boot "persisted versions" "${TOOLS_STORE}/codex/99.0.0/bin/codex"
    # The same /data with an hc watchdog that has had time to look at the core: it was not replaced.
    out="$(hc_core_pid tools-boot)"
    sleep 16
    assert_eq "the watchdog left the core on the persisted hc alone" "$(hc_core_pid tools-boot)" "${out}"

    # --- persisted versions OLDER than the image (or pointing nowhere) never win -------------------------------------
    tools_fab_fake tools-boot codex 0.0.1
    tools_fab_fake tools-boot hc-tui 0.0.1
    ca_exec tools-boot sh -c "echo 0.0.5 > ${TOOLS_STORE}/hc/current"
    restart_ca tools-boot
    wait_ca tools-boot || return 0
    tools_ssh_up tools-boot
    assert_eq "codex is the image's version again (never a downgrade)" \
        "$(ca_exec tools-boot codex --version | awk '{print $NF}')" "${want_cx}"
    assert_eq "hc-tui is the image's version again" "$(ca_exec tools-boot hc-tui --version | awk '{print $NF}')" "${want_tui}"
    assert_eq "hc is the image's version again (dangling pointer ignored)" \
        "$(ca_exec tools-boot hc --version | cut -d' ' -f2)" "${want_hc}"
    assert_eq "codex current follows the image" "$(tools_store_ptr tools-boot codex current)" "${want_cx}"
    assert_eq "the older persisted codex is kept as previous (rollback target)" \
        "$(tools_store_ptr tools-boot codex previous)" "0.0.1"
    assert_eq "stale store versions are pruned (codex: current is the seed, previous 0.0.1)" \
        "$(tools_store_dirs tools-boot codex)" "0.0.1"
    assert_eq "hc has no previous when the old pointer led nowhere" "$(tools_store_ptr tools-boot hc previous)" ""
    tools_path_matrix tools-boot "seed after an older persisted version" "/opt/codex/bin/codex"

    # --- the same version persisted and in the image: the image is used ---------------------------------------------
    ca_exec tools-boot sh -c "echo ${want_cx} > ${TOOLS_STORE}/codex/current"
    assert_ok "tool-update --boot with equal versions succeeds" ca_exec tools-boot tool-update --boot
    assert_eq "equal versions: the launcher still reaches the image's package" "$(tools_real tools-boot codex)" "/opt/codex/bin/codex"
}

scenario_tools_update() {
    local data opts want_cx want_tui want_hc out before tui_sha pid1 pid2 sleep1 sleep2 expected i marker warn_before
    data="${SCRATCH_DIR}/tools-update/data"
    mkdir -p "${data}"
    opts="${data}/options.json"
    write_options "${opts}"
    want_cx="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "CODEX_VERSION" { print $2 }')"
    want_tui="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_TUI_VERSION" { print $2 }')"
    want_hc="$(build_yaml_args "${ADDON_DIR}/build.yaml" | awk -F'\t' '$1 == "HC_VERSION" { print $2 }')"
    start_ca tools-up "${data}" "${opts}"
    wait_ca tools-up || return 0
    if ! tools_hc_base || ! tools_release_stub_up tools-up; then
        fail "could not prepare the release stub"
        return 0
    fi
    rel_codex "9.9.9"
    rel_hctui "9.9.9"
    rel_hc "0.1.88"

    # --- --check changes nothing ------------------------------------------------------------------------------------
    before="$(ca_exec tools-up sha256sum /usr/local/bin/hc-tui /usr/local/bin/herdr-core | tr '\n' ' ')"
    tui_sha="$(ca_exec tools-up sha256sum /usr/local/bin/hc-tui | cut -d' ' -f1)"
    out="$(tu tools-up --check)"
    assert_match "--check: codex has an update available" "${out}" "codex +${want_cx//./\\.} +${want_cx//./\\.} +9\.9\.9 +update available"
    assert_match "--check: hc-tui has an update available" "${out}" "hc-tui +${want_tui//./\\.} +${want_tui//./\\.} +9\.9\.9 +update available"
    assert_match "--check: hc has an update available" "${out}" "hc +${want_hc//./\\.} +${want_hc//./\\.} +0\.1\.88 +update available"
    assert_eq "--check changed no file" "$(ca_exec tools-up sha256sum /usr/local/bin/hc-tui /usr/local/bin/herdr-core | tr '\n' ' ')" "${before}"
    assert_eq "--check created no version directory" "$(tools_store_dirs tools-up codex)$(tools_store_dirs tools-up hc-tui)" ""
    out="$(docker exec -e CA_TOOLS_GITHUB=http://127.0.0.1:9 -e HERDR_RELEASES_URL=http://127.0.0.1:9 "$(ca_cname tools-up)" tool-update --check 2>&1)"
    assert_match "--check: an unreachable release host is reported, not fatal" "${out}" 'latest version not reachable'

    # --- a wrong or missing checksum aborts and leaves the install untouched ---------------------------------------
    rel_codex "9.9.9" bad
    out="$(tu tools-up codex)"
    assert_match "codex: a wrong digest is refused" "${out}" 'SHA256 mismatch, nothing changed'
    assert_eq "codex: the install is unchanged after the wrong digest" "$(tools_real tools-up codex)" "/opt/codex/bin/codex"
    rel_codex "9.9.9" none
    out="$(tu tools-up codex)"
    assert_match "codex: a release page without a digest is refused" "${out}" 'no SHA256 listed .* not installing'
    assert_eq "codex: still the image's version" "$(ca_exec tools-up codex --version | awk '{print $NF}')" "${want_cx}"
    rel_hctui "9.9.9" bad
    out="$(tu tools-up hc-tui)"
    assert_match "hc-tui: a wrong checksum is refused" "${out}" 'SHA256 mismatch, nothing changed'
    rel_hctui "9.9.9" none
    out="$(tu tools-up hc-tui)"
    assert_match "hc-tui: a missing checksum line is refused" "${out}" 'no SHA256 listed .* not installing'
    assert_eq "hc-tui: the binary is unchanged" "$(ca_exec tools-up sha256sum /usr/local/bin/hc-tui | cut -d' ' -f1)" "${tui_sha}"
    assert_eq "failed installs leave no staging or version directory behind" \
        "$(ca_exec tools-up sh -c "ls -A ${TOOLS_STORE}/codex ${TOOLS_STORE}/hc-tui | grep -c -E '^\\.staging|^9\\.9\\.9' || true")" "0"

    # --- the right checksum installs ----------------------------------------------------------------------------------
    rel_codex "9.9.9"
    out="$(tu tools-up codex)"
    assert_match "codex: the update is reported active" "${out}" 'codex 9\.9\.9 is active'
    assert_eq "codex --version is the new version" "$(ca_exec tools-up codex --version)" "codex-cli 9.9.9"
    # shellcheck disable=SC2016
    assert_eq "all three codex launchers reach the new package" \
        "$(ca_exec tools-up sh -c 'for n in codex codex-code-mode-host codex-exec-server; do readlink -f "/usr/local/bin/$n"; done' | tr '\n' ' ')" \
        "${TOOLS_STORE}/codex/9.9.9/bin/codex ${TOOLS_STORE}/codex/9.9.9/bin/codex-code-mode-host ${TOOLS_STORE}/codex/9.9.9/bin/codex-exec-server "
    assert_eq "codex: current and previous are recorded" \
        "$(tools_store_ptr tools-up codex current) $(tools_store_ptr tools-up codex previous)" "9.9.9 ${want_cx}"
    assert_eq "versions.json carries the new codex" \
        "$(ca_exec tools-up curl -fsS http://127.0.0.1:8099/versions.json | jq -r '.codex')" "9.9.9"
    assert_ok "the MOTD shows the new codex" ca_exec tools-up grep -q '|  codex 9.9.9' /etc/motd
    rel_hctui "9.9.9"
    out="$(tu tools-up hc-tui)"
    assert_match "hc-tui: the update is reported active" "${out}" 'hc-tui 9\.9\.9 is active'
    assert_eq "hc-tui --version is the new version" "$(ca_exec tools-up hc-tui --version)" "hc-tui 9.9.9"
    assert_fail "hc-tui is still a regular file" ca_exec tools-up test -L /usr/local/bin/hc-tui
    assert_eq "hc-tui: the image's binary was saved before it was replaced (rollback target)" \
        "$(tools_store_dirs tools-up hc-tui)" "${want_tui} 9.9.9"
    out="$(tu tools-up --check)"
    assert_match "--check: everything installed is up to date, codex and hc-tui" "${out}" "codex +9\.9\.9 .* +9\.9\.9 +up to date"
    assert_match "--check shows the version of the image next to the installed one" "${out}" "hc-tui +9\.9\.9 +${want_tui//./\\.} "

    # --- rollback -----------------------------------------------------------------------------------------------------
    out="$(tu tools-up --rollback codex)"
    assert_match "codex rollback reports the switch" "${out}" "codex rolled back: 9\.9\.9 -> ${want_cx//./\\.}"
    assert_eq "codex is the image's version after the rollback" "$(tools_real tools-up codex)" "/opt/codex/bin/codex"
    tu tools-up --rollback codex >/dev/null
    assert_eq "a second rollback goes forward again" "$(ca_exec tools-up codex --version)" "codex-cli 9.9.9"
    tu tools-up --rollback hc-tui >/dev/null
    assert_eq "hc-tui rolls back to the saved image binary" "$(ca_exec tools-up hc-tui --version | awk '{print $NF}')" "${want_tui}"
    tu tools-up --rollback hc-tui >/dev/null
    assert_eq "hc-tui rolls forward again" "$(ca_exec tools-up hc-tui --version)" "hc-tui 9.9.9"
    assert_eq "rollback of hc is not offered (exit 2)" "$(tu_rc tools-up --rollback hc)" "2"
    assert_eq "rollback without a tool is refused (exit 2)" "$(tu_rc tools-up --rollback)" "2"
    assert_eq "rollback of all is refused (exit 2)" "$(tu_rc tools-up --rollback all)" "2"

    # --- never more than two versions, never a downgrade -----------------------------------------------------------
    rel_codex "9.9.10"
    tu tools-up codex >/dev/null
    rel_codex "9.9.11"
    tu tools-up codex >/dev/null
    assert_eq "codex: only current and previous are kept" "$(tools_store_dirs tools-up codex)" "9.9.10 9.9.11"
    assert_eq "codex: current and previous after three updates" \
        "$(tools_store_ptr tools-up codex current) $(tools_store_ptr tools-up codex previous)" "9.9.11 9.9.10"
    rel_codex "9.9.1"
    out="$(tu tools-up codex)"
    assert_match "a latest release older than the installed one is not installed" "${out}" 'codex 9\.9\.11 is up to date'
    assert_eq "codex stays on the newer version" "$(ca_exec tools-up codex --version)" "codex-cli 9.9.11"

    # --- hc: the core restarts, the terminals and their programs do not ---------------------------------------------
    rel_hc "0.1.88" 2
    pid1="$(hc_core_pid tools-up)"
    out="$(tu tools-up hc)"
    assert_match "hc: a release of another protocol generation is refused" "${out}" 'protocol generation'
    assert_eq "hc: the core was not touched by the refused update" "$(hc_core_pid tools-up)" "${pid1}"
    assert_eq "hc: still the image's version" "$(ca_exec tools-up hc --version | cut -d' ' -f2)" "${want_hc}"
    rel_hc "0.1.88" 1
    ca_hc tools-up run --bg --no-parent --keep --name prog --cwd / sh -c 'sleep 4711' >/dev/null 2>&1
    sleep 1
    sleep1="$(ca_exec tools-up pgrep -f 'sleep 4711' | head -n 1)"
    pid1="$(hc_core_pid tools-up)"
    warn_before="$(ca_logs tools-up | grep -c 'hc core .*restarting it' || true)"
    if [[ -z "${sleep1}" || -z "${pid1}" ]]; then
        fail "the test program or the core is not running (program=${sleep1} core=${pid1})"
        return 0
    fi
    out="$(tu tools-up hc)"
    assert_match "hc: tool-update reports the restart" "${out}" '"restarted":true'
    assert_eq "hc --version is the updated version" "$(ca_exec tools-up hc --version | cut -d' ' -f2)" "0.1.88"
    pid2="$(hc_core_pid tools-up)"
    if [[ -n "${pid2}" && "${pid2}" != "${pid1}" ]]; then pass "hc: the core was restarted (pid ${pid1} -> ${pid2})"; else fail "hc: the core pid did not change (${pid1} -> ${pid2})"; fi
    sleep2="$(ca_exec tools-up pgrep -f 'sleep 4711' | head -n 1)"
    assert_eq "hc: the program in the terminal keeps running (same pid)" "${sleep2}" "${sleep1}"
    assert_eq "hc: the terminal is still live" "$(hc_terminals tools-up '[.terminals[] | select(.name == "prog" and .state == "live")] | length')" "1"
    out="$(ca_environ tools-up "${pid2}")"
    for marker in 'HA_URL=http://homeassistant:8123' 'HA_TOKEN=verify-ha-token' 'SUPERVISOR_TOKEN=verify-supervisor-token' \
        'HC_SOCKET=/run/hc/core.sock' 'SHELL=/usr/bin/fish' 'CODING_ASSISTANTS_HC_CORE=1'; do
        if grep -qxF -- "${marker}" <<<"${out}"; then pass "hc: the restarted core keeps ${marker%%=*}"; else fail "hc: the restarted core lost ${marker%%=*}"; fi
    done
    assert_eq "hc: the core's command line still matches the watchdog's pattern" \
        "$(ca_exec tools-up sh -c 'tr "\0" " " < /proc/'"${pid2}"'/cmdline')" "/usr/local/bin/herdr-core serve "
    # shellcheck disable=SC2016
    expected="/usr/bin/fish|http://homeassistant:8123"
    # shellcheck disable=SC2016
    out="$(ca_hc tools-up run --no-parent --json sh -c 'echo "$SHELL|$HA_URL"' 2>&1 | jq -r '.output' | tr -d '\r' | tail -n 1)"
    assert_eq "hc: new terminals of the restarted core have the add-on environment" "${out}" "${expected}"
    sleep 20 # more than one watchdog round (5 s + up to 8 s)
    assert_eq "hc: the watchdog did not replace the restarted core" "$(hc_core_pid tools-up)" "${pid2}"
    assert_eq "hc: the program survived the watchdog rounds too" "$(ca_exec tools-up pgrep -f 'sleep 4711' | head -n 1)" "${sleep1}"
    assert_eq "hc: the watchdog logged no replacement" "$(ca_logs tools-up | grep -c 'hc core .*restarting it' || true)" "${warn_before}"
    assert_eq "hc: the new version is persisted (current, previous)" \
        "$(tools_store_ptr tools-up hc current) $(tools_store_ptr tools-up hc previous)" "0.1.88 ${want_hc}"
    assert_fail "hc stays a regular file after hc update" ca_exec tools-up test -L /usr/local/bin/herdr-core

    # --- a bare `hc update` inside a terminal keeps the core's environment as well ---------------------------------
    ca_exec tools-up cp /usr/local/bin/herdr-core /tmp/hc-copy
    pid1="$(hc_core_pid tools-up)"
    ca_hc tools-up run --bg --no-parent --name bare --cwd / sh -c 'hc update --from /tmp/hc-copy --json > /tmp/bare-update.out 2>&1' >/dev/null 2>&1
    for i in $(seq 1 20); do
        pid2="$(hc_core_pid tools-up)"
        [[ -n "${pid2}" && "${pid2}" != "${pid1}" ]] && break
        sleep 1
    done
    assert_match "a bare hc update inside a terminal restarted the core" "$(ca_exec tools-up cat /tmp/bare-update.out)" '"restarted":true'
    assert_ok "a bare hc update inside a terminal keeps the marker (inherited from the terminal)" \
        ca_env_has tools-up "${pid2}" 'CODING_ASSISTANTS_HC_CORE=1'
    sleep 16
    assert_eq "the watchdog did not replace that core either" "$(hc_core_pid tools-up)" "${pid2}"
    assert_eq "the program in the terminal survived that update too" "$(ca_exec tools-up pgrep -f 'sleep 4711' | head -n 1)" "${sleep1}"

    # --- a bare update to ANOTHER version is persisted by the watchdog tick ------------------------------------------
    rel_hc "0.1.99" 1
    # shellcheck disable=SC2016
    ca_exec tools-up sh -c 'cd /tmp && curl -fsS "$1/core/0.1.99/herdr-core-linux-x86_64.tar.gz" | tar xz herdr-core && mv herdr-core /tmp/hc-99' sh "${TOOLS_REL_HOST}"
    ca_hc tools-up run --bg --no-parent --name bare2 --cwd / sh -c 'hc update --from /tmp/hc-99 --json > /tmp/bare-update2.out 2>&1' >/dev/null 2>&1
    for i in $(seq 1 30); do
        [[ "$(tools_store_ptr tools-up hc current)" == "0.1.99" ]] && break
        sleep 1
    done
    assert_eq "a bare hc update is persisted within a few seconds (current)" "$(tools_store_ptr tools-up hc current)" "0.1.99"
    assert_eq "... and the previous version is kept" "$(tools_store_ptr tools-up hc previous)" "0.1.88"
    assert_eq "the store holds exactly the two versions" "$(tools_store_dirs tools-up hc)" "0.1.88 0.1.99"

    # --- everything survives a container re-creation (add-on restart or update) ----------------------------------------
    restart_ca tools-up
    wait_ca tools-up || return 0
    assert_eq "after the re-creation codex is the persisted version" "$(ca_exec tools-up codex --version)" "codex-cli 9.9.11"
    assert_eq "after the re-creation hc-tui is the persisted version" "$(ca_exec tools-up hc-tui --version)" "hc-tui 9.9.9"
    assert_eq "after the re-creation hc is the persisted version" "$(ca_exec tools-up hc --version | cut -d' ' -f2)" "0.1.99"
    assert_ok "after the re-creation the hc core answers" hc_core_up tools-up
    assert_ok "after the re-creation the core carries the marker" \
        ca_env_has tools-up "$(hc_core_pid tools-up)" 'CODING_ASSISTANTS_HC_CORE=1'
    assert_eq "after the re-creation the MOTD shows the persisted versions" \
        "$(ca_exec tools-up sed -n 's/^.*|  hc \([^ ]*\)  |  hc-tui \([^ ]*\)  |  codex \(.*\)$/\1 \2 \3/p' /etc/motd)" "0.1.99 9.9.9 9.9.11"
}

# --- Dispatcher --------------------------------------------------------------------------------------------------
for scenario in "${SELECTED[@]}"; do
    yellow "=== Scenario ${scenario} ==="
    "scenario_${scenario//-/_}"
done

if [[ "${FAIL}" == "1" ]]; then
    echo
    red "internal/verify-coding-assistants.sh: FAILED"
    exit 1
fi

echo
green "internal/verify-coding-assistants.sh: ALL CHECKS PASSED"

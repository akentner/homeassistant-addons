#!/bin/bash
# Refresh the hc (herdr-core) pins of the coding-assistants add-on (HC_VERSION and both SHA256 digests) in the
# Dockerfile ARG defaults and build.yaml args at once. hc has no GitHub releases: Renovate bumps HC_VERSION in
# build.yaml from the custom datasource `herdr-core` (https://releases.herdr.dev/core/latest.json); the digests come
# from the manifest of exactly that version (https://releases.herdr.dev/core/<version>/manifest.json, same format as
# latest.json; latest.json is only a fallback while it still lists that version). A manifest of another version never
# supplies a pin: the script aborts before it writes anything. Scenario `drift` of verify-coding-assistants.sh checks
# the Dockerfile/build.yaml mirror.
#
# Usage: internal/update-hc-pins.sh [VERSION]   (default: the HC_VERSION currently in build.yaml; needs curl, jq)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DOCKERFILE="${ROOT}/coding-assistants/Dockerfile"
BUILD_YAML="${ROOT}/coding-assistants/build.yaml"
BASE_URL="https://releases.herdr.dev/core"

VERSION="${1:-$(sed -nE 's/^  HC_VERSION: "([^"]+)"$/\1/p' "${BUILD_YAML}")}"
[[ "${VERSION}" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "hc: invalid version: '${VERSION}'" >&2; exit 1; }

manifest=""
for url in "${BASE_URL}/${VERSION}/manifest.json" "${BASE_URL}/latest.json"; do
    candidate="$(curl -fsSL "${url}" 2>/dev/null)" || continue
    if [[ "$(jq -r '.version // empty' <<<"${candidate}" 2>/dev/null)" == "${VERSION}" ]]; then
        manifest="${candidate}"
        break
    fi
done
[[ -n "${manifest}" ]] || {
    echo "hc: no manifest for version ${VERSION} (${BASE_URL}/${VERSION}/manifest.json missing or of another version," >&2
    echo "hc: latest.json lists another version); refusing to write pins" >&2
    exit 1
}

digest() {
    local target="$1" arch="$2" value url
    url="$(jq -r --arg t "${target}" '.targets[$t].url // empty' <<<"${manifest}")"
    [[ "${url}" == "${BASE_URL}/${VERSION}/herdr-core-${target}.tar.gz" ]] || {
        echo "hc: unexpected url for ${target}: '${url}' (the Dockerfile downloads ${arch} from ${BASE_URL}/${VERSION}/)" >&2
        exit 1
    }
    value="$(jq -r --arg t "${target}" '.targets[$t].sha256 // empty' <<<"${manifest}")"
    [[ "${value}" =~ ^[0-9a-f]{64}$ ]] || { echo "hc: no sha256 for ${target} in ${VERSION}" >&2; exit 1; }
    echo "${value}"
}

X86_64="$(digest linux-x86_64 x86_64)"
AARCH64="$(digest linux-aarch64 aarch64)"

sed -i -E \
    -e "s/^(ARG HC_VERSION=).*/\1${VERSION}/" \
    -e "s/^(ARG HC_SHA256_X86_64=).*/\1${X86_64}/" \
    -e "s/^(ARG HC_SHA256_AARCH64=).*/\1${AARCH64}/" "${DOCKERFILE}"
sed -i -E \
    -e "s/^(  HC_VERSION: ).*/\1\"${VERSION}\"/" \
    -e "s/^(  HC_SHA256_X86_64: ).*/\1\"${X86_64}\"/" \
    -e "s/^(  HC_SHA256_AARCH64: ).*/\1\"${AARCH64}\"/" "${BUILD_YAML}"

echo "hc pins set to ${VERSION} (x86_64 ${X86_64:0:12}…, aarch64 ${AARCH64:0:12}…)"

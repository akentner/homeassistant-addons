---
phase: quick-261205-xbq
plan: 01
type: execute
wave: 1
depends_on: []
files_modified:
  - internal/update-version.py
  - internal/validate-versions.sh
  - internal/update-base-image.py
  - internal/refresh-pins-ci.sh
  - internal/check-version-tags.sh
  - internal/verify-update-version-tag-timing.sh
  - internal/verify-image-availability.sh
  - internal/verify-marketplace-repo-proxy-gui.sh
  - .github/workflows/_build-template.yml
  - .github/renovate.json
  - marketplace-repo-proxy/app/web/service.py
  - marketplace-repo-proxy/tests/test_gui_service.py
  - marketplace-repo-proxy/Dockerfile
  - marketplace-repo-proxy/DOCS.md
  - marketplace-repo-proxy/CHANGELOG.md
  - ntfy/app/web/static/app.mjs
  - ntfy/tests/js/app.test.mjs
  - ntfy/tests/js/harness.mjs
  - ntfy/DOCS.md
  - ntfy/CHANGELOG.md
  - coding-assistants/tests/test_admin_ui.py
  - coding-assistants/tests/test_build_metadata.py
  - coding-assistants/tests/app.test.mjs
  - coding-assistants/CHANGELOG.md
  - CLAUDE.md
  - AGENTS.md
  - README.md
  - docs/UPDATE_VERSION.md
  - docs/AUTO_UPDATE_GUIDE.md
  - docs/DEVELOPMENT.md
  - .github/RELEASE.md
  - admin-ui/DOCS.md
  - admin-ui/CHANGELOG.md
  - secrets-sync/docs/ASSUMPTIONS.md
  - secrets-sync/CHANGELOG.md
  - haos-monitor/CHANGELOG.md
  - network-tools/CHANGELOG.md
  - phone-logger/CHANGELOG.md
  - authentik/CHANGELOG.md
  - litellm/CHANGELOG.md
  - admin-ui/config.yaml
  - authentik/config.yaml
  - coding-assistants/config.yaml
  - cups/config.yaml
  - gatus/config.yaml
  - haos-monitor/config.yaml
  - iac-runner/config.yaml
  - litellm/config.yaml
  - markdown-renderer/config.yaml
  - marketplace-repo-proxy/config.yaml
  - meridian/config.yaml
  - network-tools/config.yaml
  - ntfy/config.yaml
  - phone-logger/config.yaml
  - secrets-sync/config.yaml
  - terraform-bridge/config.yaml
  - tools/test-addon/config.yaml
autonomous: true
requirements:
  - QUICK-261205-xbq
estimate:
  tokens: 150000
  raw_tokens: 150000
  tasks: 3
  confidence: low
must_haves:
  truths:
    - "make update-version writes config.yaml as X.Y.Z.N; a plain X.Y.Z argument becomes X.Y.Z.0; build.yaml VERSION and README badge stay X.Y.Z"
    - "After the last commit every validator and parser (validate-versions.sh, update-version.py, update-base-image.py, refresh-pins-ci.sh, marketplace-repo-proxy _VERSION_RE, verify-marketplace-repo-proxy-gui.sh) accepts X.Y.Z.N and X.Y.Z-{alpha|beta|rc}N only; the old X.Y.Z-N dash counter is rejected"
    - "All 17 config.yaml files carry the continued counter (new = old base + '.' + (old N + 1)), written by make update-version only, and make validate-versions passes on the tree"
    - "Every converted version orders strictly above its predecessor in AwesomeVersion; X.Y.Z.0 (bot bump) and counter increments also order above it (checked with the awesomeversion package, plus the 4 HA-template samples from the task statement)"
    - "ntfy shows the FULL add-on version in the top bar with a v prefix (v2.38.3.1), never strips the counter, and shows nothing for a value that is not a version"
    - "The Renovate phone-logger config.yaml manager still matches the new format and renders X.Y.Z.0 on an upstream bump (otherwise phone-logger tracking silently stops)"
    - "Nothing is pushed, no tag is created or pushed, no HA update; every commit is local, atomic, staged by explicit path, without Co-Authored-By"
  artifacts:
    - "internal/update-version.py (writes X.Y.Z.N, validates input new-format-only)"
    - "internal/validate-versions.sh (new-format-only after Task 3)"
    - "internal/refresh-pins-ci.sh (next_addon_version function)"
    - ".github/renovate.json (phone-logger config.yaml manager)"
    - "ntfy/app/web/static/app.mjs (addonVersion)"
    - "17 config.yaml files at X.Y.Z.N"
  key_links:
    - "internal/update-version.py <-> internal/validate-versions.sh: both must agree on the accepted config.yaml shapes"
    - ".github/workflows/_build-template.yml CONFIG_VERSION -> OCI tag and BUILD_VERSION build-arg (opaque pass-through) -> marketplace-repo-proxy/app/web/service.py _VERSION_RE"
    - "bashio::app.version -> NTFY_ADDON_VERSION -> ntfy api/health addon_version -> ntfy addonVersion() -> Topbar"
    - ".github/renovate.json phone-logger manager regex <-> phone-logger/config.yaml version line"
    - "internal/refresh-pins-ci.sh -> internal/update-version.py (next version string must pass validate_version_format)"
---

<objective>
Migrate the add-on version scheme repo-wide from `X.Y.Z-N` to `X.Y.Z.NN` (new format only, every add-on converted now).

Purpose: Home Assistant's AwesomeVersion cannot order `X.Y.Z-NN` (SEMVER strategy, two-digit counter: `1.3.3-19 > 1.3.3-15`
is False, and so are `<` and `==`), so `update.<addon>_update` stays `off` while the Supervisor/GUI reports an update. The
dotted four-part form (SIMPLEVER strategy) orders correctly; verified in HA templates: `1.3.3.16 > 1.3.3-15`,
`1.3.4.0 > 1.3.3-15`, `1.3.3.100 > 1.3.3.99` are all True. `1.3.3.0 > 1.3.3-15` was NOT tested in HA, which is why the
counter keeps running through the conversion instead of resetting.

Output: version tooling, CI, validators, add-on code and tests on the new scheme (Task 1, four atomic commits), docs
describing it (Task 2), and all 17 `config.yaml` converted through `make update-version` together with the final
tightening of the validators and the add-on CHANGELOG entries (Task 3, last commit).

Locked decisions (from the user; cited as D-NN in the tasks):

- D-01: New format only. Stable is `X.Y.Z.NN`; the old `X.Y.Z-N` is no longer accepted by tooling.
- D-02: Every add-on is converted now: every `*/config.yaml` plus `tools/test-addon/config.yaml`. The counter continues,
  it does not reset: new = old base + "." + (old N + 1). Versions are written through `make update-version` /
  `internal/update-version.py` only, never by hand.
- D-03: Pre-release `X.Y.Z-{alpha|beta|rc}N` keeps working unchanged.
- D-04: `build.yaml` VERSION and the README badge stay `X.Y.Z` (base without the counter).
- D-05: A plain `X.Y.Z` passed to update-version.py (what the auto-update bot does) gets counter `.0`; its ordering above
  the previous version is verified, not guessed.
- D-06: No push, no tag push, no HA update. Local commits only, atomic, no `Co-Authored-By` lines, stage by explicit path
  (never `git add -A`). Never `--no-verify`.
<!-- planner-discipline-allow: Co-Authored-By -->
- D-07 (user addition): ALL version tools, validators and parsers move to `X.Y.Z.NN`, not only update-version.py:
  validate-versions.sh, check-version-tags.sh, update-base-image.py, refresh-pins-ci.sh, the internal verify-*.sh checks
  (e.g. verify-marketplace-repo-proxy-gui.sh:195), marketplace-repo-proxy `_VERSION_RE` with its tests, and any other
  validator or parser found. They accept the new format only (plus the `-alpha|beta|rcN` pre-release form).
- D-08 (user addition): ntfy shows the FULL add-on version in the top bar with a v-prefix and no stripping of the counter
  (v2.38.3.1, not v2.38.3). This replaces the current cut in `ntfy/app/web/static/app.mjs`; the existing rule that a
  value which is not a version shows nothing stays. Reason: the shortened display made two add-on builds of the same ntfy
  version look identical.

Ordering constraint that shapes the tasks: the pre-commit hook `validate-versions` runs on every commit
(`always_run: true`) and `make update-version` runs `make validate-versions` after each call. A validator that already
rejects the old format would therefore block Task 1's own commits and the first conversion step. So `validate-versions.sh`
(and the read side of the config.yaml pattern in update-version.py, which must still find the old value to rewrite it
through the tool) carry ONE temporary legacy branch, marked with the literal `TRANSITION-LEGACY`, from the Task 1 commit
until the conversion commit. Task 3 converts all 17 files and removes both legacy branches in the same commit, so the
repo is never in a state where validate-versions rejects the tree and the end state satisfies D-01/D-07 completely.
<!-- planner-discipline-allow: TRANSITION-LEGACY -->
</objective>

<execution_context>
@~/.claude/gsd-core/workflows/execute-plan.md
@~/.claude/gsd-core/templates/summary.md
</execution_context>

<context>
@.planning/STATE.md
@CLAUDE.md
@internal/update-version.py
@internal/validate-versions.sh

## Source coverage audit

| Source  | Item                                                                  | Covered by                                          |
| ------- | --------------------------------------------------------------------- | --------------------------------------------------- |
| GOAL    | Migrate add-on versions repo-wide to X.Y.Z.NN, new format only        | Tasks 1-3                                           |
| REQ     | QUICK-261205-xbq (no ROADMAP requirement IDs for a quick task)        | Tasks 1-3                                           |
| RESEARCH| none (no research phase for this quick task)                          | n/a                                                 |
| CONTEXT | D-01 new format only, old rejected                                    | Task 1 (tooling), Task 3 (final tightening)         |
| CONTEXT | D-02 convert all 17, counter continues, via make update-version       | Task 3                                              |
| CONTEXT | D-03 pre-release unchanged                                            | Task 1 (validators/regexes keep the form), Task 3   |
| CONTEXT | D-04 build.yaml/README stay X.Y.Z                                     | Task 1 (base_version), Task 3 (diff check)          |
| CONTEXT | D-05 plain X.Y.Z -> X.Y.Z.0, ordering verified                        | Task 1 (tool + renovate), Task 3 (AwesomeVersion)   |
| CONTEXT | D-06 local atomic commits, no push/tag/attribution                    | all tasks (commit steps)                            |
| CONTEXT | D-07 every tool/validator/parser converted                            | Task 1, Task 3                                      |
| CONTEXT | D-08 ntfy full version with v prefix                                  | Task 1 (commit 3)                                   |

## Consumer inventory (found by grep during planning)

Edited in Task 1: internal/update-version.py (helpers, config pattern, input validator, docstrings, terraform-bridge
Provider co-bump), internal/validate-versions.sh, internal/update-base-image.py (`current_config_version`,
`increment_subpatch`, docstrings), internal/refresh-pins-ci.sh (lines ~38-42, becomes a testable function),
internal/check-version-tags.sh (comments only: it parses no counter; the legacy tag lookup is for old tags WITHOUT a
counter and stays), internal/verify-update-version-tag-timing.sh (fixture 1.0.0-0 / 1.0.0-1), internal/verify-image-availability.sh
(example block in its header only: the script treats the version as opaque), internal/verify-marketplace-repo-proxy-gui.sh:195,
.github/workflows/_build-template.yml (comment at line 78; CONFIG_VERSION is an opaque pass-through to the OCI tag and
BUILD_VERSION), .github/renovate.json (phone-logger `config.yaml` regex manager: matchStrings
`version:\s+"(?<currentValue>[^-"]+)-\d+"` and autoReplaceStringTemplate `version: "{{newValue}}-0"` would silently stop
matching the new format), marketplace-repo-proxy/app/web/service.py `_VERSION_RE` + tests + Dockerfile comment,
ntfy/app/web/static/app.mjs `semver` + ntfy tests, coding-assistants test fixtures.

Confirmed no code change needed (opaque strings or unaffected): .github/workflows/auto-update.yml (reads build.yaml
VERSION, plain X.Y.Z), base-image-update.yml (reads the full config version for a commit message only), build.yml,
refresh-pins.yml, verify-image-availability.sh logic, dispatch-builds.sh, Makefile (`build-addon` reads the version with
awk and passes it through), the `bashio::app.version` consumers (coding-assistants/run.sh writes it into the MOTD and
versions.json; secrets-sync, ntfy, admin-ui run.sh export it; none splits it at `-`), the shared admin-ui lib
(`isVersion` in the synced shell.mjs accepts `[A-Za-z0-9._+-]{1,32}`, so `v2.38.3.1` and `2026.11.0.2` display as is),
internal/sync-admin-ui.py (its SemVer regexes are about the lib release version, not the add-on version),
internal/validate-addon-config.py (only checks that `version` exists), haos-monitor tests and admin-ui demo/gallery
strings (opaque example strings; the synced lib comments are left alone because editing them forces a re-sync of five
consumers and lib.lock for zero behavior), internal/spike-litellm-secret-schema.sh (throwaway spike fixture),
docs that name a REAL historic version (coding-assistants/DOCS.md "before 1.3.2-1", network-tools/DOCS.md,
ntfy/DOCS.md "Since version 2.37.0-2", docs/NTFY_2.37.2-1_VERIFICATION.md, marketplace-repo-proxy/DOCS.md "since 0.1.0-3",
admin-ui/DOCS.md run log "add-on 0.1.0-2"): those versions existed in the old format, so they stay.

## Conversion table (new = old base + "." + (old N + 1)); re-derive from disk before writing

| Add-on                 | Old          | New           |
| ---------------------- | ------------ | ------------- |
| admin-ui               | 0.4.0-0      | 0.4.0.1       |
| authentik              | 2026.11.0-1  | 2026.11.0.2   |
| coding-assistants      | 1.3.3-19     | 1.3.3.20      |
| cups                   | 0.1.0-20     | 0.1.0.21      |
| gatus                  | 5.38.0-2     | 5.38.0.3      |
| haos-monitor           | 0.8.3-1      | 0.8.3.2       |
| iac-runner             | 0.2.1-2      | 0.2.1.3       |
| litellm                | 1.112.2-1    | 1.112.2.2     |
| markdown-renderer      | 1.1.0-24     | 1.1.0.25      |
| marketplace-repo-proxy | 0.1.0-3      | 0.1.0.4       |
| meridian               | 1.97.0-0     | 1.97.0.1      |
| network-tools          | 0.5.0-3      | 0.5.0.4       |
| ntfy                   | 2.38.3-0     | 2.38.3.1      |
| phone-logger           | 1.0.6-2      | 1.0.6.3       |
| secrets-sync           | 0.7.6-5      | 0.7.6.6       |
| terraform-bridge       | 0.3.0-0      | 0.3.0.1       |
| tools/test-addon       | 0.1.0-0      | 0.1.0.1       |

Planning-time evidence (read-only, no repo file touched): an AwesomeVersion check with these 17 new values, plus
`X.Y.(Z+1).0`, `X.(Y+1).0.0` and counter+1 successors for each, returned True for every comparison against the old and
the new value (awesomeversion 25.8.0 from PyPI). The pre-existing baseline bug confirmed: `./internal/update-version.py
terraform-bridge 0.3.0-1 --dry-run --no-tag` exits 1 at HEAD ("Failed to bump Provider build.yaml") because the Provider
co-bump treats "already matches" as failure; Task 1 fixes it, otherwise terraform-bridge cannot be converted through the tool.
</context>

<tasks>

<task type="auto" tdd="true">
  <name>Task 1: Move tooling, validators, CI, marketplace-repo-proxy, ntfy and test fixtures to X.Y.Z.NN (four commits)</name>
  <files>
    internal/update-version.py, internal/validate-versions.sh, internal/update-base-image.py, internal/refresh-pins-ci.sh,
    internal/check-version-tags.sh, internal/verify-update-version-tag-timing.sh, internal/verify-image-availability.sh,
    internal/verify-marketplace-repo-proxy-gui.sh, .github/workflows/_build-template.yml, .github/renovate.json,
    marketplace-repo-proxy/app/web/service.py, marketplace-repo-proxy/tests/test_gui_service.py, marketplace-repo-proxy/Dockerfile,
    ntfy/app/web/static/app.mjs, ntfy/tests/js/app.test.mjs, ntfy/tests/js/harness.mjs, ntfy/DOCS.md,
    coding-assistants/tests/test_admin_ui.py, coding-assistants/tests/test_build_metadata.py, coding-assistants/tests/app.test.mjs
  </files>
  <read_first>
    internal/update-version.py, internal/validate-versions.sh, internal/update-base-image.py, internal/refresh-pins-ci.sh,
    internal/verify-update-version-tag-timing.sh, .github/renovate.json (lines 1-90), marketplace-repo-proxy/app/web/service.py (lines 40-65),
    marketplace-repo-proxy/tests/test_gui_service.py (lines 430-475), ntfy/app/web/static/app.mjs (lines 85-155),
    ntfy/tests/js/app.test.mjs (lines 60-125 and 200-215), ntfy/tests/js/harness.mjs (line 50)
  </read_first>
  <precondition>`git status --short` prints nothing at the start (clean tree on main, already rebased onto origin/main)</precondition>
  <behavior>
    - validate_version_format accepts `1.3.3`, `1.3.3.20`, `1.0.0-rc2`, `1.0.0-alpha9`; rejects `1.3.3-19`, `1.3.3.20.1`, `1.3.3.`, `v1.3.3.1`, `1.3`, and `1.3.3.20` followed by a newline
    - has_subpatch is True only for the four-part `X.Y.Z.N`; base_version strips the `.N` and leaves a pre-release suffix intact
    - update-version.py with `1.3.4` writes config `1.3.4.0`; with `1.3.3.21` writes `1.3.3.21` as given; build.yaml gets `1.3.3`/`1.3.4`, README never shows the counter
    - increment_subpatch('5.36.0.7') is '5.36.0.8'; it returns None for '5.36.0-7' and for pre-release values
    - next_addon_version 1.3.3.19 prints 1.3.3.20; it fails for 1.3.3-19 and for 1.0.0-rc1
    - marketplace read_build_version accepts '0.1.0.4' and '0.1.0-rc1'; rejects '0.1.0-3', '0.1.0', 'v0.1.0.4', '0.1.0.4.1', over-long and non-UTF-8 content
    - ntfy addonVersion('2.38.3.1') is 'v2.38.3.1' and addonVersion('2.37.2-rc1') is 'v2.37.2-rc1'; it returns '' for '2.37.2-6', '2.37.2', '2.37.2.6.1', 'v2.37.2.6', 'unknown', undefined, null and a number
  </behavior>
  <action>
Tracer-first order: do parts A to C first and run the end-to-end verifier (it drives update-version.py through a throwaway git repo to a tag) before fanning out to D to L. Every change below implements D-01, D-03, D-04, D-05, D-07 unless another ID is cited. Four commits, each staged by explicit path and preceded by `pre-commit run --files <the paths of that commit>` (prettier or other fixers may rewrite files: re-stage and re-run until clean; never `--no-verify`); no Co-Authored-By line anywhere.

A. internal/update-version.py (commit 1). Make `has_subpatch` true only for the four-part digits form and `base_version` strip exactly that `.N` suffix (pre-release suffix stays). `validate_version_format` becomes `re.fullmatch` (not `re.match` with `$`, which lets a trailing newline through into the written file) and accepts only `X.Y.Z`, `X.Y.Z.N` and `X.Y.Z-(alpha|beta|rc)N`; when the rejected input looks like the old dash counter, print an extra line telling the user the counter is now a dotted fourth part. Rewrite the usage/error block and the argparse epilog (add a counter example such as `1.7.2.1`). In `update_config_yaml` keep the pattern shape but make the captured current value match the new four-part form, the pre-release form and, as a read-side-only alternative, the old dash form so the tool can find an old file and rewrite it (D-02 requires writing through the tool); put a comment containing the literal `TRANSITION-LEGACY` on that alternative saying it is never written, never accepted as input, and is removed by the conversion commit. Written value: pre-release or four-part as given, plain `X.Y.Z` gets `.0` (D-05); update the comment and the `create_and_push_tag` docstring/message examples to the dotted form. The build.yaml and README patterns need no change (D-04): confirm that, do not edit them. Fix the terraform-bridge Provider co-bump: it currently treats "No changes needed" as failure and returns 1 after config.yaml was already written (reproduced at HEAD); treat the call as successful when it reports success OR returns a non-empty old value equal to the new value, keep returning 1 for a genuine failure (empty strings). This is required to convert terraform-bridge through the tool.

B. internal/validate-versions.sh (commit 1). Restructure the stable branch so the base is taken from either the new `^X.Y.Z.N$` shape or, marked `TRANSITION-LEGACY`, the old dash shape, then run the unchanged checks (build.yaml must be exactly `X.Y.Z` and equal the base; README badge check stays as is because README carries the base, so its cut-at-first-dash sed is still correct). The pre-release branch is unchanged (D-03). Update the header comment and the invalid-format error lines to name `X.Y.Z.N (e.g. 1.3.1.0)`. Task 3 deletes the legacy branch.

C. internal/verify-update-version-tag-timing.sh (commit 1). Change the fixture from `1.0.0-0` to `1.0.0.0` and the bump from `1.0.0-1` to `1.0.0.1` everywhere (commit message text, tag name `fakeaddon/v1.0.0.1`, and the `grep -q` pattern, escaping the dots). Run it now: it is the end-to-end proof that the new tool, tag and commit ordering still hold. (The local shellcheck is newer than the pre-commit pin 0.10.0.1: its SC2329 info on this script's existing cleanup trap does not exist in the pinned version, so the verify commands add `-e SC2329`; do not edit the trap.)

D. internal/update-base-image.py (commit 1). `current_config_version` matches the four-part and pre-release forms only; `increment_subpatch` turns `X.Y.Z.N` into `X.Y.Z.(N+1)` using `re.fullmatch` and returns None for anything else (pre-release, old dash form); fix the module docstring line and the two docstring examples. The caller keeps working: `update_readme_md` receives the four-part value and strips it through `base_version`.

E. internal/refresh-pins-ci.sh (commit 1). Move the two lines that parse the base config version and build `next` into a column-0 function named `next_addon_version` that takes the version as `$1`, prints the next version, and returns 1 for anything that is not `X.Y.Z.N` (so the old dash form and pre-release fail, as before); the caller uses `next="$(next_addon_version "${base_cfg}")" || { echo "unexpected add-on version '${base_cfg}'" >&2; exit 1; }`. The function must use no global variables so it can be extracted with sed and tested alone. The result must pass update-version.py's input validation.

F. internal/check-version-tags.sh, internal/verify-image-availability.sh, .github/workflows/_build-template.yml (commit 1). Comments only: replace the `X.Y.Z-N` / `0.5.0-0` / dash-counter examples with the dotted form; in verify-image-availability.sh rewrite the eight example tag lines in the header block to dotted counters. Keep the legacy tag lookup in check-version-tags.sh (it covers old tags without any counter) and add no parsing there.

G. .github/renovate.json (commit 1). In the phone-logger `config.yaml` manager change `autoReplaceStringTemplate` to `version: "{{newValue}}.0"` and `matchStrings` to capture the three-part base followed by a dotted counter (`\d+\.\d+\.\d+` as currentValue, then `\.\d+`), so a Renovate bump still renders `X.Y.Z.0` (D-05). Keep the keys alphabetically ordered and the 2-space JSON format (pre-commit pretty-format-json). Leave the descriptions that say "subpatch bump": the word still names the counter.

H. marketplace-repo-proxy (commit 2). `_VERSION_RE` in app/web/service.py accepts `X.Y.Z.N` and the pre-release form only; update the `read_build_version` docstring. In tests/test_gui_service.py update the build-version tests: valid `0.1.0.4` (and a pre-release such as `0.1.0-rc1`), the rejected list gains the old dash form `0.1.0-3` (id naming it legacy), a five-part value and a counterless `0.1.0`, the over-long case becomes `"1" * 20 + ".0.0.1" + "1" * 20`, and the config/meta tests that write `0.1.0-3` through a version file use `0.1.0.4`. Run the whole suite and fix any other fixture that goes through `read_build_version`; leave opaque ones (JS tests, passthrough params) untouched. Dockerfile: change only the comment above `ARG BUILD_VERSION` (it says "with subpatch"): no packages, base images or build stages change, so no local `docker build` is required (CLAUDE.md rule); say so in the commit body. Also move internal/verify-marketplace-repo-proxy-gui.sh line ~195 to the new regex and message (X.Y.Z.N or pre-release). That script reads config.yaml and builds an image, so it can only pass after Task 3 and is not run here (docker-heavy): run `bash -n` and shellcheck on it instead.

I. ntfy (commit 3, D-08). In ntfy/app/web/static/app.mjs replace `semver` with an exported `addonVersion(raw)`: when `raw` is a string that fully matches `X.Y.Z.N` or `X.Y.Z-(alpha|beta|rc)N` return `"v" + raw` unchanged (no counter stripping), otherwise return `""` so the Topbar (which only renders a valid version) shows nothing; update the comment above it and the single call site `version=${...}`. Update ntfy/tests/js/harness.mjs `addon_version` to `2.36.0.1`; in ntfy/tests/js/app.test.mjs update the import (`semver` becomes `addonVersion`), the two top-bar assertions to `v2.36.0.1`, and replace the old semver unit test by one named for the new rule covering the behavior list above (include the old dash form and the plain three-part form as rejected). Add one sentence to ntfy/DOCS.md in the GUI section: the top bar shows the full add-on version with a `v` prefix (for example `v2.38.3.1`). The shared admin-ui lib is not touched, so no sync is needed; run `python3 internal/check-admin-ui-rules.py` and `make check-admin-ui-sync` to prove that.

J. coding-assistants (commit 4). Change the three opaque fixtures to the new form so they represent real values: tests/test_admin_ui.py (`1.3.1-0` to `1.3.1.1`), tests/app.test.mjs (same), and tests/test_build_metadata.py (`1.2.3-4` to `1.2.3.4` in the config fixture and in the two assertions: the `--build-arg BUILD_VERSION=...` line and the `-t "local/fixture:..."` tag). No run.sh change: `bashio::app.version` is only printed.

K. Commits, in this order, each with only its own paths: (1) `feat(versioning): move the add-on version scheme to X.Y.Z.NN in tooling, validators and CI` (internal/ except the marketplace verify script, .github/); (2) `feat(marketplace-repo-proxy): accept the X.Y.Z.N build version in the management GUI` (marketplace-repo-proxy/ plus internal/verify-marketplace-repo-proxy-gui.sh); (3) `feat(ntfy): show the full add-on version with a v prefix in the top bar`; (4) `test(coding-assistants): use X.Y.Z.N add-on versions in fixtures`. These add-on commits carry no version bump: Task 3 bumps every add-on.
  </action>
  <verify>
    <automated>./internal/verify-update-version-tag-timing.sh && ./internal/update-version.py coding-assistants 1.3.3.21 --dry-run --no-tag && ./internal/update-version.py coding-assistants 1.3.4 --dry-run --no-tag | grep -F '→ 1.3.4.0' && ./internal/update-version.py terraform-bridge 0.3.0.1 --dry-run --no-tag && ! ./internal/update-version.py coding-assistants 1.3.3-21 --dry-run --no-tag && ! ./internal/update-version.py coding-assistants 1.3.3.21.1 --dry-run --no-tag && make validate-versions</automated>
    <automated>python3 -I -c "import importlib.util as u; l=lambda n,p:(lambda s:(lambda m:(s.loader.exec_module(m),m)[1])(u.module_from_spec(s)))(u.spec_from_file_location(n,p)); uv=l('uv','internal/update-version.py'); ub=l('ub','internal/update-base-image.py'); assert all(uv.validate_version_format(v) for v in ('1.3.3','1.3.3.20','1.0.0-rc2','1.0.0-alpha9')); assert not any(uv.validate_version_format(v) for v in ('1.3.3-19','1.3.3.20.1','1.3.3.','v1.3.3.1','1.3','1.3.3.20\n')); assert (uv.has_subpatch('1.3.3.20'),uv.has_subpatch('1.3.3'),uv.has_subpatch('1.0.0-rc2'))==(True,False,False); assert uv.base_version('1.3.3.20')=='1.3.3' and uv.base_version('1.0.0-rc2')=='1.0.0'; assert ub.increment_subpatch('5.36.0.7')=='5.36.0.8' and ub.increment_subpatch('5.36.0-7') is None and ub.increment_subpatch('1.0.0-rc1') is None; print('helpers ok')"</automated>
    <automated>python3 -I -c "import json,re; cfg=json.load(open('.github/renovate.json')); m=[x for x in cfg['customManagers'] if x['fileMatch'][0].startswith('^phone-logger/config')][0]; rx=re.compile(m['matchStrings'][0].replace('(?<','(?P<')); assert rx.search('version: \"1.0.6.3\"').group('currentValue')=='1.0.6'; assert rx.search('version: \"1.0.6-2\"') is None; assert m['autoReplaceStringTemplate']=='version: \"{{newValue}}.0\"'; print('renovate ok')"</automated>
    <automated>shellcheck -e SC1091 -e SC2034 -e SC2329 internal/validate-versions.sh internal/refresh-pins-ci.sh internal/check-version-tags.sh internal/verify-update-version-tag-timing.sh internal/verify-image-availability.sh internal/verify-marketplace-repo-proxy-gui.sh && [ "$(bash -c "$(sed -n '/^next_addon_version()/,/^}/p' internal/refresh-pins-ci.sh); next_addon_version 1.3.3.19")" = 1.3.3.20 ] && ! bash -c "$(sed -n '/^next_addon_version()/,/^}/p' internal/refresh-pins-ci.sh); next_addon_version 1.3.3-19" 2>/dev/null && ! bash -c "$(sed -n '/^next_addon_version()/,/^}/p' internal/refresh-pins-ci.sh); next_addon_version 1.0.0-rc1" 2>/dev/null</automated>
    <automated>uv run --with pytest --with pyyaml python3 -m pytest marketplace-repo-proxy/tests -q && make test-ntfy && python3 internal/check-admin-ui-rules.py && make check-admin-ui-sync</automated>
    <automated>node --test coding-assistants/tests/app.test.mjs && python3 -m unittest discover -s coding-assistants/tests -p 'test_build_metadata.py' && { command -v nginx >/dev/null && python3 -m unittest discover -s coding-assistants/tests -p 'test_admin_ui.py' || echo 'nginx missing: test_admin_ui.py not run, record it in the SUMMARY'; }</automated>
    <automated>test -z "$(git status --porcelain -- internal .github marketplace-repo-proxy ntfy coding-assistants)" && msgs=$(git log -4 --format=%B) && [ "$(printf '%s\n' "$msgs" | grep -c 'Co-Authored-By')" = 0 ] && subj=$(git log -4 --format=%s) && [ "$(printf '%s\n' "$subj" | wc -l)" = 4 ]</automated>
  </verify>
  <done>
`internal/update-version.py` writes `X.Y.Z.N`, turns a plain `X.Y.Z` into `X.Y.Z.0`, rejects the old dash form and malformed input at the entry point, and no longer fails the terraform-bridge Provider co-bump on an already-matching VERSION; validate-versions.sh accepts the new format (plus a temporary marked legacy branch); update-base-image.py, refresh-pins-ci.sh, the verify scripts, the Renovate phone-logger manager, marketplace-repo-proxy `_VERSION_RE` with tests and ntfy `addonVersion` (full `v`-prefixed version, nothing for a non-version) are on the new format with passing tests; the four commits exist, nothing is pushed or tagged.
  </done>
</task>

<task type="auto">
  <name>Task 2: Update the documentation to the X.Y.Z.NN scheme (one docs commit)</name>
  <files>
    CLAUDE.md, AGENTS.md, README.md, docs/UPDATE_VERSION.md, docs/AUTO_UPDATE_GUIDE.md, docs/DEVELOPMENT.md,
    .github/RELEASE.md, admin-ui/DOCS.md, marketplace-repo-proxy/DOCS.md, secrets-sync/docs/ASSUMPTIONS.md
  </files>
  <read_first>
    CLAUDE.md (lines 76-90, 270-290, 355-365), AGENTS.md (lines 30-110, 180-235), docs/UPDATE_VERSION.md,
    docs/DEVELOPMENT.md (lines 1-85, 125-185, 240-250), .github/RELEASE.md (lines 1-40, 195-260), README.md (lines 258-312),
    docs/AUTO_UPDATE_GUIDE.md (lines 155-170), admin-ui/DOCS.md (line 158), marketplace-repo-proxy/DOCS.md (line 105),
    secrets-sync/docs/ASSUMPTIONS.md (lines 20-35), coding-assistants/DOCS.md (grep for the current-format description)
  </read_first>
  <precondition>The four Task 1 commits are present in `git log --oneline` and `git status --short` is clean</precondition>
  <action>
Rewrite every statement that describes the CURRENT version format so the docs match the tool (D-01, D-02, D-03, D-04, D-05, D-07). Rules for the wording: config.yaml carries `X.Y.Z.N` (example `1.7.3.0`); build.yaml and README badges stay `X.Y.Z`; the counter keeps running for add-on-only fixes and resets to `.0` only when the upstream version changes; the word "subpatch" stays as the name of the counter, only the separator changes; pre-release `X.Y.Z-{alpha|beta|rc}N` is unchanged; the old dash counter is rejected by the tools.

Per file: CLAUDE.md (the 3-file table, the "Never edit versions manually" paragraph, the Versioning Conventions table and its two bullets, the architecture synchronisation table) and AGENTS.md (the versioning table and its rule cell, the "Subpatch" bump rules, the three network-tools worked examples rewritten in the dotted form with the same meaning, the `.upstream.yaml` comment about the counter reset, the "Critical points" bullets about `VERSION=X.Y.Z` and `VERSION=X.Y.Z-N`, the new-add-on checklist line about the initial version, the bug-fix scenario command and its sentence, and the two "Critical Gotchas" items) get one short sentence of rationale: HA's AwesomeVersion cannot order the dash form, so the update entity stays off while the Supervisor reports an update. README.md: the "Three-file versioning scheme" bullet and the `make update-version` example near line 308 (use a counter version such as `1.1.0.26`). docs/AUTO_UPDATE_GUIDE.md: the "subpatch reset" sentence now says `.0`.

docs/UPDATE_VERSION.md: the file/format table, the input-format list (`X.Y.Z` resets the counter to `.0`; `X.Y.Z.N` writes the counter as given; pre-release unchanged; the dash form is rejected), the "Critical" warning (a plain `X.Y.Z` passed for an add-on already at `X.Y.Z.N` with N above 0 resets the counter and yields a version LOWER than the installed one, so HA offers no update; pass the full `X.Y.Z.N`), all command examples, the tag-format section (tag is `<addon>/v<config_version>`, e.g. `coding-assistants/v1.0.0.3`; old tags such as the dash ones stay valid history and the pre-push hook still accepts the legacy counterless `v<build_version>` tag), and the worked example. Add a short section "Version format and why" explaining the AwesomeVersion ordering problem with the measured results from the objective, and a migration note: all add-ons were converted on 2026-12-06, the counter continued (`1.3.3-19` became `1.3.3.20`), `build.yaml` and README were not touched. Write the migration note with digit examples only, never with the placeholder spelling of the old format, so the verification grep stays meaningful.

docs/DEVELOPMENT.md: the table row, the "always use" bullet, the example `version:` line, the bump command examples and the "resets" bullet, the CHANGELOG convention (headers `## [X.Y.Z.N] - YYYY-MM-DD`, compare-link examples), the "never bump with a bare X.Y.Z" gotcha, and the validation line near the end; keep the sentence that says `network-tools` shipped a fix in `0.5.0-3` (a real historic version). .github/RELEASE.md: the tag examples (convert the illustrative ones to the dotted form and add one sentence that old dash tags stay as history), the `update-version.py` bullet list (`version: "2026.8.0.0"`), and the Patch-flow example (`2026.8.0.0` to `2026.8.0.1`, tag `authentik/v2026.8.0.1`); keep the historic `v0.2.3-1` mention. admin-ui/DOCS.md: only the Topbar prop example at line ~158 (`version="0.7.3.1"`); the lib-release-version sentence, the run log and the synced lib/gallery strings stay. marketplace-repo-proxy/DOCS.md: the top-bar sentence at line ~105 becomes the new example `0.1.0.4`; keep the historic "since 0.1.0-3" line. secrets-sync/docs/ASSUMPTIONS.md: the release-tag example becomes `secrets-sync/v0.7.6.6`. coding-assistants/DOCS.md: grep first; only edit it if a sentence describes the current format (none expected; its dash mentions are historic or about the bump flow).

Keep prose lines at 120 columns (prettier proseWrap always, markdownlint MD013). Run `pre-commit run --files <the ten paths>` until it passes, then stage those paths explicitly and commit as `docs: describe the X.Y.Z.NN add-on version scheme` (no Co-Authored-By, no --no-verify).
  </action>
  <verify>
    <automated>for f in CLAUDE.md AGENTS.md README.md docs/UPDATE_VERSION.md docs/DEVELOPMENT.md docs/AUTO_UPDATE_GUIDE.md .github/RELEASE.md; do ! grep -nE 'X\.Y\.Z-N' "$f" || exit 1; done; for f in CLAUDE.md AGENTS.md docs/UPDATE_VERSION.md docs/DEVELOPMENT.md; do grep -qE 'X\.Y\.Z\.N' "$f" || { echo "missing new format in $f"; exit 1; }; done; grep -q 'AwesomeVersion' docs/UPDATE_VERSION.md && ! (grep -nE '[0-9]+\.[0-9]+\.[0-9]+-[0-9]+' CLAUDE.md AGENTS.md README.md docs/DEVELOPMENT.md docs/AUTO_UPDATE_GUIDE.md .github/RELEASE.md | grep -vE 'shipped exactly this fix|v0\.2\.3-1')</automated>
    <automated>uv run --with pytest --with pyyaml --with jinja2 python3 -m pytest admin-ui/tests/test_docs.py -q && pre-commit run --files CLAUDE.md AGENTS.md README.md docs/UPDATE_VERSION.md docs/AUTO_UPDATE_GUIDE.md docs/DEVELOPMENT.md .github/RELEASE.md admin-ui/DOCS.md marketplace-repo-proxy/DOCS.md secrets-sync/docs/ASSUMPTIONS.md</automated>
    <automated>test -z "$(git status --porcelain -- CLAUDE.md AGENTS.md README.md docs .github/RELEASE.md admin-ui/DOCS.md marketplace-repo-proxy/DOCS.md secrets-sync/docs)" && msg=$(git log -1 --format=%B) && [ "$(printf '%s\n' "$msg" | grep -c 'Co-Authored-By')" = 0 ]</automated>
  </verify>
  <done>
CLAUDE.md, AGENTS.md, README.md, docs/UPDATE_VERSION.md, docs/AUTO_UPDATE_GUIDE.md, docs/DEVELOPMENT.md and .github/RELEASE.md describe `X.Y.Z.N` with the counter-continues/reset rules and the AwesomeVersion rationale and contain no placeholder spelling of the old format; remaining dash-counter mentions are real historic versions only; the three add-on doc examples are updated; lint and the admin-ui docs test pass; one docs commit exists.
  </done>
</task>

<task type="auto">
  <name>Task 3: Convert all 17 config.yaml via make update-version, tighten the validators, add CHANGELOG entries (last commit)</name>
  <files>
    admin-ui/config.yaml, authentik/config.yaml, coding-assistants/config.yaml, cups/config.yaml, gatus/config.yaml, haos-monitor/config.yaml,
    iac-runner/config.yaml, litellm/config.yaml, markdown-renderer/config.yaml, marketplace-repo-proxy/config.yaml, meridian/config.yaml,
    network-tools/config.yaml, ntfy/config.yaml, phone-logger/config.yaml, secrets-sync/config.yaml, terraform-bridge/config.yaml,
    tools/test-addon/config.yaml, internal/validate-versions.sh, internal/update-version.py,
    admin-ui/CHANGELOG.md, authentik/CHANGELOG.md, coding-assistants/CHANGELOG.md, haos-monitor/CHANGELOG.md, litellm/CHANGELOG.md,
    marketplace-repo-proxy/CHANGELOG.md, network-tools/CHANGELOG.md, ntfy/CHANGELOG.md, phone-logger/CHANGELOG.md, secrets-sync/CHANGELOG.md
  </files>
  <read_first>
    internal/validate-versions.sh, internal/update-version.py (config pattern), Makefile (update-version target), docs/DEVELOPMENT.md
    (CHANGELOG convention), the top 20 lines of each CHANGELOG.md listed in files
  </read_first>
  <precondition>The Task 1 and Task 2 commits exist and no `config.yaml` has uncommitted edits (`git status --short -- '*/config.yaml'` prints nothing)</precondition>
  <reversibility rating="costly">Once pushed, every installed add-on advertises the new version and 17 images rebuild in CI; locally it is one revert, and the counter would otherwise only be able to go upward. The human settled this in D-02, so no new checkpoint.</reversibility>
  <action>
Implements D-02 (conversion through the tool), D-01/D-07 (final tightening), D-03, D-04, D-05, D-06.

Step 1, derive. For each of the 17 configs (`*/config.yaml` and `tools/test-addon/config.yaml`) read the old value from disk and compute new = base + "." + (N + 1). Compare with the conversion table in the context; if main moved and a value differs, the derived value wins (note it in the SUMMARY). Never edit a version by hand.

Step 2, convert. For each add-on run `make update-version ADDON=<dir> VERSION=<new> NO_TAG=yes NO_PUSH=yes` (use `ADDON=tools/test-addon` for the nested one). `--no-tag` is mandatory: no tag is created or pushed. Each call runs `make validate-versions`, which still accepts the mixed tree because of the temporary legacy branch. Expected per call: config.yaml changes, build.yaml and README report "No changes needed" (D-04). terraform-bridge must exit 0 thanks to the Task 1 Provider fix; if it does not, stop and fix the tool, do not edit by hand.

Step 3, tighten (same commit). Remove the temporary legacy branch from internal/validate-versions.sh and the read-side old-dash alternative from the config.yaml pattern in internal/update-version.py (both carry the `TRANSITION-LEGACY` marker; remove the marker comments with them), and update any docstring that still mentions the transition. After this, only `X.Y.Z.N` and `X.Y.Z-{alpha|beta|rc}N` exist anywhere in the tooling (D-01, D-07).

Step 4, CHANGELOG entries, only where the add-on keeps a hand-written per-version convention: admin-ui, authentik, coding-assistants, haos-monitor, litellm, marketplace-repo-proxy, network-tools, ntfy, phone-logger, secrets-sync. Not for cups, iac-runner, terraform-bridge, tools/test-addon (no CHANGELOG) nor gatus, markdown-renderer, meridian (upstream release notes only). Old entries are history: never rewrite them. Use the CHANGELOG's own heading style (`## [X.Y.Z.N] - <today from date -u +%F>` for the Keep-a-Changelog files, placed under `[Unreleased]` where one exists; plain `## X.Y.Z.N` for authentik, litellm and phone-logger, above their current top add-on heading; for ntfy, above the first hand-written `## [` heading, because upstream release notes are prepended above it). Body for every entry, under `### Changed` where the file uses subsections: the add-on version is now written `X.Y.Z.NN` instead of with a dash counter, this release continues the counter (give old and new value), so Home Assistant can order versions and its update entity switches on when an update is available; no functional change. Extras: ntfy also states that the GUI top bar now shows the full version with a v prefix (for example `v2.38.3.1`), so two add-on builds of the same ntfy version are distinguishable; marketplace-repo-proxy also states that the management page accepts the new build-version form. Update the intro sentences that describe the convention (coding-assistants line 4 and ntfy's intro name the dash counter) to the dotted form. network-tools keeps compare links at the bottom: per docs/DEVELOPMENT.md point `[Unreleased]` at the new tag (`network-tools/v0.5.0.4...HEAD`) and add a `[0.5.0.4]` link from `network-tools/v0.5.0-3`; leave other files' links alone.

Step 5, verify (see the checks below), including the AwesomeVersion cross-check. Use `uv run --with awesomeversion` outside any repo manifest with `python3 -I` (T-261205-SC). If uv cannot fetch the package (offline), record that check as not run in the SUMMARY; it is a cross-check, the four HA-template samples from the objective stay the authority.

Step 6, commit. `pre-commit run --files <all changed paths>` until clean, stage the changed paths explicitly (17 config.yaml, 2 internal files, 10 CHANGELOG.md), commit as `chore: migrate all add-ons to the X.Y.Z.NN version scheme` with a body listing the old to new pairs. No tag, no push, no Co-Authored-By.

Write the SUMMARY (in the quick task directory) with: the 17 old to new pairs; the HA-side verification (4 template samples from the task statement, plus the local awesomeversion cross-check result and package version); "17 Docker image rebuilds in CI will start when this is pushed (user accepted)"; "no tags were created: `internal/check-version-tags.sh` will report 17 missing release tags on push (advisory only), create them with `make release` or manually when shipping"; the Provider co-bump fix; the consumers deliberately left unchanged (list from the context); that `internal/verify-marketplace-repo-proxy-gui.sh` was not run (docker-heavy) and the nginx-dependent coding-assistants test status; nothing pushed.
  </action>
  <verify>
    <automated>make validate-versions && ./internal/verify-update-version-tag-timing.sh && ref=HEAD && { [ -n "$(git status --porcelain -- '*/config.yaml')" ] || ref=HEAD~1; } && for f in */config.yaml tools/test-addon/config.yaml; do blob=$(git show "$ref:$f") || exit 1; o=$(printf '%s\n' "$blob" | sed -nE 's/^version: "([^"]+)"$/\1/p'); n=$(sed -nE 's/^version: "([^"]+)"$/\1/p' "$f"); b=${o%-*}; c=${o##*-}; [ "$n" = "$b.$((c+1))" ] || { echo "MISMATCH $f $o -> $n"; exit 1; }; done && d=$(git diff --name-only "$ref" -- '*/config.yaml') && [ "$(printf '%s\n' "$d" | wc -l)" = 17 ] && [ -z "$(git diff --name-only "$ref" -- '*/build.yaml' '*/README.md')" ]</automated>
    <automated>root=$PWD; t=$(mktemp -d) && mkdir "$t/a" && printf 'version: "1.0.0-0"\n' > "$t/a/config.yaml" && printf 'args:\n  VERSION: "1.0.0"\n' > "$t/a/build.yaml" && ! (cd "$t" && "$root/internal/validate-versions.sh" >/dev/null) && ! (cd "$t" && python3 "$root/internal/update-version.py" a 1.0.0.1 --dry-run --no-tag >/dev/null) && printf 'version: "1.0.0.0"\n' > "$t/a/config.yaml" && (cd "$t" && "$root/internal/validate-versions.sh" >/dev/null && python3 "$root/internal/update-version.py" a 1.0.0.1 --dry-run --no-tag >/dev/null) && ./internal/update-version.py coding-assistants 1.3.3.21 --dry-run --no-tag | grep -F '1.3.3.20 → 1.3.3.21' && ./internal/update-version.py coding-assistants 1.3.4 --dry-run --no-tag | grep -F '1.3.3.20 → 1.3.4.0'</automated>
    <automated>ref=HEAD && { [ -n "$(git status --porcelain -- '*/config.yaml')" ] || ref=HEAD~1; } && pairs=$(mktemp) && for f in */config.yaml tools/test-addon/config.yaml; do blob=$(git show "$ref:$f") || exit 1; echo "$f $(printf '%s\n' "$blob" | sed -nE 's/^version: "([^"]+)"$/\1/p') $(sed -nE 's/^version: "([^"]+)"$/\1/p' "$f")"; done > "$pairs" && uv run --with awesomeversion python3 -I - "$pairs" <<'PY'
import sys
from importlib.metadata import version
from awesomeversion import AwesomeVersion as V
print("awesomeversion", version("awesomeversion"))
bad = []
rows = [l.split() for l in open(sys.argv[1]) if l.strip()]
for f, old, new in rows:
    a, b, c, n = new.split(".")
    cases = [(new, old), (f"{a}.{b}.{int(c)+1}.0", new), (f"{a}.{int(b)+1}.0.0", new), (f"{a}.{b}.{c}.{int(n)+1}", new)]
    for hi, lo in cases:
        if not V(hi) > V(lo):
            bad.append((f, hi, lo))
print("pairs checked:", len(rows), "failures:", bad)
sys.exit(1 if bad else 0)
PY</automated>
    <automated>out=$(./internal/verify-image-availability.sh --dry-run) && lines=$(printf '%s\n' "$out" | grep '^·') && ! printf '%s\n' "$lines" | grep -qvE ':[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$' && ! grep -rn 'TRANSITION-LEGACY' internal/ && for a in admin-ui authentik coding-assistants haos-monitor litellm marketplace-repo-proxy network-tools ntfy phone-logger secrets-sync; do n=$(sed -nE 's/^version: "([^"]+)"$/\1/p' $a/config.yaml); grep -qE "^## \[?${n//./\\.}\]?( |$)" $a/CHANGELOG.md || { echo "no CHANGELOG heading for $a $n"; exit 1; }; done && [[ "$(sed -nE 's/^version: "([^"]+)"$/\1/p' marketplace-repo-proxy/config.yaml)" =~ ^[0-9]+\.[0-9]+\.[0-9]+(\.[0-9]+|-(alpha|beta|rc)[0-9]+)$ ]]</automated>
    <automated>node --test coding-assistants/tests/app.test.mjs && uv run --with pytest --with pyyaml python3 -m pytest marketplace-repo-proxy/tests -q && make test-ntfy && make check-admin-ui-sync</automated>
    <automated>test -z "$(git status --porcelain -- '*/config.yaml' '*/CHANGELOG.md' internal)" && msg=$(git log -1 --format=%B) && [ "$(printf '%s\n' "$msg" | grep -c 'Co-Authored-By')" = 0 ] && [ -z "$(git tag --points-at HEAD)" ] && ahead=$(git log origin/main..HEAD --oneline) && [ "$(printf '%s\n' "$ahead" | wc -l)" -ge 6 ]</automated>
  </verify>
  <done>
All 17 config.yaml carry X.Y.Z.N with the continued counter, written by make update-version; build.yaml and README badges are unchanged; validate-versions.sh and update-version.py accept only the new format plus pre-release and reject the old dash form (proven on a throwaway fixture); every converted version and the bot-style X.Y.Z.0 / counter successors order above their predecessor in AwesomeVersion; the ten CHANGELOGs carry an entry for the new version; the final commit exists locally with no tag, no push and no attribution line; the SUMMARY lists the pairs, the 17-rebuild note and the untouched consumers.
  </done>
</task>

</tasks>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| CLI argument / CI upstream tag -> update-version.py -> config.yaml, build.yaml, README | An upstream release tag (auto-update.yml, from GitHub) or a typed version reaches a regex replacement that rewrites tracked files |
| Renovate -> phone-logger/config.yaml | Renovate's regex manager rewrites the version line from a template |
| Executor shell -> PyPI (`uv run --with awesomeversion`) | An ephemeral third-party package is fetched and run during verification |
| Local commits -> origin (not crossed in this task) | Nothing is pushed; the 17 rebuilds happen only after the user pushes |

## STRIDE Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation Plan |
|-----------|----------|-----------|----------|-------------|-----------------|
| T-261205-01 | Tampering | internal/update-version.py replacement template (`\g<1>{version}\g<3>`) fed by an upstream tag | medium | mitigate | `validate_version_format` runs before any write and uses `re.fullmatch` on `X.Y.Z`, `X.Y.Z.N` or `X.Y.Z-(alpha|beta|rc)N` only: no backslash, group reference or trailing newline can reach the replacement (the old `re.match` with `$` accepted a trailing newline); behavior list in Task 1 and the helper assertions test it |
| T-261205-02 | Tampering | Temporary legacy branch in validate-versions.sh / update-version.py read side | low | mitigate | Exists only between the Task 1 and Task 3 local commits, marked `TRANSITION-LEGACY`; Task 3 removes both and its verification proves the old form is rejected by the validator and by the tool on a throwaway fixture; nothing is pushed in between |
| T-261205-03 | Denial of Service | HA update detection (update entity stays off if versions are not orderable) | medium | mitigate | The counter continues instead of resetting; AwesomeVersion pair check over all 17 conversions plus `X.Y.Z.0` and counter successors; the 4 HA-template samples from the task statement remain the authority |
| T-261205-04 | Denial of Service | Renovate phone-logger config.yaml manager silently stops matching the new format | medium | mitigate | matchStrings and autoReplaceStringTemplate updated in Task 1 and asserted by a regex test against the new line and against the old line |
| T-261205-05 | Tampering | refresh-pins-ci.sh on Renovate PRs (runs in CI with a push token) exits 1 on the new format | medium | mitigate | `next_addon_version` function accepts `X.Y.Z.N` only; extracted-function test for pass and for both rejects in Task 1 verification |
| T-261205-06 | Denial of Service | CI load: 17 image rebuilds when the conversion is pushed | low | accept | User accepted it; nothing is pushed here; the SUMMARY states it |
| T-261205-07 | Repudiation | No release tags exist for the new versions (pre-push check reports 17 missing tags, advisory only) | low | accept | `--no-tag` is mandatory (D-06); tags are created when shipping; stated in the SUMMARY |
| T-261205-SC | Tampering | `uv run --with awesomeversion` (PyPI) for the ordering cross-check; `--with pytest --with pyyaml --with jinja2` as the existing Make targets and lint.yml already do | high | mitigate | awesomeversion is Home Assistant core's own version-comparison dependency (upstream github.com/ludeeus/awesomeversion), classified [VERIFIED]: it was run during planning and is not an [ASSUMED] or [SUS] package, so no blocking-human checkpoint is added; it is run with `python3 -I`, outside any repo manifest, and nothing is added to requirements, lockfiles or Dockerfiles; if the fetch fails the check is recorded as not run instead of substituting another package |
</threat_model>

<verification>
- Task 1: tag-timing verifier, dry-runs (new, plain, rejected forms, terraform-bridge exit 0), helper assertions, Renovate regex test, shellcheck with the repo ignore set plus the extracted `next_addon_version` test, marketplace-repo-proxy pytest, `make test-ntfy`, admin-ui rules and sync check, coding-assistants fixture tests, clean tree for the touched paths, four commits without attribution.
- Task 2: no placeholder spelling of the old format in the seven core docs, new format present, AwesomeVersion rationale documented, only historic dash versions left, admin-ui docs test and `pre-commit run --files` on the ten docs.
- Task 3: `make validate-versions`, tag-timing verifier, per-add-on expected new value, exactly 17 config.yaml changed, build.yaml/README untouched, old format rejected by validator and tool on a fixture, AwesomeVersion cross-check, image-availability dry-run shows only dotted tags, CHANGELOG headings, no tag, no push (`git log origin/main..HEAD`), `pre-commit run --files` on the changed paths only (never `--all-files`).
- Dockerfile: only a comment changes (marketplace-repo-proxy); no `docker build` is required by the project rule.
</verification>

<success_criteria>
The repo version scheme is `X.Y.Z.NN` everywhere: all 17 configs converted with the continued counter, every tool, validator and parser on the new format only (plus pre-release), ntfy shows the full `vX.Y.Z.N`, docs and CHANGELOGs consistent, six local commits (four Task 1, one docs, one conversion), nothing pushed, tagged or attributed, SUMMARY listing the version pairs, the HA-side verification evidence and the 17-rebuild note.
</success_criteria>

<output>
Create `.planning/quick/261205-xbq-migrate-add-on-version-scheme-repo-wide-/261205-xbq-SUMMARY.md` when done
</output>

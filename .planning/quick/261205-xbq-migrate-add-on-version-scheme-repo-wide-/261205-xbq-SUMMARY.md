---
phase: quick-261205-xbq
plan: 01
subsystem: versioning
tags: [versioning, awesomeversion, update-version, validators, ntfy, marketplace-repo-proxy, renovate]
requires: []
provides:
  - add-on version scheme X.Y.Z.NN across tooling, CI, validators, add-on code, tests, docs and all 17 config.yaml
affects: [all add-ons, internal/*, .github/renovate.json]
key-files:
  modified:
    - internal/update-version.py
    - internal/validate-versions.sh
    - internal/update-base-image.py
    - internal/refresh-pins-ci.sh
    - .github/renovate.json
    - marketplace-repo-proxy/app/web/service.py
    - ntfy/app/web/static/app.mjs
status: complete
commits: 6
plan_head_before: 50683d012e2f829c308a8282914c0a4515ff0d48
plan_head_after: 770c5c48ddd51c18ee33926aabebc31ae0c1c9a7
actuals:
  tasks: 3
  commits: 6
---

# Phase quick-261205-xbq Plan 01: Migrate add-on version scheme to X.Y.Z.NN Summary

Add-on versions moved from `X.Y.Z-N` to `X.Y.Z.NN` repo-wide (new format only, plus `-alpha|beta|rcN`), all 17 configs
converted through `make update-version` with the counter continued, validators and tools tightened to reject the old
dash counter, ntfy shows the full `v`-prefixed version. Nothing pushed, no tag created.

## Commits (local, on the worktree branch, base 50683d0)

| #   | Hash    | Message                                                                                    |
| --- | ------- | ------------------------------------------------------------------------------------------ |
| 1   | fa451ec | feat(versioning): move the add-on version scheme to X.Y.Z.NN in tooling, validators and CI |
| 2   | 2f9cb89 | feat(marketplace-repo-proxy): accept the X.Y.Z.N build version in the management GUI       |
| 3   | 31ea9e3 | feat(ntfy): show the full add-on version with a v prefix in the top bar                    |
| 4   | 9c0070e | test(coding-assistants): use X.Y.Z.N add-on versions in fixtures                           |
| 5   | 4e31ced | docs: describe the X.Y.Z.NN add-on version scheme                                          |
| 6   | 770c5c4 | chore: migrate all add-ons to the X.Y.Z.NN version scheme                                  |

No `Co-Authored-By` line in any of them; every commit staged by explicit path; no `--no-verify`; pre-commit hooks ran
and passed on each commit.

## Version pairs (derived from disk, identical to the plan table)

| Add-on                 | Old         | New         |
| ---------------------- | ----------- | ----------- |
| admin-ui               | 0.4.0-0     | 0.4.0.1     |
| authentik              | 2026.11.0-1 | 2026.11.0.2 |
| coding-assistants      | 1.3.3-19    | 1.3.3.20    |
| cups                   | 0.1.0-20    | 0.1.0.21    |
| gatus                  | 5.38.0-2    | 5.38.0.3    |
| haos-monitor           | 0.8.3-1     | 0.8.3.2     |
| iac-runner             | 0.2.1-2     | 0.2.1.3     |
| litellm                | 1.112.2-1   | 1.112.2.2   |
| markdown-renderer      | 1.1.0-24    | 1.1.0.25    |
| marketplace-repo-proxy | 0.1.0-3     | 0.1.0.4     |
| meridian               | 1.97.0-0    | 1.97.0.1    |
| network-tools          | 0.5.0-3     | 0.5.0.4     |
| ntfy                   | 2.38.3-0    | 2.38.3.1    |
| phone-logger           | 1.0.6-2     | 1.0.6.3     |
| secrets-sync           | 0.7.6-5     | 0.7.6.6     |
| terraform-bridge       | 0.3.0-0     | 0.3.0.1     |
| tools/test-addon       | 0.1.0-0     | 0.1.0.1     |

Each was written by `make update-version ADDON=<dir> VERSION=<new> NO_TAG=yes NO_PUSH=yes`; build.yaml and README
reported "No changes needed" every time (D-04). Exactly 17 `config.yaml` files changed, no `build.yaml`/`README.md`
diff.

## What changed

- `internal/update-version.py`: `has_subpatch`/`base_version` on the four-part form, `validate_version_format` with
  `re.fullmatch` (accepts `X.Y.Z`, `X.Y.Z.N`, `X.Y.Z-{alpha|beta|rc}N`; trailing newline rejected), plain `X.Y.Z` gets
  `.0`, hint line for the old dash form, usage/epilog/docstrings dotted. Provider co-bump fix: an already-matching
  `terraform-provider-homeassistant/build.yaml` VERSION (non-empty old == new) is success, not failure (reproduced at
  HEAD, needed to convert terraform-bridge through the tool). The temporary `TRANSITION-LEGACY` read-side alternative was
  used for the conversion and removed in commit 6.
- `internal/validate-versions.sh`: new-format only after commit 6 (temporary legacy branch removed there).
- `internal/update-base-image.py`: `current_config_version`, `increment_subpatch` (`re.fullmatch`, returns None for
  pre-release and dash form), docstrings.
- `internal/refresh-pins-ci.sh`: column-0 `next_addon_version` function (no globals), caller uses it.
- `internal/verify-update-version-tag-timing.sh`: fixture `1.0.0.0` / `1.0.0.1` with escaped grep.
- Comments only: `check-version-tags.sh`, `verify-image-availability.sh`, `_build-template.yml`.
- `.github/renovate.json`: phone-logger config.yaml manager captures `X.Y.Z` then `.N`, renders `{{newValue}}.0`.
- marketplace-repo-proxy: `_VERSION_RE`, tests, Dockerfile comment only, `verify-marketplace-repo-proxy-gui.sh` regex.
- ntfy: `addonVersion()` replaces `semver()` (full version with `v`, empty for non-versions), tests, harness, DOCS.
- coding-assistants: three test fixtures to `1.3.1.1` / `1.2.3.4`.
- Docs: CLAUDE.md, AGENTS.md, README.md, docs/UPDATE_VERSION.md (new "Version format and why" section and migration
  note), AUTO_UPDATE_GUIDE.md, DEVELOPMENT.md, .github/RELEASE.md, admin-ui/DOCS.md, marketplace-repo-proxy/DOCS.md,
  secrets-sync/docs/ASSUMPTIONS.md.
- CHANGELOG entries for admin-ui, authentik, coding-assistants, haos-monitor, litellm, marketplace-repo-proxy,
  network-tools (incl. compare links), ntfy, phone-logger, secrets-sync.

## Verification

HA-side evidence (authority): the 4 HA-template samples from the task statement (`1.3.3.16 > 1.3.3-15`,
`1.3.4.0 > 1.3.3-15`, `1.3.3.100 > 1.3.3.99` True; `1.3.3-19 > 1.3.3-15` False in the old form).

Local cross-check (awesomeversion 25.8.0 via `uv run --with awesomeversion`, `python3 -I`, outside the repo): 17 pairs,
for each the new value vs the old, `X.Y.(Z+1).0`, `X.(Y+1).0.0` and counter+1 vs the new value: all True, 0 failures. The
three dotted samples above also True locally; `1.3.3-19 > 1.3.3-15` is False locally too, which reproduces the bug.

Run and passed:

- `./internal/verify-update-version-tag-timing.sh` (temp repo; the tag it creates lives only there)
- `make validate-versions`, also with the final tightened validator
- dry-runs: `coding-assistants 1.3.3.21` (writes as given), `1.3.4` (becomes `1.3.4.0`), `terraform-bridge 0.3.0.1`
  (exit 0, Provider already matching), `1.3.3-21` and `1.3.3.21.1` rejected
- helper assertions (validate_version_format, has_subpatch, base_version, increment_subpatch), Renovate regex test
- throwaway fixture: validator and tool both reject the old dash form, accept `1.0.0.0`
- shellcheck `-e SC1091 -e SC2034 -e SC2329` on all six shell scripts, `bash -n` on the marketplace verify script,
  `next_addon_version` extracted test (1.3.3.19 -> 1.3.3.20; 1.3.3-19 and 1.0.0-rc1 fail)
- `pytest marketplace-repo-proxy/tests` (819 passed), `make test-ntfy` (126 passed), `node --test
  coding-assistants/tests/app.test.mjs` (6 passed), `test_build_metadata.py`, `admin-ui/tests/test_docs.py` (18
  passed), `internal/check-admin-ui-rules.py`, `make check-admin-ui-sync`
- `./internal/verify-image-availability.sh --dry-run`: only dotted tags
- doc greps (no `X.Y.Z-N` placeholder in the seven core docs, only historic dash versions left), CHANGELOG headings for
  the ten add-ons, no `TRANSITION-LEGACY` left
- `pre-commit run --files <changed paths>` per commit (never `--all-files`)

Not run:

- `internal/verify-marketplace-repo-proxy-gui.sh` (docker-heavy; only `bash -n` and shellcheck)
- `coding-assistants/tests/test_admin_ui.py` (needs nginx, not installed here)
- `make check-all` and `git log origin/main..HEAD` count check (the worktree base is 50683d0, not origin/main)

## Deviations from Plan

**1. [Rule 1 - Plan error] Helper assertion for pre-release `base_version`.** The plan's verify one-liner asserts
`base_version('1.0.0-rc2') == '1.0.0'`, which contradicts its own behavior list ("leaves a pre-release suffix intact")
and `validate-versions.sh` (pre-release build.yaml equals config). Implemented as the behavior list says
(`'1.0.0-rc2'` stays); the assertion was run with that expectation.

**2. [Rule 3 - Blocking] ntfy/tests/js/views_manage.test.mjs** also asserted the harness value `2.36.0-0`
(`/Version\s*2\.36\.0-0/`). Changed to `2.36.0.1` in the ntfy commit, since the plan changed the shared harness fixture.

**3. Provider co-bump fix** is the planned fix (see above); noted here because it is a behavior change in the tool.

**4. Worktree base.** The worktree HEAD was the allowed alternate base 50683d0, not e02f306 (the plan commit). The PLAN.md
was materialized untracked from e02f306; it is not committed, as instructed.

## Notes

- **No tags were created.** `internal/check-version-tags.sh` will report 17 missing release tags on push (advisory only);
  create them with `make release` or manually when shipping.
- **17 Docker image rebuilds in CI will start when this is pushed** (user accepted). Nothing was pushed.
- Consumers deliberately left unchanged (opaque strings or unaffected): auto-update.yml, base-image-update.yml, build.yml,
  refresh-pins.yml, verify-image-availability.sh logic, dispatch-builds.sh, Makefile, the `bashio::app.version` consumers,
  the shared admin-ui lib (`isVersion` accepts `v2.38.3.1`), internal/sync-admin-ui.py, validate-addon-config.py,
  haos-monitor tests and admin-ui demo/gallery strings, spike-litellm-secret-schema.sh, and docs that name real historic
  dash versions.
- The Dockerfile edit (marketplace-repo-proxy) is a comment only: no local `docker build` required.

## Unexpected findings

- `ntfy/CHANGELOG.md` entry says "No functional change" for the version-format part and then lists the top bar change;
  wording is slightly redundant but accurate (scheme change vs GUI change).
- prettier re-wrapped long CHANGELOG/doc lines on the first `pre-commit run`; a second run was clean (expected).

## Known Stubs

None.

## Self-Check: PASSED

All six commits are ancestors of HEAD (`git rev-list --count 50683d0..HEAD` = 6), tree clean apart from the untracked
`.planning/quick/...` directory, no tags at HEAD, no `Co-Authored-By` in any commit.

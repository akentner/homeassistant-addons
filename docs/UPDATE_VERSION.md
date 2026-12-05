# Version Update Tool

Single source of truth for the `internal/update-version.py` script and its conventions. If you find yourself reaching
for `sed` to edit a version anywhere in an addon's `config.yaml`, `build.yaml`, or `README.md` — stop, use the tool.

## What the tool does

The script keeps three files in sync and creates the matching git tag:

| File          | Field updated            | Example              |
| ------------- | ------------------------ | -------------------- |
| `config.yaml` | top-level `version:`     | `version: "1.0.0.2"` |
| `build.yaml`  | nested `args.VERSION`    | `VERSION: "1.0.0"`   |
| `README.md`   | shield badge + tree link | `v1.0.0`             |

After updating files, it **creates and pushes the git tag `<addon>/v<config_version>`** (counter included) by default —
but only once the working tree for these three files is clean (i.e. the version bump is already committed, or this run
made no changes because the files already matched the target). If the files it just wrote are still uncommitted, it
defers tagging and tells you to commit first, then re-run. See [Commit-before-tag ordering](#commit-before-tag-ordering)
for why, and [Git tag format](#git-tag-format) below for the tag format itself.

## Commit-before-tag ordering

`git tag` always points at whatever commit is currently `HEAD`. The three file edits above happen in the same invocation
as the tag step but only produce **uncommitted working-tree changes** — not a commit. If the tool tagged unconditionally
right after writing the files, the tag would point at HEAD as it was _before_ this run, i.e. a commit that does **not**
yet contain the version bump.

This bit this repo twice for real in one day (2026-09-27, `260927-r2j` and `260927-vbk` quick tasks): an annotated tag
was created and pushed against a commit whose `config.yaml` still read the OLD version, and had to be manually deleted
and recreated after the fact.

The tool checks `git status --porcelain` scoped to exactly `config.yaml`/`build.yaml`/`README.md` (and, for
`terraform-bridge`, the co-located Provider's `build.yaml`) before tagging:

- **Dirty** (these files have uncommitted changes): tagging is deferred. The tool prints a message telling you to commit
  the version bump first, then re-run `make update-version` — the re-run is a no-op for the file edits (they already
  match the target) and, with a clean tree, proceeds straight to a correct tag.
- **Clean** (either you already committed, or this run made no file changes because the target version was already in
  place): tagging proceeds immediately, since HEAD now provably holds the version the tag names.

Practical effect: a bump-then-tag flow now needs two steps, not one:

```bash
make update-version ADDON=<addon-name> VERSION=<X.Y.Z.N>
git add <addon-name> && git commit -m "chore: update <addon-name> to v<X.Y.Z.N>"
make update-version ADDON=<addon-name> VERSION=<X.Y.Z.N>   # no-op file-wise, now tags HEAD correctly
```

## Choosing the right `VERSION=` value

The format of the input determines the bump category. Pick wrong and the tool will silently do the wrong thing:

- `X.Y.Z` — **resets the counter to `.0`** (e.g. `1.0.0.2` → `1.0.1.0` for an upstream bump). Use for an upstream
  binary/library update, a new feature, or breaking change (SemVer). This is also what the auto-update bot passes.
- `X.Y.Z.N` — **writes the counter as given** (e.g. `1.0.0.1` → `1.0.0.2`). Use for a local-only change
  (Dockerfile-only, ConfigFlow-only, DOCS-only).
- `X.Y.Z-{alpha|beta|rc}N` — pre-release. `build.yaml` carries the matching suffix too.
- The old dash counter (for example `1.0.0-2`) is **rejected** with an error; the counter is a dotted fourth part now.

⚠️ **Critical:** passing a plain `X.Y.Z` for an addon whose `config.yaml` is already at `X.Y.Z.N` with N above 0 resets
the counter to `.0` and yields a version **lower** than the installed one (`1.0.0.2` → `1.0.0.0`), so Home Assistant
offers no update. If you want to keep counting (the common case for local-only fixes after a SemVer release), always
pass the full `X.Y.Z.N`.

## Version format and why

`config.yaml` carries `X.Y.Z.N`; `build.yaml` and the README badges stay at the plain `X.Y.Z`. The fourth part (the
counter, historically called "subpatch") counts add-on-only fixes and resets to `.0` when the upstream version changes.

Home Assistant orders versions with AwesomeVersion. The old dash form is parsed with the SEMVER strategy, which cannot
order a two-digit counter: measured in HA templates, `1.3.3-19 > 1.3.3-15` is False (and so are `<` and `==`). The
Supervisor reports an update, but `update.<addon>_update` stays `off`. The dotted four-part form is parsed with the
SIMPLEVER strategy and orders correctly: `1.3.3.16 > 1.3.3-15`, `1.3.4.0 > 1.3.3-15` and `1.3.3.100 > 1.3.3.99` are all
True. `1.3.3.0 > 1.3.3-15` was not tested in HA, which is why the migration continued the counter instead of resetting
it.

**Migration note.** All add-ons were converted on 2026-12-06 with `make update-version`, the counter continued
(`1.3.3-19` became `1.3.3.20`, `0.4.0-0` became `0.4.0.1`); `build.yaml` and the README badges were not touched. Old
tags with a dash counter stay valid history.

## Concrete examples

```bash
# Upstream release / SemVer bump: resets the counter to .0
make update-version ADDON=<addon-name> VERSION=1.7.2

# Local-only fix / subpatch bump: pass the full X.Y.Z.N — the counter is written as given
make update-version ADDON=<addon-name> VERSION=1.0.0.2

# Subpatch bump without touching the git tag (e.g. iterating locally; tag is pushed later)
make update-version ADDON=<addon-name> VERSION=1.0.0.2 NO_TAG=yes NO_PUSH=yes

# With GitHub release verification (head-checks that v1.7.2 exists on GitHub first)
make update-version ADDON=<addon-name> VERSION=1.7.2 CHECK_RELEASE=yes

# Skip tag creation entirely (e.g. emergency patch; tag must be created/pushed manually)
make update-version ADDON=<addon-name> VERSION=1.7.2 NO_TAG=yes

# Dry-run (shows what would change without modifying files)
# IMPORTANT: --dry-run MUST go to the script directly. `make ... --dry-run` is broken
# because make intercepts --dry-run and exits without invoking the script.
./internal/update-version.py <addon-name> 1.7.2 --dry-run
#                                                     ^^^^^^^^^^ pass to the script, NOT to make
```

## Git tag format

Tag format is `<addon>/v<config_version>` — the counter is included so the git tag uniquely identifies the release,
matching the OCI image tag (`CONFIG_VERSION`) that the build workflow publishes. See
`.github/workflows/_build-template.yml:75-78`.

Examples:

- `coding-assistants/v1.0.0.3` — counter included (current standard)
- `coding-assistants/v1.0.0` — legacy format without a counter, still accepted by the pre-push hook for backwards
  compatibility

Old tags with a dash counter (for example `coding-assistants/v1.0.0-2`) stay valid history; the tool never creates them
any more.

The tag is created and pushed to `origin` by default. If you skip with `NO_TAG=yes` or `NO_PUSH=yes`, you must create
and push the tag later — without it, the HA supervisor refresh sees the new version in the store but the image at
`ghcr.io` does not exist → 404 → "Unknown error, see supervisor logs".

## Pre-push hook

A pre-push hook (`internal/check-version-tags.sh`, installed by `make init`) verifies that any addon whose
`config.yaml`/`build.yaml` is being pushed has a matching `<addon>/v<config_version>` tag locally or on origin. For
backwards compatibility the hook also accepts the legacy `<addon>/v<build_version>` format (no counter) so older addons
don't break their pushes during the transition. Add-ons on the explicit `LOCAL_BUILD_ADDONS` allowlist in the script —
currently `iac-runner` and `terraform-bridge` — are exempt: they are built locally by the Supervisor from their
Dockerfile and never pulled from ghcr.io, so the 404-on-update the hook guards against cannot occur. An entry is removed
from the allowlist once its add-on declares a top-level `image:` key; if an allowlisted add-on declares `image:` anyway,
the hook prints a warning naming `LOCAL_BUILD_ADDONS` and enforces the tag requirement regardless instead of skipping
it. Bypass with `git push --no-verify` only in emergencies.

Tag lookup chain (in order):

1. Local `refs/tags/<tag>` (after `git fetch --tags`)
2. Local `refs/remotes/origin/<tag>`
3. Network fallback: `git ls-remote origin refs/tags/<tag>`

The script's `create_and_push_tag` uses the same chain and skips creation (never force-pushes) if the tag exists
anywhere. Force-push would re-associate an existing tag with a different commit and publish the wrong image.

## No-op behaviour

If `config.yaml` is already at the target version, the script is a no-op (prints warnings, exits 0). This is the
canonical way to **confirm** a subpatch bump — the manual-editing instruction is deprecated; prefer the tool even for
subpatch-only changes so the bump is recorded the same way as a SemVer bump.

A no-op run against an already-clean working tree is also exactly how the tool creates the tag on a second invocation —
see [Commit-before-tag ordering](#commit-before-tag-ordering).

## Cross-artifact bumping (terraform-bridge)

When bumping `terraform-bridge`, the script also touches `terraform-provider-homeassistant/build.yaml`'s `VERSION` field
with the same `X.Y.Z`. The Provider has no `config.yaml`, no `README.md`, and no git tag of its own — it's a co-located
Go module, not a separately-released add-on. Both Bridge and Provider share one release cycle.

## Worked example — subpatch bump (the common case after a SemVer release)

```bash
# Edit code in coding-assistants/ (Dockerfile, run.sh, DOCS.md, …)

# Confirm the bump without touching the tag yet
make update-version ADDON=coding-assistants VERSION=1.0.0.2 NO_TAG=yes NO_PUSH=yes

# Commit the version-bump files BEFORE tagging -- git tag always points at
# HEAD, and HEAD is still the pre-bump commit until this commit lands.
git add coding-assistants && git commit -m "chore: update coding-assistants to v1.0.0.2"

# When ready to ship:
./internal/update-version.py coding-assistants 1.0.0.2
# → files already match target (no-op)
# → working tree for these files is now clean, so it's safe to tag
# → creates local tag coding-assistants/v1.0.0.2
# → pushes tag to origin

# The tag push builds NOTHING. build.yml fires on a push to main touching
# anything inside an add-on directory, so it is the commit of the version
# files that publishes the image at ghcr.io/.../1.0.0.2. (A source-only
# change -- run.sh, a *.py helper, Go sources -- rebuilds it too.)
```

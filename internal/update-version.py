#!/usr/bin/env python3
"""
Update Add-on Version Script
Automatically updates version numbers across all required files for a Home Assistant Add-on.
"""
import re
import sys
import argparse
from pathlib import Path
from typing import Tuple


def is_prerelease(version: str) -> bool:
    """Return True if version has a pre-release suffix (alpha/beta/rc)."""
    return bool(re.search(r'-(alpha|beta|rc)[0-9]+$', version))


def has_subpatch(version: str) -> bool:
    """Return True if version carries an explicit numeric counter (the four-part X.Y.Z.N)."""
    return re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+', version) is not None


def base_version(version: str) -> str:
    """Strip the numeric counter (.N); leave a pre-release suffix intact."""
    return re.sub(r'^([0-9]+\.[0-9]+\.[0-9]+)\.[0-9]+$', r'\1', version)


def update_config_yaml(addon_dir: Path, new_version: str, dry_run: bool = False) -> Tuple[bool, str, str]:
    """Update version in config.yaml

    Returns:
        (success, old_version, new_version)
    """
    config_file = addon_dir / "config.yaml"
    if not config_file.exists():
        print(f"❌ {config_file} not found")
        return False, "", ""

    try:
        with open(config_file, 'r') as f:
            content = f.read()

        # Pattern: version: "X.Y.Z.N" (stable) or "X.Y.Z-{alpha|beta|rc}N" (pre-release).
        # The last alternative is the old dash counter X.Y.Z-N. TRANSITION-LEGACY: it is read-side only
        # (so the tool can find an old file and rewrite it), never written, never accepted as input, and
        # is removed by the conversion commit.
        pattern = (r'^(\s*version:\s*["\'])([0-9]+\.[0-9]+\.[0-9]+'
                   r'(?:\.[0-9]+|-(?:alpha|beta|rc)[0-9]+|-[0-9]+))(["\'].*?)$')
        match = re.search(pattern, content, flags=re.MULTILINE)

        if not match:
            print(f"⚠️  No version found in {config_file}")
            return False, "", ""

        old_version = match.group(2)
        # Pre-release and explicit counter (X.Y.Z.N) are written as-is; plain X.Y.Z gets .0
        new_version_full = new_version if (is_prerelease(new_version) or has_subpatch(new_version)) else f"{new_version}.0"

        new_content = re.sub(
            pattern,
            f'\\g<1>{new_version_full}\\g<3>',
            content,
            flags=re.MULTILINE
        )

        if new_content != content:
            if not dry_run:
                with open(config_file, 'w') as f:
                    f.write(new_content)
            print(f"✅ {'Would update' if dry_run else 'Updated'} {config_file.name}: {old_version} → {new_version_full}")
            return True, old_version, new_version_full
        else:
            print(f"⚠️  No changes needed in {config_file}")
            return False, old_version, new_version_full

    except Exception as e:
        print(f"❌ Error updating {config_file}: {e}")
        return False, "", ""


def update_build_yaml(addon_dir: Path, new_version: str, dry_run: bool = False) -> Tuple[bool, str, str]:
    """Update VERSION in build.yaml

    Returns:
        (success, old_version, new_version)
    """
    build_file = addon_dir / "build.yaml"
    if not build_file.exists():
        print(f"❌ {build_file} not found")
        return False, "", ""

    try:
        with open(build_file, 'r') as f:
            content = f.read()

        # Pattern: VERSION: "X.Y.Z" (stable) or "X.Y.Z-{alpha|beta|rc}N" (pre-release)
        pattern = r'^(\s*VERSION:\s*["\'])([0-9]+\.[0-9]+\.[0-9]+(?:-(?:alpha|beta|rc)[0-9]+)?)(["\'].*?)$'
        match = re.search(pattern, content, flags=re.MULTILINE)

        if not match:
            print(f"⚠️  No VERSION found in {build_file}")
            return False, "", ""

        old_version = match.group(2)
        build_ver = base_version(new_version)  # build.yaml never carries the subpatch

        new_content = re.sub(
            pattern,
            f'\\g<1>{build_ver}\\g<3>',
            content,
            flags=re.MULTILINE
        )

        if new_content != content:
            if not dry_run:
                with open(build_file, 'w') as f:
                    f.write(new_content)
            print(f"✅ {'Would update' if dry_run else 'Updated'} {build_file.name}: {old_version} → {build_ver}")
            return True, old_version, build_ver
        else:
            print(f"⚠️  No changes needed in {build_file}")
            return False, old_version, build_ver

    except Exception as e:
        print(f"❌ Error updating {build_file}: {e}")
        return False, "", ""


def update_readme_md(addon_dir: Path, new_version: str, dry_run: bool = False) -> Tuple[bool, list]:
    """Update version badges and links in README.md

    Returns:
        (success, list of changes)
    """
    readme_file = addon_dir / "README.md"
    if not readme_file.exists():
        print(f"❌ {readme_file} not found")
        return False, []

    try:
        with open(readme_file, 'r') as f:
            content = f.read()

        original_content = content
        changes = []

        readme_ver = base_version(new_version)  # README never shows the subpatch
        # shields.io uses "--" to represent "-" in badge text
        badge_version = readme_ver.replace('-', '--') if is_prerelease(readme_ver) else readme_ver
        # Update Shields.io badge: [release-shield]: https://img.shields.io/badge/version-vX.Y.Z-COLOR.svg
        shield_pattern = r'(\[release-shield\]:\s*https://img\.shields\.io/badge/version-v)([0-9]+\.[0-9]+\.[0-9]+(?:--(?:alpha|beta|rc)[0-9]+)?)(-\w+\.svg)'
        shield_match = re.search(shield_pattern, content)
        if shield_match:
            old_shield_version = shield_match.group(2).replace('--', '-')
            content = re.sub(shield_pattern, f'\\g<1>{badge_version}\\g<3>', content)
            changes.append(f"Badge: v{old_shield_version} → v{readme_ver}")

        # Update release tree links: [release]: https://github.com/akentner/homeassistant-addons/tree/vX.Y.Z
        release_pattern = r'(\[release\]:\s*https://github\.com/akentner/homeassistant-addons/tree/v)([0-9]+\.[0-9]+\.[0-9]+(?:-(alpha|beta|rc)[0-9]+)?)'
        release_match = re.search(release_pattern, content)
        if release_match:
            old_release_version = release_match.group(2)
            content = re.sub(release_pattern, f'\\g<1>{readme_ver}', content)
            changes.append(f"Release link: v{old_release_version} → v{readme_ver}")

        if content != original_content:
            if not dry_run:
                with open(readme_file, 'w') as f:
                    f.write(content)
            print(f"✅ {'Would update' if dry_run else 'Updated'} {readme_file.name}:")
            for change in changes:
                print(f"   • {change}")
            return True, changes
        else:
            print(f"⚠️  No changes needed in {readme_file.name} (already at target version)")
            return False, []

    except Exception as e:
        print(f"❌ Error updating {readme_file}: {e}")
        return False, []


def validate_version_format(version: str) -> bool:
    """Validate version: X.Y.Z, X.Y.Z.N (stable) or X.Y.Z-{alpha|beta|rc}N (pre-release).

    fullmatch (not match with `$`) so a trailing newline can never reach the written file.
    """
    pattern = r'[0-9]+\.[0-9]+\.[0-9]+(?:\.[0-9]+|-(?:alpha|beta|rc)[0-9]+)?'
    return re.fullmatch(pattern, version) is not None


def check_github_release(version: str, addon_name: str) -> bool:
    """Check if the GitHub release exists (optional check)"""
    try:
        import urllib.request
        url = f"https://github.com/akentner/{addon_name}/releases/tag/v{version}"
        print(f"   Checking: {url}")
        req = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(req, timeout=10) as response:
            return response.status == 200
    except Exception as e:
        print(f"   ⚠️  Could not verify release: {e}")
        return False


def files_have_uncommitted_changes(paths: list) -> bool:
    """Return True if any of the given paths carry uncommitted changes in git.

    Scoped to exactly these paths via `git status --porcelain -- <paths>` so the
    check is blind to any OTHER unrelated dirty file elsewhere in the working
    tree (e.g. an in-progress edit to a different add-on). Nonexistent paths are
    skipped rather than passed to git, which would otherwise report them as
    untracked-and-therefore-dirty for the wrong reason.
    """
    import subprocess

    existing = [str(p) for p in paths if p.exists()]
    if not existing:
        return False
    result = subprocess.run(
        ["git", "status", "--porcelain", "--"] + existing,
        capture_output=True, text=True
    )
    return bool(result.stdout.strip())


def create_and_push_tag(version: str, addon_name: str, push: bool = True, dry_run: bool = False) -> bool:
    """Create an annotated git tag for the new version and push it to origin.

    Tag format is '<addon>/v<version>' (e.g. 'authentik/v2026.8.0.1'). The tag names the
    release; it is not what builds the image. One workflow, build.yml, builds every
    add-on, and its triggers must not be conflated with this tag:

    - paths: on a push to main touching anything inside an add-on directory
      - so it is the COMMIT of the version files that builds, never this tag.
    - tags: no such trigger exists any more, for any add-on, anywhere.

    So pushing this tag creates no workflow run at all. What the tag IS: the release
    marker internal/check-version-tags.sh reports on, and the ref a GitHub Release for
    '<addon>/v<version>' hangs off. See .github/RELEASE.md.

    Returns True on success.
    """
    import subprocess

    tag = f"{addon_name}/v{version}"
    message = f"{addon_name}: {version}"

    if dry_run:
        print(f"🏷️  [DRY RUN] Would create tag: {tag}")
        if push:
            print(f"   [DRY RUN] Would push: git push origin {tag}")
        return True

    existing_local = subprocess.run(
        ["git", "rev-parse", "--verify", f"refs/tags/{tag}"],
        capture_output=True, text=True
    )
    # Check origin for the tag. refs/remotes/origin/<tag> is only populated after
    # `git fetch --tags`, so fall back to ls-remote which queries the registry.
    existing_remote_ref = subprocess.run(
        ["git", "rev-parse", "--verify", f"refs/remotes/origin/{tag}"],
        capture_output=True, text=True
    )
    existing_remote_ls = subprocess.run(
        ["git", "ls-remote", "--exit-code", "--tags", "origin", f"refs/tags/{tag}"],
        capture_output=True, text=True
    )
    remote_exists = existing_remote_ref.returncode == 0 or existing_remote_ls.returncode == 0
    if existing_local.returncode == 0 or remote_exists:
        source = "locally" if existing_local.returncode == 0 else "on origin"
        print(f"⚠️  Tag {tag} already exists {source} — skipping create (won't force-push)")
        # If the tag exists locally but not on origin, push it; if it's only on
        # origin there's nothing to do. Force-push is intentionally avoided —
        # it would re-associate an existing tag with a different commit,
        # which is wrong (the build workflow fires on tag push and would publish
        # the wrong image).
        if push and existing_local.returncode == 0 and not remote_exists:
            push_result = subprocess.run(
                ["git", "push", "origin", tag],
                capture_output=True, text=True
            )
            if push_result.returncode != 0:
                print(f"❌ Failed to push existing tag: {push_result.stderr.strip()}")
                return False
            print(f"🚀 Pushed existing tag: {tag}")
        return True

    create_result = subprocess.run(
        ["git", "tag", "-a", tag, "-m", message],
        capture_output=True, text=True
    )
    if create_result.returncode != 0:
        print(f"❌ Failed to create tag {tag}: {create_result.stderr.strip()}")
        return False
    print(f"🏷️  Created tag: {tag} ({message})")

    if not push:
        return True

    push_result = subprocess.run(
        ["git", "push", "origin", tag],
        capture_output=True, text=True
    )
    if push_result.returncode != 0:
        print(f"❌ Failed to push tag {tag}: {push_result.stderr.strip()}")
        print(f"   Tag exists locally — push manually with: git push origin {tag}")
        return False
    print(f"🚀 Pushed tag: {tag}")
    print("   The tag is a release marker and builds nothing. The image is published by")
    print("   build.yml from the version-bump commit, by internal/dispatch-builds.sh, or")
    print("   by an explicit workflow_dispatch. See .github/RELEASE.md.")
    return True


def main():
    parser = argparse.ArgumentParser(
        description='Update add-on version across all files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s fritz-callmonitor2mqtt 1.7.2        # config: 1.7.2.0 (counter reset)
  %(prog)s fritz-callmonitor2mqtt 1.7.2.1      # config: 1.7.2.1 (add-on-only fix, counter as given)
  %(prog)s fritz-callmonitor2mqtt 1.7.2 --check-release
  %(prog)s fritz-callmonitor2mqtt 1.7.2 --dry-run
  %(prog)s fritz-callmonitor2mqtt 1.7.2 --no-tag   # update files only, no tag
        """
    )
    parser.add_argument('addon_name', help='Name of the add-on directory (e.g., fritz-callmonitor2mqtt)')
    parser.add_argument('new_version', help='New version number (e.g., 1.7.2 or 1.7.2.1)')
    parser.add_argument('--check-release', action='store_true', help='Check if GitHub release exists')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be changed without making changes')
    parser.add_argument('--no-tag', dest='no_tag', action='store_true',
                        help='Skip creating and pushing the <addon>/v<version> tag (default: tag is created and pushed)')
    parser.add_argument('--no-push', dest='no_push', action='store_true',
                        help='Create the tag locally but do not push it to origin')

    args = parser.parse_args()

    # Validate version format
    if not validate_version_format(args.new_version):
        print(f"❌ Invalid version format: {args.new_version}")
        print("   Stable:      X.Y.Z            (e.g., 1.7.2)    → config: 1.7.2.0")
        print("                X.Y.Z.N          (e.g., 1.7.2.1)  → config: 1.7.2.1")
        print("   Pre-release: X.Y.Z-alphaN     (e.g., 1.0.0-alpha9)")
        print("                X.Y.Z-betaN      (e.g., 2.0.0-beta1)")
        print("                X.Y.Z-rcN        (e.g., 1.5.0-rc2)")
        if re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+-[0-9]+', args.new_version):
            print("   Note: the counter is now a dotted fourth part (X.Y.Z.N), not a dash suffix.")
        return 1

    # Find add-on directory
    addon_dir = Path(args.addon_name)
    if not addon_dir.exists() or not addon_dir.is_dir():
        print(f"❌ Add-on directory not found: {addon_dir}")
        return 1

    if not (addon_dir / "config.yaml").exists():
        print(f"❌ Not a valid add-on directory (no config.yaml): {addon_dir}")
        return 1

    print(f"🔄 {'[DRY RUN] ' if args.dry_run else ''}Updating {args.addon_name} to version {args.new_version}")
    print()

    # Optional: Check if GitHub release exists
    if args.check_release:
        print("🔍 Checking if GitHub release exists...")
        if check_github_release(args.new_version, args.addon_name):
            print(f"✅ GitHub release v{args.new_version} found")
        else:
            print(f"⚠️  GitHub release v{args.new_version} not found or not accessible")
            if not args.dry_run:
                response = input("Continue anyway? [y/N]: ")
                if response.lower() != 'y':
                    print("❌ Aborted")
                    return 1
        print()

    success_count = 0
    total_files = 3

    # Use distinct variable names so the tag (created later from config_new)
    # carries the subpatch-suffixed config version, not the build.yaml base.
    # The git tag should match the OCI image tag (CONFIG_VERSION in the build
    # workflow), and image tags include subpatch — so do the git tags.
    config_success, config_old, config_new = update_config_yaml(addon_dir, args.new_version, args.dry_run)
    if config_success:
        success_count += 1

    build_success, build_old, build_new = update_build_yaml(addon_dir, args.new_version, args.dry_run)
    if build_success:
        success_count += 1

    readme_success, readme_changes = update_readme_md(addon_dir, args.new_version, args.dry_run)
    if readme_success:
        success_count += 1

    # config_new is the ONLY source of the git tag (see the comment at the
    # update_*() calls above). update_config_yaml returns "" for it when
    # config.yaml has no matching `version:` line or the read raised, and the
    # tag paths below never checked: that produced — and PUSHED — the tag
    # "<addon>/v", which triggers the per-add-on build workflow. Refuse instead.
    if not config_new:
        print(f"❌ Could not determine the config.yaml version for {args.addon_name} — refusing to tag")
        print("   Fix the `version:` line in config.yaml, then re-run.")
        return 1

    # ── Cross-artifact Provider bump (TOFU-03: Bridge+Provider share one release cycle) ──
    # When the addon being bumped is terraform-bridge, also touch
    # terraform-provider-homeassistant/build.yaml's VERSION field with the
    # same X.Y.Z. Provider has no config.yaml, no README, and no git tag of
    # its own — it's a co-located Go module, not a separately-released add-on.
    if args.addon_name == "terraform-bridge":
        provider_dir = Path("terraform-provider-homeassistant")
        provider_build = provider_dir / "build.yaml"
        if provider_build.exists():
            ok, old_pv, new_pv = update_build_yaml(
                provider_dir, args.new_version, dry_run=args.dry_run
            )
            # "No changes needed" returns ok=False with old == new (non-empty): the
            # Provider already matches, which is success. Only empty strings are a failure.
            already_matching = bool(old_pv) and old_pv == new_pv
            if ok:
                print(
                    f"   • Co-located Provider bumped: "
                    f"terraform-provider-homeassistant/build.yaml {old_pv} → {new_pv}"
                )
            elif already_matching:
                print(f"   • Co-located Provider already at {new_pv}")
            else:
                print(
                    f"⚠️  Failed to bump Provider build.yaml — Bridge and Provider are out of sync. "
                    f"Run validate-versions to confirm and fix manually."
                )
                return 1
        else:
            print(
                f"ℹ️  terraform-provider-homeassistant/build.yaml not found; "
                f"skipping Provider bump (post-Phase-9 repo state)."
            )

    print()
    print(f"📊 {'Would update' if args.dry_run else 'Updated'} {success_count}/{total_files} files")

    # Tag creation is independent of how many files needed updating. Subpatch-only
    # bumps only touch config.yaml (build.yaml/README stay on the same SemVer), and
    # no-op confirmations shouldn't silently drop the tag request.
    if args.dry_run:
        if not args.no_tag:
            # Use config_new (with subpatch) so the tag matches the OCI image tag
            # the build workflow publishes. See comment at the update_*() calls
            # above for why this is the canonical source.
            print(f"\n🏷️  Would also create and push tag {args.addon_name}/v{config_new}")
        return 0

    if success_count == total_files:
        print("🎉 All files updated successfully!")
    elif success_count == 0:
        print("✅ Already at target version — confirming tag")
    else:
        print(f"ℹ️  {success_count}/{total_files} files needed updating (others already matched target)")

    # `git tag` always points at HEAD. The edits above are still UNCOMMITTED
    # working-tree changes at this point in the same invocation, so tagging
    # unconditionally here would tag the PRE-bump commit — a tag that lies
    # about which commit actually holds the version it names. This happened
    # for real, twice, in one day (260927-r2j, 260927-vbk quick tasks): an
    # annotated tag was created+pushed against a commit whose config.yaml
    # still read the OLD version, and had to be manually deleted and
    # recreated. Refuse instead of guessing: if the exact files this script
    # writes are still dirty, defer tagging. A caller who commits and
    # re-runs lands in the success_count == 0 branch above with a clean
    # tree, so the tag path below then correctly tags HEAD.
    tag_action = "skipped_no_tag"
    if not args.no_tag:
        version_file_paths = [addon_dir / "config.yaml", addon_dir / "build.yaml", addon_dir / "README.md"]
        if args.addon_name == "terraform-bridge":
            version_file_paths.append(Path("terraform-provider-homeassistant") / "build.yaml")

        if files_have_uncommitted_changes(version_file_paths):
            tag_action = "skipped_dirty"
            print()
            print("⚠️  Version files changed but not yet committed — refusing to tag the wrong commit.")
            print(f"   Commit them first: git add {args.addon_name} && git commit -m 'chore: update {args.addon_name} to v{args.new_version}'")
            print(f"   Then re-run to create the tag against the correct commit:")
            print(f"   make update-version ADDON={args.addon_name} VERSION={args.new_version}")
            print("   (the re-run is a no-op for the file edits themselves — they already match the")
            print("    target — and will correctly tag HEAD once the working tree is clean)")
        else:
            print()
            print("🏷️  Creating and pushing git tag...")
            tag_ok = create_and_push_tag(
                config_new,
                args.addon_name,
                push=not args.no_push,
                dry_run=False,
            )
            if not tag_ok:
                print()
                print("⚠️  Tag push failed — push manually:")
                print(f"   git push origin {args.addon_name}/v{config_new}")
                return 1
            tag_action = "created"

    print("\n💡 Next steps:")
    print("   • Run 'make validate-versions' to verify")
    print("   • Run 'make check-all' for full validation")
    print(f"   • Commit: git add {args.addon_name} && git commit -m 'chore: update {args.addon_name} to v{args.new_version}'")
    if tag_action == "created":
        print(f"   • Push:  git push origin main {args.addon_name}/v{config_new}")
    elif tag_action == "skipped_dirty":
        print(f"   • Push:  git push origin main   (tag deferred until the working tree is clean — see above; "
              f"re-run make update-version ADDON={args.addon_name} VERSION={args.new_version} after committing to create it)")
    else:
        # args.no_tag was passed deliberately, so do not suggest pushing a tag that does not exist.
        print(f"   • Push:  git push origin main   (tag skipped; release with: "
              f"make update-version ADDON={args.addon_name} VERSION={args.new_version})")
    return 0


if __name__ == '__main__':
    sys.exit(main())

"""Validate Home Assistant add-on config.yaml files against the HA schema rules."""

import argparse
import sys
from pathlib import Path

import yaml

# Register Home Assistant custom YAML tags as scalar placeholders so the
# validator can parse add-on configs that reference !secret / !include / !env_var.
# HA Supervisor resolves these at install time; for schema validation we only
# care that the structure parses and the declared keys are present.
def _ha_custom_tag(loader: yaml.Loader, _suffix: yaml.Node) -> str:
    return ""


for _tag in ("!secret", "!include", "!env_var", "!include_dir_named", "!include_dir_list"):
    yaml.UnsafeLoader.add_constructor(_tag, _ha_custom_tag)

VALID_ARCH = {"aarch64", "amd64", "armhf", "armv7", "i386"}
VALID_STARTUP = {"application", "initialize", "system", "once", "services"}
VALID_BOOT = {"auto", "manual", "manual_only"}
VALID_MAP_TYPES = {
    "addon_config",
    "all_app_configs",
    "app_config",
    "backup",
    "config",
    "data",
    "homeassistant_config",
    "local_apps",
    "media",
    "share",
    "ssl",
}
REQUIRED_FIELDS = {"name", "version", "slug", "description", "arch", "startup", "boot"}


def validate_config(path: Path) -> list[str]:
    """Validate a single config.yaml and return a list of error messages."""
    errors: list[str] = []

    try:
        with path.open() as f:
            config = yaml.load(f, Loader=yaml.UnsafeLoader)  # noqa: S506 — unsafe needed for HA !secret tags
    except yaml.YAMLError as e:
        return [f"{path}: YAML parse error: {e}"]

    if not isinstance(config, dict):
        return [f"{path}: config.yaml is not a mapping"]

    # Required fields
    for field in REQUIRED_FIELDS:
        if field not in config:
            errors.append(f"{path}: missing required field '{field}'")

    # arch: must be a list of known values
    arch = config.get("arch")
    if isinstance(arch, list):
        for value in arch:
            if value not in VALID_ARCH:
                errors.append(f"{path}: unknown arch value '{value}' (valid: {sorted(VALID_ARCH)})")
    elif arch is not None:
        errors.append(f"{path}: 'arch' must be a list")

    # startup / boot: known enum values
    startup = config.get("startup")
    if startup is not None and startup not in VALID_STARTUP:
        errors.append(f"{path}: invalid startup '{startup}' (valid: {sorted(VALID_STARTUP)})")

    boot = config.get("boot")
    if boot is not None and boot not in VALID_BOOT:
        errors.append(f"{path}: invalid boot '{boot}' (valid: {sorted(VALID_BOOT)})")

    # ports: values must be int (host port number), not string
    ports = config.get("ports")
    if isinstance(ports, dict):
        for mapping, value in ports.items():
            if value is not None and not isinstance(value, int):
                errors.append(
                    f"{path}: ports['{mapping}'] must be an integer (host port) or null, "
                    f"got {type(value).__name__} '{value}'"
                )

    # map: each entry must have a valid 'type'
    map_entries = config.get("map")
    if isinstance(map_entries, list):
        for entry in map_entries:
            if isinstance(entry, dict):
                map_type = entry.get("type")
                if map_type is not None and map_type not in VALID_MAP_TYPES:
                    errors.append(
                        f"{path}: map entry type '{map_type}' is not valid "
                        f"(valid: {sorted(VALID_MAP_TYPES)})"
                    )

    return errors


def main() -> int:
    """Entry point."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "dirs",
        nargs="*",
        help="Add-on directories to validate (default: auto-discover from cwd)",
    )
    args = parser.parse_args()

    if args.dirs:
        config_files = [Path(d) / "config.yaml" for d in args.dirs]
    else:
        # Recursive scan to depth 2 so nested add-ons under `tools/`
        # (e.g. `tools/test-addon/`, the Phase 14 verify suite's live
        # test target) are auto-discovered alongside top-level add-ons.
        #
        # The definition this site implements is "must pass config-schema
        # validation" -- the wider of the repo's two deliberate definitions
        # of "add-on". The Makefile's validate-addons target implements the
        # narrower "is a shipped add-on" on purpose and stays at depth 1,
        # because tools/test-addon/ is nested precisely so it is not
        # advertised as a repository add-on. Two deliberate definitions,
        # both correct -- do not unify them.
        config_files = sorted(
            d / "config.yaml"
            for d in Path(".").iterdir()
            if d.is_dir() and (d / "config.yaml").exists() and (d / "build.yaml").exists()
        ) + sorted(
            nested / "config.yaml"
            for top in Path(".").iterdir()
            if top.is_dir() and top.name == "tools"
            for nested in top.iterdir()
            if nested.is_dir() and (nested / "config.yaml").exists() and (nested / "build.yaml").exists()
        )

    if not config_files:
        print("No add-on config.yaml files found, skipping.", flush=True)
        return 0

    all_errors: list[str] = []
    for config_file in sorted(config_files):
        if not config_file.exists():
            print(f"WARNING: {config_file} not found, skipping.", flush=True)
            continue
        errors = validate_config(config_file)
        all_errors.extend(errors)

    if all_errors:
        print("Add-on config validation FAILED:", flush=True)
        for error in all_errors:
            print(f"  {error}", flush=True)
        return 1

    print("Add-on config validation passed.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

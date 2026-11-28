"""config.yaml map: the add-on folder must be mounted at /addon_config, where the code looks for age.key."""

from __future__ import annotations

from pathlib import Path

import yaml

from app.providers.sops import DEFAULT_AGE_KEY_FILE

ADDON = Path(__file__).resolve().parents[2]
MAP = yaml.safe_load((ADDON / "config.yaml").read_text())["map"]


def test_addon_config_is_mounted_at_addon_config():
    # The short form "addon_config:rw" mounts at /config, not at /addon_config (SOPS age key was never found)
    assert "addon_config:rw" not in MAP and "addon_config:ro" not in MAP
    entries = [m for m in MAP if isinstance(m, dict) and m.get("type") == "addon_config"]
    assert len(entries) == 1
    assert entries[0].get("path") == "/addon_config"
    assert entries[0].get("read_only") is False


def test_default_age_key_lives_inside_the_mounted_folder():
    assert str(Path(DEFAULT_AGE_KEY_FILE).parent) == "/addon_config"


def test_no_legacy_config_in_map():
    # The Supervisor ignores addon_config (and homeassistant_config) when the legacy type "config" is mapped
    assert "config:rw" not in MAP and "config:ro" not in MAP and "config" not in MAP
    assert not [m for m in MAP if isinstance(m, dict) and m.get("type") == "config"]


def test_homeassistant_config_is_mounted_writable_at_config():
    # The code writes /config/secrets.yaml; the default target of homeassistant_config would be /homeassistant
    entries = [m for m in MAP if isinstance(m, dict) and m.get("type") == "homeassistant_config"]
    assert len(entries) == 1
    assert entries[0].get("path") == "/config"
    assert entries[0].get("read_only") is False

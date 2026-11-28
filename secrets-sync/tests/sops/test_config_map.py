"""config.yaml map: the add-on folder must be mounted at /addon_config, where the code looks for age.key."""

from __future__ import annotations

import os
from pathlib import Path

import yaml

from app.providers.sops import DEFAULT_AGE_KEY_FILE

ADDON = Path(__file__).resolve().parents[2]
# Override only for checking negative variants against a temp copy of config.yaml
CONFIG = Path(os.environ.get("SS_TEST_CONFIG", ADDON / "config.yaml"))
MAP = yaml.safe_load(CONFIG.read_text())["map"]

LEGACY_TYPES = {"addon_config", "all_addon_configs", "addons", "config"}


def _entries(map_type: str) -> list[dict]:
    return [m for m in MAP if isinstance(m, dict) and m.get("type") == map_type]


def test_app_config_is_mounted_at_addon_config():
    # The short form mounts at /config, not at /addon_config (SOPS age key was never found)
    assert "app_config:rw" not in MAP and "app_config:ro" not in MAP
    entries = _entries("app_config")
    assert len(entries) == 1
    assert entries[0].get("path") == "/addon_config"
    assert entries[0].get("read_only") is False


def test_all_app_configs_is_mounted_read_only_at_addon_configs():
    assert "all_app_configs:ro" not in MAP and "all_app_configs:rw" not in MAP
    entries = _entries("all_app_configs")
    assert len(entries) == 1
    assert entries[0].get("path") == "/addon_configs"
    assert entries[0].get("read_only") is True


def test_no_legacy_map_types():
    # Legacy names are rejected; the legacy "config" type additionally makes the Supervisor ignore app_config
    for legacy in LEGACY_TYPES:
        assert f"{legacy}:rw" not in MAP and f"{legacy}:ro" not in MAP and legacy not in MAP
        assert not _entries(legacy)


def test_homeassistant_config_is_mounted_writable_at_config():
    # The code writes /config/secrets.yaml; the default target of homeassistant_config would be /homeassistant
    entries = _entries("homeassistant_config")
    assert len(entries) == 1
    assert entries[0].get("path") == "/config"
    assert entries[0].get("read_only") is False


def test_default_age_key_lives_inside_the_mounted_folder():
    assert str(Path(DEFAULT_AGE_KEY_FILE).parent) == "/addon_config"

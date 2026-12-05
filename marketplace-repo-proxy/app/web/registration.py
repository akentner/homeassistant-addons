"""Registration status of each repository in the local add-on store, read from Phase 2's /data/supervisor.json (D-19).

This module is the single place that reads `/data/supervisor.json` and maps it into
`{repository.lower(): {"state": ..., "detail": ..., "rotation": {"started": ...}}}`. It imports no Phase 2 module: when
Phase 2 writes another layout, only this reader and its fixture tests change.

Interface Phase 2 meets (documented in DOCS.md, "/data/supervisor.json"):

- A JSON object, written by Phase 2's single writer with atomic replace. This reader takes no lock and never writes,
  renames or deletes the file.
- `repositories`: a list with one object per repository holding `repository` (`owner/repo`, matched
  case-insensitively), `registration` (one of `registered`, `missing`, `leftover`, `error`) and an optional `message`.
  A row of a repository that is no longer configured (`configured: false`, `store_slug: null` is possible) is not data
  for a configured repository and is skipped.
- `rotations`: a list of rotations that are not settled yet. An entry names its `repository` and has a `started`
  timestamp. It never adds a fifth registration state: it only adds `rotation` to the value of a repository that has a
  valid `repositories` row (F5). Slugs and URLs of the entry are never read.
- Every other top-level key (`supervisor`, `reload`, `leftovers`, `requests`, `tombstones`, ...) and every other entry
  key is ignored, so extra and missing fields do no harm. A missing or unreadable file, a repository without an entry
  and any other state value mean "no data" for that repository.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from app.paths import Paths

FILE_NAME = "supervisor.json"
REGISTRATION_STATES = ("registered", "missing", "leftover", "error")
_REPOSITORY_RE = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")
_TIMESTAMP_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")


def read_registration(paths: Paths) -> dict[str, dict[str, Any]] | None:
    """Map of repository.lower() -> {"state": ..., "detail"?: ..., "rotation"?: {"started": ...}}.

    None when the file is missing or malformed. `rotation` is present while a rotation of the repository is open;
    `started` is "" when the entry has no valid timestamp.
    """
    path: Path = paths.data_dir / FILE_NAME
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):  # missing, unreadable, invalid JSON or invalid UTF-8
        return None
    if not isinstance(doc, dict):
        return None
    entries = doc.get("repositories")
    if not isinstance(entries, list):
        return None
    result: dict[str, dict[str, Any]] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        repository = entry.get("repository")
        state = entry.get("registration")
        if not isinstance(repository, str) or not _REPOSITORY_RE.fullmatch(repository):
            continue
        if entry.get("configured") is False:  # a leftover row of a repository that is not configured any more
            continue
        if not isinstance(state, str) or state not in REGISTRATION_STATES:
            continue
        key = repository.lower()
        if key in result:  # the first entry per repository wins
            continue
        value = {"state": state}
        message = entry.get("message")
        if isinstance(message, str):
            value["detail"] = message
        result[key] = value
    _add_rotations(doc.get("rotations"), result)
    return result


def _add_rotations(rotations: Any, result: dict[str, dict[str, Any]]) -> None:
    """Attach `rotation` to the repositories that have an open rotation; malformed entries are skipped."""
    if not isinstance(rotations, list):
        return
    for entry in rotations:
        if not isinstance(entry, dict):
            continue
        repository = entry.get("repository")
        if not isinstance(repository, str) or not _REPOSITORY_RE.fullmatch(repository):
            continue
        value = result.get(repository.lower())
        if value is None or "rotation" in value:  # no valid row for it, or the first entry per repository wins
            continue
        started = entry.get("started")
        value["rotation"] = {"started": started if isinstance(started, str) and _TIMESTAMP_RE.fullmatch(started) else ""}

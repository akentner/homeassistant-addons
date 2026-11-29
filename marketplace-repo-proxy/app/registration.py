"""Self-registration of the proxy's `local` store URLs with the Supervisor (MRP-08, D-05 to D-07, D-28).

One system user `local` (source `system`) per configured repository. After every sync cycle the registration pass
adds the internal store URL `http://{hostname}:8080/repo/{owner}/{repo}/{hash}` of every repository whose last sync is
`ok` when `GET /store/repositories` does not list its store slug. The pass reports facts (`in_store`, `error`) to the
state writer, which derives the registration value and message. A failing Supervisor never ends the pass; the next
cycle starts again with `GET`. The pass never removes a store repository (D-27): it only drops leftovers and
unconfigured repositories whose store slug is no longer listed and revokes their `local` labels.

Store reload (MRP-09, D-08): after the pass, one `POST /store/reload` when the served head of a repository whose
`local` URL was in the store before the pass changed (D-28: `in_store`, whatever the registration value). At most one
reload per sync interval: a change inside a closed window stays `pending`, which `run_due` sends from the sync wait
loop once the window opens. `pending` is persisted in /data/supervisor.json before status.json holds the moved head
(`note_head_changes`, called by the status writer ahead of its own write), so also before the rest of the cycle, the
pass and the reload call, and is cleared only by a successful reload: a stop at any point leaves the reload owed or
the head change visible again. The window clock is in memory, so the first window after a restart is open.

Operator requests (MRP-10, D-02, D-03): `mrp` never calls the Supervisor. It writes
`{supervisor_requests_dir}/{16 hex}.json` with exactly `id`, `action`, `repository`, `created`; `run_due` unlinks each
file, validates it as untrusted input and executes it once, recording the result in supervisor.json `requests`.
`remove` sends `DELETE` only for store slugs recorded in supervisor.json from the proxy's own `local` URLs (the current
registration or a leftover), never for a slug taken from the store list. A refusal (`used by installed apps`) becomes
a leftover that is never forced and never retried by the loop (D-09, D-10); only a new request tries again.

`rotate` (D-09, D-11) renames the current `local` entry to `local.{old slug}` and adds a new `local` entry in one locked
write (both URLs serve), records the candidate (the new URL's slug) in supervisor.json `rotations`, adds the new URL
to the store and, only after a 200/409, records the old slug as leftover `interrupted`, revokes the retired entry at
once (the old URL answers 404 from the next request; nothing skips this step) and then tries to `DELETE` the old slug.
Only the Supervisor's own rejection of that add rolls the rotation back at once. A refusal of the DELETE leaves the
old store repository as a leftover (`revoked: true`). The old URL is never revoked before the store has the new one.

Open rotation (D-09, D-10, D-11; never a DELETE): the Supervisor finishes an add after the client gave up, so an add
without an answer, or a stop after the record was written, has an unknown outcome. The `rotations` record keeps the
candidate known whatever happens to the access labels or the options. Every pass settles by presence:

- the store lists the candidate: leftover `interrupted` for a listed old slug, then the revoke of the retired entry;
- it does not, and less than two sync intervals have passed since the latest add was sent (`last_attempt`, else the
  start): both URLs keep serving. Within two intervals of the start, a repository that wants a registration gets the
  add again, but never while the latest one may still be in flight (the client timeout of the add). Neither a
  rejection of such a repeat nor `register_local: false` rolls back, because they say nothing about an earlier add;
- it does not, two intervals have passed since the latest add and the list of this pass is fresh: the rotation is
  rolled back (the old entry is `local` again) and the candidate gets a tombstone.

A candidate that nothing serves any more (its `local` entry is gone, the repository left the options) stays on record
for the same time and gets a tombstone as well. A tombstone is the last handle on a candidate: the Supervisor gives no
bound for an add it still runs, so a slug that appears in a later list becomes leftover `interrupted`, which
`mrp local remove` can target. A tombstone is dropped then, or when a list shows the slug absent seven days after the
rollback. While a rotation record or a retired entry exists, a rotate request answers `rotation_pending`.

Leftover detection (D-10, D-28; report only): a recorded slug that differs from the slug the pass records now and is
still listed (hand edit of access.json, hostname change) becomes leftover `orphaned`. Only `mrp local remove` deletes
leftovers.
"""

from __future__ import annotations

import calendar
import json
import logging
import os
import re
import stat
import time
from pathlib import Path
from typing import Any, Callable, Iterable

from app.access import HASH_RE, AccessError, AccessStore, is_reserved
from app.gitops import sanitize
from app.jsonio import utc_timestamp
from app.options import Options, RepoSpec, parse_repository
from app.paths import Paths
from app.supervisor import TIMEOUTS, CallResult, SupervisorClient, SupervisorRefused, mask_text, store_slug
from app.supervisor_state import SupervisorStateWriter
from app.urls import internal_base, masked_store_url, store_url

LOCAL_USER = "local"
LOG = logging.getLogger("mrp.store")
REQUEST_ACTIONS = ("remove", "rotate")
REQUEST_NAME_RE = re.compile(r"[0-9a-f]{16}\.json")
REQUEST_KEYS = frozenset({"id", "action", "repository", "created"})
REQUEST_MAX_BYTES = 4096
_ID_RE = re.compile(r"[0-9a-f]{16}")
_ACTION_RE = re.compile(r"[a-z][a-z_]{0,31}")
_SLUG_RE = re.compile(r"[0-9a-f]{8}")
RETIRED_RE = re.compile(LOCAL_USER + r"\.([0-9a-f]{8})")  # `local.{old store slug}`: only between retire and revoke
INVALID_REQUEST = "ignored an invalid supervisor request file"
ADD_CALL = ("POST", "/store/repositories")  # its client timeout is how long an add may be in flight for the client
TOMBSTONE_SECONDS = 7 * 24 * 3600  # how long a given-up candidate is watched for a late commit


def _failure(result: CallResult, http_code: str) -> tuple[str, int | None]:
    """Error code and HTTP status of a failed call (`timeout`/`unreachable` without an HTTP answer)."""
    if result.status == 0:
        return (result.message if result.message in ("timeout", "unreachable") else "unreachable"), None
    return http_code, result.status


def _refused_code(exc: SupervisorRefused) -> str:
    return "token_missing" if exc.code == "token_missing" else "internal_error"


def _detail(result: CallResult) -> tuple[str, int | None]:
    """Fixed code and HTTP status of a failed call for the state file, which never holds Supervisor text."""
    if result.status == 0:
        known = ("timeout", "unreachable", "token_missing", "internal_error")
        return (result.message if result.message in known else "unreachable"), None
    return ("in_use" if result.in_use else "http_error"), result.status


def _epoch(timestamp: Any) -> float | None:
    """Seconds since the epoch of a `utc_timestamp` string, or None."""
    try:
        return float(calendar.timegm(time.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ")))
    except (TypeError, ValueError):
        return None


def _add_outcome(result: CallResult) -> str:
    """`confirmed` (200 or the 409 duplicate), `failed` (the Supervisor answered and rejected the URL) or `unknown`
    (no usable answer: the Supervisor finishes an add after the client gave up, so it may still have happened)."""
    if result.ok or result.duplicate:
        return "confirmed"
    if result.status == 0 or 200 <= result.status < 300:
        return "unknown"
    return "failed"


class Registrar:
    """Registration pass of the sync process; the only caller of the Supervisor client."""

    def __init__(
        self,
        paths: Paths,
        options: Options,
        client: SupervisorClient,
        hostname: str,
        log: logging.Logger | None = None,
        *,
        state: SupervisorStateWriter | None = None,
        clock: Callable[[], float] = time.monotonic,
        wall: Callable[[], float] = time.time,
    ) -> None:
        self.paths = paths
        self.options = options
        self.client = client
        self.hostname = hostname
        self.log = log or LOG
        self.base = internal_base(hostname)
        self.access = AccessStore(paths, self.log)
        # Written at construction (D-29): the document exists before the first Supervisor call
        self.state = state or SupervisorStateWriter(
            paths, hostname=hostname, register_local=options.register_local, specs=options.repositories
        )
        self.clock = clock
        self.wall = wall
        self.interval_seconds = options.sync_interval * 60
        self.last_reload_at: float | None = None
        self.reload_pending = self.state.reload_state()["pending"] is True
        self._stuck: set[str] = set()  # request entries that could not be unlinked: never wake the loop for them
        previous = self.state.previous_hostname
        if previous is not None and previous.lower() != hostname.lower():
            self.log.warning("store: hostname changed since the last run; earlier store URLs are reported as leftovers")
        try:
            self._reconcile_revoked()  # before anything reads the document: no Supervisor call, access.json only
        except Exception as exc:
            self.log.warning("store: leftover flags not checked: %s", type(exc).__name__)

    def local_entry(self, spec: RepoSpec) -> dict | None:
        """The repository's `local` access entry, only when its hash is valid."""
        entry = self.access.get(spec.slug, LOCAL_USER)
        if entry is None or not isinstance(entry.get("hash"), str) or not HASH_RE.fullmatch(entry["hash"]):
            return None
        return entry

    def ensure_local(self, spec: RepoSpec) -> dict:
        """The existing `local` entry or a new one; its link exists before the Supervisor clones."""
        entry = self.local_entry(spec)
        if entry is not None:
            return entry
        try:
            self.access.add(spec.slug, LOCAL_USER, source="system", specs=self.options.repositories)
        except AccessError as exc:
            if exc.code != "user_exists":
                raise
        entry = self.local_entry(spec)
        if entry is None:
            raise RuntimeError("local access entry is unusable")
        return entry

    def local_url(self, spec: RepoSpec, hash_: str) -> str:
        return store_url(self.base, spec.owner, spec.name, hash_)

    def _masked(self, spec: RepoSpec, entry: dict | None) -> tuple[str | None, str]:
        if entry is None:
            return None, ""
        return (
            store_slug(self.local_url(spec, entry["hash"])),
            masked_store_url(self.base, spec.owner, spec.name, entry["hash"]),
        )

    def _had_error(self, spec: RepoSpec) -> bool:
        current = self.state.repository(spec.slug)
        return bool(current and current.get("error"))

    def _list_failed(self, wanting: list[RepoSpec], entries: dict[str, dict | None], code: str, status: int | None,
                     label: str) -> None:
        entering = False
        for spec in wanting:
            entering = entering or not self._had_error(spec)
            current = self.state.repository(spec.slug) or {}
            recorded = current.get("store_slug")
            if isinstance(recorded, str) and _SLUG_RE.fullmatch(recorded):
                # No list, no new facts: `in_store` belongs to the recorded slug, and that slug stays on record
                # until a list has compared it with the current one (orphan check)
                slug, masked = recorded, current.get("masked_url") or ""
            else:
                slug, masked = self._masked(spec, entries[spec.key])
            self.state.set_repository(
                spec.slug,
                in_store=bool(current.get("in_store")),
                error=code,
                error_status=status,
                store_slug=slug,
                masked_url=masked,
            )
        if entering:
            self.log.warning("store list unavailable: %s", label)

    def register_pass(self, status_doc: dict) -> None:
        """Check (and add when missing) the `local` URL of every configured repository; one GET per pass."""
        self._reconcile_revoked()
        statuses: dict[str, Any] = {}
        items = status_doc.get("repositories") if isinstance(status_doc, dict) else None
        for item in items if isinstance(items, list) else []:
            if isinstance(item, dict) and isinstance(item.get("repository"), str):
                statuses[item["repository"].lower()] = item.get("status")
        specs = self.options.repositories
        entries = {spec.key: self.local_entry(spec) for spec in specs}
        wants = {spec.key: self.options.register_local and statuses.get(spec.key) == "ok" for spec in specs}
        recorded = bool(
            self.state.leftovers() or self.state.unconfigured_repositories() or self.state.rotations()
            or self.state.tombstones()
        )
        remnants = {spec.key: self._retired_entries(spec) for spec in specs}
        before = {spec.key: self.state.repository(spec.slug) or {} for spec in specs}

        # A recorded slug without a `local` entry needs the list: it may be an orphan (hand edit, corrupt file)
        dangling = any(
            entries[spec.key] is None and isinstance(before[spec.key].get("store_slug"), str) for spec in specs
        )
        idle = not any(entries.values()) and not any(wants.values()) and not any(remnants.values())
        if idle and not recorded and not dangling:
            for spec in specs:
                self.state.set_repository(spec.slug, in_store=False, error=None)
            return

        wanting = [spec for spec in specs if wants[spec.key]]
        try:
            result = self.client.list_repositories()
        except SupervisorRefused as exc:
            code = _refused_code(exc)
            self._list_failed(wanting, entries, code, None, code)
            return
        if not result.ok or not isinstance(result.data, list):
            self.state.set_contact(result.status, _detail(result)[0])
            if result.status == 0:
                code, status = _failure(result, "store_list_unavailable")
                label = code
            else:
                code, status, label = "store_list_unavailable", result.status, str(result.status)
            self._list_failed(wanting, entries, code, status, label)
            return
        self.state.set_contact(result.status, None)
        present = {
            item["slug"] for item in result.data if isinstance(item, dict) and isinstance(item.get("slug"), str)
        }
        if recorded:
            self._resolve_gone(present)
            self._refresh_unconfigured(present)
            entries = {spec.key: self.local_entry(spec) for spec in specs}

        for spec in specs:
            try:
                entry, settled = entries[spec.key], True
                if remnants[spec.key]:
                    settled = self._recover_rotation(spec, remnants[spec.key], wants[spec.key], present)
                    entry = self.local_entry(spec)
                if settled:
                    self._register_one(spec, wants[spec.key], entry, present)
            except Exception as exc:  # one repository must not end the pass for the others
                had_error = self._had_error(spec)
                current = self.state.repository(spec.slug) or {}
                slug, masked = self._masked(spec, self.local_entry(spec))
                self.state.set_repository(
                    spec.slug,
                    in_store=bool(current.get("in_store")),
                    error="internal_error",
                    store_slug=slug,
                    masked_url=masked,
                )
                if not had_error:
                    self.log.warning("store: registration of %s failed: internal error (%s)", spec.slug,
                                     type(exc).__name__)
            try:
                self._report_orphaned(spec, before[spec.key], present)
            except Exception as exc:
                self.log.warning("store: leftover check of %s failed: internal error (%s)", spec.slug,
                                 type(exc).__name__)
        try:
            self._watch_rotations(present)
            self._watch_tombstones(present)
        except Exception as exc:
            self.log.warning("store: rotation check failed: internal error (%s)", type(exc).__name__)

    def _retired_entries(self, spec: RepoSpec) -> list[dict]:
        """Access entries `local.{slug}` that a rotation retired: remnants of an interrupted rotation (a completed
        rotation never leaves one, D-11). Only `source: system` entries with the `retired` stamp of
        `retire_and_replace` count; another entry with such a label (a hand edit, an older version) is not ours."""
        return [
            entry
            for entry in self.access.list_entries(spec.slug)
            if isinstance(entry.get("user"), str)
            and RETIRED_RE.fullmatch(entry["user"])
            and entry.get("source") == "system"
            and isinstance(entry.get("retired"), str)
        ]

    def _has_leftover(self, slug: str) -> bool:
        return any(item.get("store_slug") == slug for item in self.state.leftovers())

    def _masked_hash(self, spec: RepoSpec, hash_: Any) -> str:
        if isinstance(hash_, str) and HASH_RE.fullmatch(hash_):
            return masked_store_url(self.base, spec.owner, spec.name, hash_)
        return ""

    def _recover_rotation(self, spec: RepoSpec, remnants: list[dict], wants_add: bool, present: set[str]) -> bool:
        """Settle a rotation that stopped after the retire write, decided by the store list (D-09, D-11).

        The retired URL keeps serving until the store lists the candidate. A listed candidate completes the rotation.
        A missing one keeps the rotation open until two sync intervals after the latest add (a repository that wants
        a registration gets the add again inside the retry window; its rejection settles nothing) and is rolled back
        after that, with the fresh list of this pass; the candidate then keeps a tombstone. Returns True when no
        retired entry is left, False while the outcome is open (the state of the repository is written here).
        """
        latest = max(remnants, key=lambda item: item["retired"])
        rest = [item for item in remnants if item is not latest]
        old_slug = RETIRED_RE.fullmatch(latest["user"]).group(1)  # type: ignore[union-attr]
        new = self.local_entry(spec)
        if new is None:
            # Nothing serves the candidate any more (hand edit): the old entry is `local` again. A record of the
            # candidate stays for `_watch_rotations`, which reports it should it still land.
            self._roll_back(spec, latest["user"])
            return self._recover_rotation(spec, rest, wants_add, present) if rest else True
        new_slug = store_slug(self.local_url(spec, new["hash"]))
        record = self._record_of(spec.slug, new_slug)
        if record is None:  # stopped between the retire write and the record: the pair is the same information
            self.state.set_rotation(
                repository=spec.slug, store_slug=new_slug, old_slug=old_slug,
                masked_url=self._masked_hash(spec, new["hash"]), started=latest["retired"],
            )
            record = self._record_of(spec.slug, new_slug) or {}
        if new_slug not in present:
            if self._expired(record):
                # Two intervals after the latest add, with the fresh list of this pass. The Supervisor gives no
                # bound for an add it still runs, so the candidate keeps a tombstone.
                self._roll_back(spec, latest["user"])
                self._bury(record)
                return self._recover_rotation(spec, rest, wants_add, present) if rest else True
            had_error = self._had_error(spec)
            code, status = None, None
            if self.options.register_local and wants_add and self._may_resend(record):
                self.state.mark_rotation_attempt(new_slug, utc_timestamp(self.wall()))  # before it is sent
                try:
                    result = self.client.add_repository(self.local_url(spec, new["hash"]))
                except SupervisorRefused as exc:
                    code = _refused_code(exc)
                else:
                    if _add_outcome(result) == "confirmed":
                        present.add(new_slug)
                    else:
                        code, status = _failure(result, "add_rejected")
            if new_slug not in present:
                # Open: an answer to this add says nothing about an earlier one that may still be running
                self._rotation_open(spec, latest, present, error=code, error_status=status)
                if code is not None and not had_error:
                    self.log.warning("store: rotation of %s is not confirmed yet: %s", spec.slug, code)
                return False
        for item in remnants:
            self._retire_remnant(spec, item, present)
        self.state.drop_rotation(new_slug)
        return True

    def _record_of(self, repository: str, slug: str) -> dict | None:
        return next((item for item in self.state.rotations(repository) if item["store_slug"] == slug), None)

    def _expired(self, record: dict) -> bool:
        """True once two sync intervals have passed since the latest add of the rotation (its start when none was
        sent): the deadline follows every repeat, so no add is judged before it had that time."""
        stamps = [_epoch(record.get("started")), _epoch(record.get("last_attempt"))]
        anchor = max((stamp for stamp in stamps if stamp is not None), default=None)
        return anchor is not None and self.wall() - anchor >= 2 * self.interval_seconds

    def _may_resend(self, record: dict) -> bool:
        """True when the add may be sent again: inside the retry window (two sync intervals after the start, so the
        deadline cannot move forever) and not while the latest add may still be in flight for the client."""
        now = self.wall()
        started, attempt = _epoch(record.get("started")), _epoch(record.get("last_attempt"))
        if started is None or now - started >= 2 * self.interval_seconds:
            return False
        return attempt is None or now - attempt >= TIMEOUTS[ADD_CALL]

    def _bury(self, record: dict) -> None:
        """Give an unsettled candidate up: the record becomes a tombstone."""
        self.state.add_tombstone(
            repository=record["repository"], store_slug=record["store_slug"],
            masked_url=record.get("masked_url") or "", rolled_back=utc_timestamp(self.wall()),
        )
        self.state.drop_rotation(record["store_slug"])

    def _report_candidate(self, repository: str, slug: str, masked_url: str) -> None:
        """A candidate that is listed although nothing settled it: leftover `interrupted` (never deleted here)."""
        if self.options.find(repository) is None and self.state.repository(repository) is None:
            self.state.set_repository(repository, in_store=False, configured=False)  # a row to show it in
        if self._has_leftover(slug):
            return
        label = self._label_of(repository, slug)
        self.state.add_leftover(
            repository=repository, store_slug=slug, user=label, masked_url=masked_url, reason="interrupted",
            revoked=label is None,
        )
        self.log.warning("store: %s leftover %s (%s)", repository, slug, "interrupted")

    def _watch_tombstones(self, present: set[str]) -> None:
        """A given-up candidate that shows up after all becomes a leftover; a tombstone is dropped then, or when
        this list shows the slug absent seven days after the rollback."""
        for item in self.state.tombstones():
            slug = item["store_slug"]
            if slug in present:
                self._report_candidate(item["repository"], slug, item.get("masked_url") or "")
                self.state.drop_tombstone(slug)
                continue
            rolled = _epoch(item.get("rolled_back"))
            if rolled is not None and self.wall() - rolled >= TOMBSTONE_SECONDS:
                self.state.drop_tombstone(slug)

    def _watch_rotations(self, present: set[str]) -> None:
        """Rotation records the per-repository recovery does not own: the candidate is no longer one half of a served
        pair (its `local` entry is gone or replaced, or the repository left the options).

        A candidate that lands after all is reported as leftover `interrupted` (never deleted here); a record
        becomes a tombstone two sync intervals after the latest add.
        """
        for record in self.state.rotations():
            repository, slug = record["repository"], record["store_slug"]
            spec = self.options.find(repository)
            serving = spec is not None and self._local_slug(repository) == slug
            if serving and self._retired_entries(spec):  # type: ignore[arg-type]
                continue  # open and served: `_recover_rotation` settles it
            if serving:
                self.state.drop_rotation(slug)  # the candidate simply is the `local` entry: the pass reports it
                continue
            if slug in present:
                self._report_candidate(repository, slug, record.get("masked_url") or "")
                self.state.drop_rotation(slug)
            elif self._expired(record):
                self._bury(record)

    def _roll_back(self, spec: RepoSpec, retired_user: str) -> None:
        """Undo the retire write of an interrupted rotation: the old `local` entry is current again."""
        self.access.undo_retire(spec.slug, LOCAL_USER, retired_user, specs=self.options.repositories)
        self.log.warning("store: interrupted rotation of %s rolled back; old registration kept", spec.slug)

    def _rotation_open(
        self, spec: RepoSpec, retired: dict, present: set[str], error: str | None = None,
        error_status: int | None = None,
    ) -> None:
        """State while a rotation is open: the retired (old) URL is still the registration."""
        slug = RETIRED_RE.fullmatch(retired["user"]).group(1)  # type: ignore[union-attr]
        self.state.set_repository(
            spec.slug, in_store=slug in present, error=error, error_status=error_status, store_slug=slug,
            masked_url=self._masked_hash(spec, retired.get("hash")),
        )

    def _retire_remnant(self, spec: RepoSpec, entry: dict, present: set[str]) -> None:
        """Revoke one retired entry (D-11); its slug, when listed, is on record as `interrupted` before the revoke."""
        user = entry["user"]
        slug = RETIRED_RE.fullmatch(user).group(1)  # type: ignore[union-attr]
        if slug in present and not self._has_leftover(slug):
            self.state.add_leftover(
                repository=spec.slug, store_slug=slug, user=user, masked_url=self._masked_hash(spec, entry.get("hash")),
                reason="interrupted", revoked=False,  # true only once the link is gone
            )
            self.log.warning("store: %s leftover %s (%s)", spec.slug, slug, "interrupted")
        self.access.revoke(spec.slug, user, specs=self.options.repositories, system=True)
        self.state.mark_leftover(slug, revoked=True)
        self.log.info("store: %s retired URL of an interrupted rotation revoked", spec.slug)

    def _report_orphaned(self, spec: RepoSpec, before: dict, present: set[str]) -> None:
        """A slug recorded before the pass that is still listed but no longer the current one becomes `orphaned`
        (hand edit of access.json, hostname change); never deleted automatically."""
        recorded = before.get("store_slug")
        if not isinstance(recorded, str) or not _SLUG_RE.fullmatch(recorded) or recorded not in present:
            return
        current = (self.state.repository(spec.slug) or {}).get("store_slug")  # None: no `local` entry any more
        if current == recorded or self._has_leftover(recorded):
            return
        if self.access.get(spec.slug, f"{LOCAL_USER}.{recorded}") is not None:
            return  # a retired entry covers it
        masked = before.get("masked_url")
        self.state.add_leftover(
            repository=spec.slug, store_slug=recorded, user=None,
            masked_url=masked if isinstance(masked, str) else "", reason="orphaned",
        )
        self.log.warning("store: %s leftover %s (%s)", spec.slug, recorded, "orphaned")

    def _register_one(self, spec: RepoSpec, wants_add: bool, entry: dict | None, present: set[str]) -> None:
        if not wants_add:
            slug, masked = self._masked(spec, entry)
            self.state.set_repository(
                spec.slug, in_store=slug is not None and slug in present, error=None, store_slug=slug,
                masked_url=masked,
            )
            return
        had_error = self._had_error(spec)
        entry = self.ensure_local(spec)
        url = self.local_url(spec, entry["hash"])
        slug, masked = store_slug(url), masked_store_url(self.base, spec.owner, spec.name, entry["hash"])
        if slug in present:
            self._drop_current_leftover(spec, slug)
            self.state.set_repository(spec.slug, in_store=True, error=None, store_slug=slug, masked_url=masked)
            return
        try:
            result = self.client.add_repository(url)
        except SupervisorRefused as exc:
            code = _refused_code(exc)
            self.state.set_repository(spec.slug, in_store=False, error=code, store_slug=slug, masked_url=masked)
            if not had_error:
                self.log.warning("store: registration of %s failed: %s", spec.slug, code)
            return
        if result.ok or result.duplicate:
            self._drop_current_leftover(spec, slug)
            self.state.set_repository(spec.slug, in_store=True, error=None, store_slug=slug, masked_url=masked)
            self.log.info("store: %s registered as %s (%s)", spec.slug, slug, masked)
            return
        code, status = _failure(result, "add_rejected")
        self.state.set_repository(
            spec.slug, in_store=False, error=code, error_status=status, store_slug=slug, masked_url=masked
        )
        if not had_error:
            self.log.warning(
                "store: registration of %s failed: %s", spec.slug, mask_text(result.message) or f"http {result.status}"
            )

    def _to_register(self, repository: str) -> bool:
        return self.options.register_local and self.options.find(repository) is not None

    def _drop_current_leftover(self, spec: RepoSpec, slug: str) -> None:
        """A leftover that names the registration a repository wants and has is none: it stems from a removal that
        was refused or failed while `register_local` was off."""
        if self._has_leftover(slug) and self.state.drop_leftover(slug):
            self.log.info("store: leftover %s of %s is the current registration again; dropped", slug, spec.slug)

    def _local_slug(self, repository: str) -> str | None:
        """Store slug of the repository's `local` entry under this hostname, or None when there is no usable one."""
        entry = self.access.get(repository, LOCAL_USER)
        hash_ = entry.get("hash") if entry is not None else None
        if not isinstance(hash_, str) or not HASH_RE.fullmatch(hash_):
            return None
        try:
            owner, name = parse_repository(repository)
        except (TypeError, ValueError):
            return None
        return store_slug(store_url(self.base, owner, name, hash_))

    def _label_of(self, repository: str, slug: str) -> str | None:
        """The access label that is the store repository `slug`: `local`, a retired `local.{slug}`, or None."""
        if self._local_slug(repository) == slug:
            return LOCAL_USER
        label = f"{LOCAL_USER}.{slug}"
        entry = self.access.get(repository, label)
        if entry is not None and entry.get("source") == "system":
            return label
        return None

    def _reconcile_revoked(self) -> None:
        """`revoked` of every leftover that names a label follows the access state: true exactly when no entry is
        that store repository any more. A stop between the record and the revoke (or the other way round) is
        corrected here; a leftover without a label keeps its flag."""
        for item in self.state.leftovers():
            user = item.get("user")
            if not isinstance(user, str):
                continue
            revoked = self._label_of(item["repository"], item["store_slug"]) != user
            if item.get("revoked") is not revoked:
                self.state.mark_leftover(item["store_slug"], revoked=revoked)

    def _revoke_label(self, repository: str, user: Any, slug: Any) -> bool:
        """Revoke a label the proxy owns, only while it still is the store repository `slug`.

        A retired label carries its slug; the `local` entry must compute to it (after a hostname change or a hand
        edit it serves another store URL). Anything else (a hand-edited user, None) is left alone.
        """
        if not isinstance(user, str) or not isinstance(slug, str) or not is_reserved(user):
            return False
        retired = RETIRED_RE.fullmatch(user)
        if retired is not None:
            if retired.group(1) != slug:
                return False
        elif user != LOCAL_USER or self._local_slug(repository) != slug:
            return False
        return self.access.revoke(repository, user, specs=self.options.repositories, system=True)

    def _resolve_gone(self, present: set[str]) -> None:
        """Drop leftovers and unconfigured entries whose store slug is no longer listed; never sends DELETE."""
        for item in self.state.leftovers():
            slug, repository, user = item["store_slug"], item["repository"], item.get("user")
            if slug in present:
                continue
            if user != LOCAL_USER or not self._to_register(repository):
                self._revoke_label(repository, user, slug)
            self.state.drop_leftover(slug)
            self.log.info("store: leftover %s of %s is gone; dropped", slug, repository)
        for repository in self.state.unconfigured_repositories():
            current = self.state.repository(repository) or {}
            slug = current.get("store_slug")
            if slug in present or self.state.leftovers(repository) or self.state.rotations(repository):
                continue  # still listed, or a leftover or the candidate of an open rotation is on record
            if isinstance(slug, str):
                # The label that is this store repository: `local`, or the retired one of an open rotation
                self._revoke_label(repository, self._label_of(repository, slug), slug)
            self.state.drop_repository(repository)
            self.log.info(
                "store: %s is no longer configured and its store repository is gone; local entry revoked", repository
            )

    def _refresh_unconfigured(self, present: set[str]) -> None:
        """Facts of the repositories that are no longer configured, from the same store list.

        A listed slug is in the store, which renders `leftover` (D-32); a carried error or a stale `in_store` never
        outlives a successful list. Entries whose slug is gone were dropped by `_resolve_gone` before.
        """
        for repository in self.state.unconfigured_repositories():
            current = self.state.repository(repository) or {}
            slug = current.get("store_slug")
            listed = isinstance(slug, str) and slug in present
            if current.get("in_store") is listed and not current.get("error"):
                continue
            self.state.set_repository(
                repository, in_store=listed, error=None, store_slug=slug if isinstance(slug, str) else None,
                masked_url=current.get("masked_url") or "", configured=False,
            )

    def _store_slugs(self) -> set[str] | None:
        """Slugs of one fresh store list; None when the list is unavailable (also without a token)."""
        try:
            listing = self.client.list_repositories()
        except SupervisorRefused:
            return None
        if not listing.ok or not isinstance(listing.data, list):
            return None
        return {item["slug"] for item in listing.data if isinstance(item, dict) and isinstance(item.get("slug"), str)}

    # --- operator requests (MRP-10) ---------------------------------------------------------------------------------

    def _request_files(self) -> tuple[list[Path], list[Path]]:
        """(valid-named request files, other entries to delete); temporary files of a writer and directories are
        skipped, so neither keeps the wait loop busy."""
        directory = self.paths.supervisor_requests_dir
        try:
            names = os.listdir(directory)
        except OSError:
            return [], []
        valid: list[tuple[int, str, Path]] = []
        invalid: list[Path] = []
        for name in names:
            if name.startswith(".") or name in self._stuck:
                continue
            path = directory / name
            try:
                info = path.lstat()
            except OSError:
                continue
            if stat.S_ISDIR(info.st_mode):
                continue
            if REQUEST_NAME_RE.fullmatch(name) and stat.S_ISREG(info.st_mode):
                valid.append((info.st_mtime_ns, name, path))
            else:
                invalid.append(path)
        return [path for _, _, path in sorted(valid)], invalid

    def pending_requests(self) -> list[Path]:
        """Request files with a valid name, oldest first (mtime, then name)."""
        return self._request_files()[0]

    def _unlink(self, path: Path) -> None:
        try:
            path.unlink()
        except FileNotFoundError:
            pass
        except OSError:
            self._stuck.add(path.name)

    def _drop_invalid(self, path: Path) -> None:
        self._unlink(path)
        self.log.warning(INVALID_REQUEST)

    def _read_request(self, path: Path) -> dict | None:
        """Read and unlink one request file; the parsed document when it is valid, else None (file already gone)."""
        try:
            fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
            with os.fdopen(fd, "rb") as handle:
                raw = handle.read(REQUEST_MAX_BYTES + 1)
        except OSError:
            raw = None
        self._unlink(path)
        if path.name in self._stuck:
            return None  # never execute a request whose file stays: it would run again on the next call
        if raw is None or len(raw) > REQUEST_MAX_BYTES:
            return None
        try:
            doc = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            return None
        if not isinstance(doc, dict) or set(doc) != REQUEST_KEYS:
            return None
        if not all(isinstance(doc[key], str) for key in REQUEST_KEYS):
            return None
        if not _ID_RE.fullmatch(doc["id"]) or path.name != f"{doc['id']}.json" or len(doc["repository"]) > 200:
            return None
        return doc

    def _run_request(self, path: Path) -> None:
        doc = self._read_request(path)
        if doc is None:
            self.log.warning(INVALID_REQUEST)
            return
        action = doc["action"] if _ACTION_RE.fullmatch(doc["action"]) else "invalid"
        repository = sanitize(doc["repository"], 200) or "-"
        try:
            result, code = self.handle_request(doc)
        except Exception as exc:  # the request is answered either way; the CLI must not wait in vain
            self.log.warning("store: request %s %s failed: internal error (%s)", action, repository,
                             type(exc).__name__)
            result, code = "failed", "internal_error"
        self.state.record_request(id=doc["id"], action=action, repository=repository, result=result, code=code)
        self.log.info("store: request %s %s: %s", action, repository, result)

    def handle_request(self, doc: dict) -> tuple[str, str]:
        """Execute one validated request; returns (result, code) with result in REQUEST_RESULTS."""
        action = doc.get("action")
        if action not in REQUEST_ACTIONS:
            return "rejected", "invalid_request"
        if action == "rotate":
            return self._rotate(doc["repository"])
        return self._remove(doc["repository"])

    def _rotate(self, argument: str) -> tuple[str, str]:
        """Rotate the `local` URL of one configured repository: add the new URL first, revoke the old one at once,
        then try to remove the old store repository (D-09, D-11); never forced, never retried by the loop."""
        try:
            owner, name = parse_repository(argument)
        except (TypeError, ValueError):
            return "rejected", "repository_unknown"
        spec = self.options.find(f"{owner}/{name}")
        if spec is None:
            return "rejected", "repository_unknown"
        if not self.options.register_local:
            return "rejected", "register_local_disabled"
        entry = self.local_entry(spec)
        if entry is None:
            return "rejected", "not_registered"
        if self._retired_entries(spec) or self.state.rotations(spec.slug):
            return "failed", "rotation_pending"  # the next pass settles the open rotation first
        if self._store_slugs() is None:
            return "failed", "store_list_unavailable"

        current = self.state.repository(spec.slug) or {}
        recorded = current.get("store_slug")
        old_slug = recorded if isinstance(recorded, str) and _SLUG_RE.fullmatch(recorded) else store_slug(
            self.local_url(spec, entry["hash"])
        )
        retired = f"{LOCAL_USER}.{old_slug}"
        old_masked = masked_store_url(self.base, spec.owner, spec.name, entry["hash"])  # the hash is gone after revoke

        # One locked write: the new link exists before the Supervisor clones, the old one still serves during the add
        _, new = self.access.retire_and_replace(spec.slug, LOCAL_USER, retired, specs=self.options.repositories)
        new_url = self.local_url(spec, new["hash"])
        new_slug = store_slug(new_url)
        new_masked = masked_store_url(self.base, spec.owner, spec.name, new["hash"])
        # The candidate is on record before the add is sent: from here on its outcome is unknown until the store
        # says otherwise, also when this process stops while the Supervisor still clones. An exception from the
        # call leaves the pair and the record for the next pass.
        now = utc_timestamp(self.wall())
        self.state.set_rotation(
            repository=spec.slug, store_slug=new_slug, old_slug=old_slug, masked_url=new_masked, started=now,
            last_attempt=now,
        )
        outcome = "failed"  # a refused call was never sent
        try:
            outcome = _add_outcome(self.client.add_repository(new_url))
        except SupervisorRefused:
            pass
        if outcome == "unknown":
            # No answer is not a "no": the Supervisor finishes an add after the client gave up. Look again; a URL
            # that is still missing may land later, so nothing is rolled back and the next pass settles it.
            listed = self._store_slugs()
            if listed is not None and new_slug in listed:
                outcome = "confirmed"
        if outcome == "unknown":
            self.log.warning(
                "store: rotation of %s is not confirmed yet; both URLs serve until the next sync settles it", spec.slug
            )
            return "failed", "add_unconfirmed"
        if outcome == "failed":  # the Supervisor answered this very add with a rejection: nothing was added
            self.access.undo_retire(spec.slug, LOCAL_USER, retired, specs=self.options.repositories)
            self.state.drop_rotation(new_slug)
            self.log.warning("store: rotation of %s failed; old registration kept", spec.slug)
            return "failed", "add_failed"

        # On record before the revoke: a stop from here on still reports the old store repository. `revoked` turns
        # true only once the link is gone, so the record never claims more than what happened.
        self.state.add_leftover(
            repository=spec.slug, store_slug=old_slug, user=retired, masked_url=old_masked, reason="interrupted",
            revoked=False,
        )
        # D-11: the old URL stops serving right after the add, before the DELETE and whatever its answer is
        self.access.revoke(spec.slug, retired, specs=self.options.repositories, system=True)
        self.state.mark_leftover(old_slug, revoked=True)
        self.state.set_repository(spec.slug, in_store=True, error=None, store_slug=new_slug, masked_url=new_masked)
        self.state.drop_rotation(new_slug)
        self.log.info("store: %s rotated: new %s registered; old URL revoked", spec.slug, new_slug)

        try:
            removal = self.client.remove_repository(old_slug)
        except SupervisorRefused as exc:
            removal = CallResult(False, 0, message=_refused_code(exc))
        if removal.ok or removal.not_found:
            self.state.drop_leftover(old_slug)
            self.log.info("store: %s removed %s", spec.slug, old_slug)
            return "done", ""
        reason = "in_use" if removal.in_use else "error"
        code, status = _detail(removal)
        self.state.add_leftover(
            repository=spec.slug,
            store_slug=old_slug,
            user=retired,
            masked_url=old_masked,
            reason=reason,
            error=code,
            error_status=status,
            revoked=True,
        )
        self.log.warning("store: %s leftover %s (%s)", spec.slug, old_slug, reason)
        if removal.in_use:
            return "refused", "in_use"
        return "failed", "remove_failed"

    def _remove(self, argument: str) -> tuple[str, str]:
        try:
            owner, name = parse_repository(argument)
        except (TypeError, ValueError):
            return "rejected", "repository_unknown"
        spec = self.options.find(f"{owner}/{name}")
        current = self.state.repository(f"{owner}/{name}")
        leftovers = self.state.leftovers(f"{owner}/{name}")
        if spec is None and current is None and not leftovers:
            return "rejected", "repository_unknown"
        repository = spec.slug if spec is not None else (current or leftovers[0])["repository"]

        # Targets: slugs recorded from the proxy's own URLs only (never a slug from the store list). The current
        # registration is one only when it may be removed, also when an old refusal lists it as a leftover.
        removes_current = spec is None or not self.options.register_local
        slug = current.get("store_slug") if current else None
        current_slug = slug if isinstance(slug, str) and _SLUG_RE.fullmatch(slug) else None
        targets: dict[str, dict[str, Any]] = {}
        for item in leftovers:
            if item["store_slug"] == current_slug and not removes_current:
                continue
            targets[item["store_slug"]] = {
                "user": item.get("user"), "masked_url": item.get("masked_url") or "",
                "revoked": item.get("revoked") is True, "current": False,
            }
        if removes_current and current_slug is not None:
            # During an open rotation the recorded slug belongs to the retired label, not to `local`
            label = self._label_of(repository, current_slug) or LOCAL_USER
            target = targets.setdefault(
                current_slug,
                {"user": label, "masked_url": (current or {}).get("masked_url") or "", "revoked": False},
            )
            target["current"] = True
        if not targets:
            if spec is not None and self.options.register_local:
                return "rejected", "register_local_enabled"
            return "rejected", "not_registered"

        present = self._store_slugs()
        if present is None:
            return "failed", "store_list_unavailable"

        refused = failed = False
        for slug, target in targets.items():
            outcome = self._remove_one(repository, spec, slug, target, present)
            refused = refused or outcome == "refused"
            failed = failed or outcome == "failed"
        if failed:
            return "failed", "remove_failed"
        if refused:
            return "refused", "in_use"
        return "done", ""

    def _remove_one(
        self, repository: str, spec: RepoSpec | None, slug: str, target: dict[str, Any], present: set[str]
    ) -> str:
        """DELETE one recorded slug; returns `removed`, `refused` or `failed`."""
        if slug in present:
            try:
                result = self.client.remove_repository(slug)
            except SupervisorRefused:
                return "failed"
            if result.in_use:
                self.state.add_leftover(
                    repository=repository,
                    store_slug=slug,
                    user=target["user"],
                    masked_url=target["masked_url"],
                    reason="in_use",
                    error="in_use",
                    error_status=result.status,
                    revoked=target["revoked"],
                )
                self.log.warning("store: %s leftover %s (%s)", repository, slug, "in_use")
                return "refused"
            if not (result.ok or result.not_found):
                # Unclear or failed: on record as `error` (the next store list drops it when the slug is gone)
                code, status = _detail(result)
                self.state.add_leftover(
                    repository=repository,
                    store_slug=slug,
                    user=target["user"],
                    masked_url=target["masked_url"],
                    reason="error",
                    error=code,
                    error_status=status,
                    revoked=target["revoked"],
                )
                self.log.warning("store: %s leftover %s (%s)", repository, slug, "error")
                return "failed"
        self._revoke_label(repository, target["user"], slug)
        self.state.drop_leftover(slug)
        if target["current"]:
            if spec is not None:
                self.state.set_repository(
                    spec.slug, in_store=False, error=None, store_slug=slug, masked_url=target["masked_url"]
                )
            elif self.state.leftovers(repository) or self.state.rotations(repository):
                # Kept while a leftover or the candidate of an open rotation is on record for it
                self.state.set_repository(
                    repository, in_store=False, error=None, store_slug=slug, masked_url=target["masked_url"],
                    configured=False,
                )
            else:
                self.state.drop_repository(repository)
        self.log.info("store: %s removed %s", repository, slug)
        return "removed"

    def after_cycle(self, status_doc: dict, head_changes: Iterable[str] = frozenset()) -> None:
        """Hook of the sync loop after every cycle: the registration pass, then at most one store reload.

        Only a head change of a repository whose URL was in the store before the pass counts; one added in this pass
        was cloned at its current head already.
        """
        changed = self.note_head_changes(head_changes)  # on record before the pass, which can be slow or fail
        try:
            self.register_pass(status_doc)
        finally:
            if changed or (self.reload_pending and self.window_open()):
                self.request_reload()

    def note_head_changes(self, head_changes: Iterable[str]) -> bool:
        """Put the reload owed for head changes of repositories whose URL is in the store on record.

        A state write only, never a Supervisor call. True when at least one of the changes counts.
        """
        in_store = set()
        for spec in self.options.repositories:
            current = self.state.repository(spec.slug)
            if current is not None and current.get("in_store") is True:
                in_store.add(spec.key)
        changed = bool({key.lower() for key in head_changes} & in_store)
        if changed:
            self._owe_reload()
        return changed

    def _owe_reload(self) -> None:
        self.reload_pending = True
        if self.state.reload_state()["pending"] is not True:
            self.state.set_reload(pending=True)

    def work_due(self) -> bool:
        """True when the sync wait loop should wake for Supervisor work: a request file, or a pending reload whose
        window is open."""
        valid, invalid = self._request_files()
        return bool(valid or invalid) or (self.reload_pending and self.window_open())

    def run_due(self) -> None:
        """Supervisor work of the wait loop; never fetches. Operator requests first (each file once; a file created
        meanwhile waits for the next call), then the pending reload when it is due."""
        valid, invalid = self._request_files()
        for path in invalid:
            self._drop_invalid(path)
        for path in valid:
            self._run_request(path)
        if self.reload_pending and self.window_open():
            self._send_reload()

    def window_open(self) -> bool:
        """True when no reload was attempted yet or a full sync interval has passed since the last attempt."""
        return self.last_reload_at is None or self.clock() - self.last_reload_at >= self.interval_seconds

    def request_reload(self) -> None:
        """Send a reload now when the window is open, else keep it as `pending` for the wait loop."""
        if self.window_open():
            self._send_reload()
            return
        self._owe_reload()
        remaining = self.interval_seconds - (self.clock() - (self.last_reload_at or 0.0))
        self.log.info("store reload: deferred until %s", utc_timestamp(self.wall() + remaining))

    def _send_reload(self) -> None:
        # The window closes before the call: an exception or a hung call never opens a reload storm (D-08)
        self.last_reload_at = self.clock()
        self._owe_reload()  # on record before the call: a stop while the Supervisor pulls leaves the reload owed
        requested = utc_timestamp(self.wall())
        crashed = ""
        try:
            result = self.client.reload_store()
        except SupervisorRefused as exc:
            result = CallResult(False, 0, message=_refused_code(exc))
        except Exception as exc:  # the reload stays owed; the next window retries it
            result = CallResult(False, 0, message="internal_error")
            crashed = f"internal error ({type(exc).__name__})"
        if result.ok:
            self.reload_pending = False
            self.state.set_reload(last_requested=requested, last_result="ok", pending=False, error=None)
            self.log.info("store reload: ok")
            return
        code, status = _detail(result)
        self.state.set_reload(
            last_requested=requested, last_result="failed", pending=True, error=code, error_status=status
        )
        # The Supervisor's own text goes to the log only (hashes masked, registered secrets scrubbed there)
        self.log.warning("store reload: failed: %s", crashed or mask_text(result.message) or f"http {result.status}")

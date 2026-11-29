"""Self-registration (app.registration) and the /data/supervisor.json contract (app.supervisor_state, D-28, D-29).

Registration runs against the in-process fake Supervisor with an injected clone callable (no network); a stub client
is used only where the fake cannot express the case (list order, non-list data, a 409 for an unlisted URL).
"""

from __future__ import annotations

import itertools
import json
import logging
import os
import re
import secrets
import stat
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterator

import fake_supervisor
import pytest

from app import supervisor, supervisor_state
from app.access import AccessStore
from app.options import Options, RepoSpec
from app.paths import Paths
from app.registration import LOCAL_USER, Registrar
from app.status import StatusWriter, read_status
from app.supervisor import DUPLICATE_ERROR_KEY, CallResult, SupervisorClient, store_slug
from app.supervisor_state import (
    ERROR_CODES,
    MESSAGE_FALLBACK,
    REGISTRATION_STATES,
    SupervisorStateWriter,
    read_supervisor_state,
    registration_message,
    registration_value,
    safe_message,
)
from app.urls import internal_base, store_url

HOST = "addon-host"
SPEC_A = RepoSpec("example-org", "private-addons")
SPEC_B = RepoSpec("example-org", "other")
UNSAFE_RE = re.compile(r"https?://|/repo/|[0-9a-fA-F]{32}|github_pat_|gh[pousr]_")


def _token() -> str:
    # Built at runtime so no token-shaped literal sits in the repository
    return "sentinel" + "-supervisor-" + secrets.token_hex(4)


@pytest.fixture(autouse=True)
def _ticking_clock(monkeypatch: pytest.MonkeyPatch) -> None:
    """Distinct timestamps, so `registered_at` moves are observable within one second."""
    counter = itertools.count()
    monkeypatch.setattr(
        supervisor_state, "utc_timestamp", lambda ts=None: f"2026-11-18T12:{next(counter) % 60:02d}:00Z"
    )


@pytest.fixture
def paths(tmp_path: Path) -> Paths:
    p = Paths.under(tmp_path)
    p.data_dir.mkdir(parents=True)
    return p


class Fake:
    """The in-process fake Supervisor plus its base URL; `clone` can be swapped per test."""

    def __init__(self) -> None:
        self.clones: list[str] = []
        self.clone_impl: Callable[[str], str] = lambda url: "Fixture"
        self.state = fake_supervisor.FakeState(_token(), clone=self._clone)
        self.server = fake_supervisor.serve(self.state)
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"

    def _clone(self, url: str) -> str:
        self.clones.append(url)
        return self.clone_impl(url)

    def client(self, token: str | None = None) -> SupervisorClient:
        return SupervisorClient(self.state.token if token is None else token, base=self.base)

    def calls(self) -> list[str]:
        return [f"{r['method']} {r['path']}" for r in self.state.requests]

    def posts(self) -> int:
        return sum(1 for r in self.state.requests if r["method"] == "POST")


@pytest.fixture
def fake() -> Iterator[Fake]:
    f = Fake()
    try:
        yield f
    finally:
        f.server.shutdown()
        f.server.server_close()


class StubClient:
    """Records calls and answers from preset results (only where the fake cannot express the case)."""

    def __init__(
        self,
        listing: CallResult,
        add: CallResult | None = None,
        reload: CallResult | Exception | None = None,
        remove: CallResult | None = None,
    ) -> None:
        self.listing = listing
        self.add = add or CallResult(True, 200, {})
        self.reload = reload or CallResult(True, 200, {})
        self.remove = remove or CallResult(True, 200, {})
        self.calls: list[str] = []

    def list_repositories(self) -> CallResult:
        self.calls.append("GET")
        return self.listing

    def add_repository(self, url: str) -> CallResult:
        self.calls.append("POST")
        return self.add

    def remove_repository(self, slug: str) -> CallResult:
        self.calls.append(f"DELETE {slug}")
        return self.remove

    def reload_store(self) -> CallResult:
        self.calls.append("RELOAD")
        if isinstance(self.reload, Exception):
            raise self.reload
        return self.reload


def _options(*specs: RepoSpec, register_local: bool = True) -> Options:
    return Options(repositories=specs or (SPEC_A, SPEC_B), register_local=register_local)


def _status(**statuses: str) -> dict:
    """Status doc as status.json holds it; keys `a`/`b` stand for SPEC_A/SPEC_B."""
    names = {"a": SPEC_A.slug, "b": SPEC_B.slug}
    return {"repositories": [{"repository": names[k], "status": v} for k, v in statuses.items()]}


def _registrar(paths: Paths, options: Options, client: Any) -> Registrar:
    return Registrar(paths, options, client, HOST, logging.getLogger("test.store"))


def _url(hash_: str, spec: RepoSpec = SPEC_A) -> str:
    return store_url(internal_base(HOST), spec.owner, spec.name, hash_)


def assert_d29_shape(doc: dict, options: Options) -> None:
    """D-29 interface and D-28 value set; reused by later plans."""
    repos = doc["repositories"]
    assert isinstance(repos, list)
    configured = [spec.slug for spec in options.repositories]
    assert [e["repository"] for e in repos[: len(configured)]] == configured
    for extra in repos[len(configured) :]:
        assert extra["configured"] is False
    for entry in repos:
        assert isinstance(entry["repository"], str)
        assert entry["registration"] in REGISTRATION_STATES
        if "message" in entry:
            message = entry["message"]
            assert isinstance(message, str) and message and len(message) <= 200
            assert not UNSAFE_RE.search(message)


def _doc(paths: Paths, options: Options) -> dict:
    doc = read_supervisor_state(paths)
    assert doc is not None
    assert_d29_shape(doc, options)
    return doc


def _entry(doc: dict, spec: RepoSpec) -> dict:
    return next(e for e in doc["repositories"] if e["repository"] == spec.slug)


def _seed_store(fake: Fake, url: str) -> None:
    """Put a URL into the fake store without an add request."""
    slug = store_slug(url)
    fake.state.repos[slug] = {"slug": slug, "name": "x", "source": url, "url": "", "maintainer": ""}


def _local(paths: Paths, spec: RepoSpec) -> dict | None:
    return AccessStore(paths).get(spec.slug, LOCAL_USER)


# --- registration pass ---------------------------------------------------------------------------------------------


def test_ok_and_missing_is_added_once(paths: Paths, fake: Fake) -> None:
    options = _options()
    registrar = _registrar(paths, options, fake.client())
    registrar.register_pass(_status(a="ok", b="pending"))
    assert fake.calls() == ["GET /store/repositories", "POST /store/repositories"]
    local = _local(paths, SPEC_A)
    assert local is not None and local["source"] == "system"
    assert paths.link_path(SPEC_A.owner, SPEC_A.name, local["hash"]).is_symlink()
    url = _url(local["hash"])
    assert fake.clones == [url]
    entry = _entry(_doc(paths, options), SPEC_A)
    assert entry["registration"] == "registered" and "message" not in entry
    assert entry["in_store"] is True and entry["error"] is None
    assert entry["store_slug"] == store_slug(url)
    assert "…" in entry["masked_url"] and local["hash"] not in entry["masked_url"]
    assert entry["registered_at"] is not None
    assert _local(paths, SPEC_B) is None
    assert _entry(_doc(paths, options), SPEC_B)["registration"] == "missing"


def test_already_present_needs_only_get(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    local = AccessStore(paths).add(SPEC_A.slug, LOCAL_USER, source="system", specs=options.repositories)
    url = _url(local["hash"])
    _seed_store(fake, url)
    _registrar(paths, options, fake.client()).register_pass(_status(a="ok"))
    assert fake.calls() == ["GET /store/repositories"]
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "registered"


def test_presence_does_not_depend_on_list_order(paths: Paths) -> None:
    options = _options()
    store = AccessStore(paths)
    items = []
    for spec in options.repositories:
        local = store.add(spec.slug, LOCAL_USER, source="system", specs=options.repositories)
        items.append({"slug": store_slug(_url(local["hash"], spec)), "url": "from repository.yaml"})
    results = []
    for listing in (items, list(reversed(items))):
        client = StubClient(CallResult(True, 200, listing))
        _registrar(paths, options, client).register_pass(_status(a="ok", b="ok"))
        assert client.calls == ["GET"]
        doc = _doc(paths, options)
        results.append([(e["registration"], e["store_slug"]) for e in doc["repositories"]])
    assert results[0] == results[1]
    assert [r for r, _ in results[0]] == ["registered", "registered"]


def test_url_field_is_never_used_for_presence(paths: Paths) -> None:
    options = _options(SPEC_A)
    local = AccessStore(paths).add(SPEC_A.slug, LOCAL_USER, source="system", specs=options.repositories)
    client = StubClient(CallResult(True, 200, [{"slug": "0000aaaa", "url": _url(local["hash"])}]))
    _registrar(paths, options, client).register_pass(_status(a="ok"))
    assert client.calls == ["GET", "POST"]


@pytest.mark.parametrize("status", ["pending", "no_repository_yaml", "not_found", "auth_failed", "fetch_failed"])
def test_no_registration_without_ok(paths: Paths, fake: Fake, status: str) -> None:
    options = _options(SPEC_A)
    _registrar(paths, options, fake.client()).register_pass(_status(a=status))
    entry = _entry(_doc(paths, options), SPEC_A)
    assert entry["registration"] == "missing" and entry["in_store"] is False
    assert _local(paths, SPEC_A) is None
    assert fake.posts() == 0 and fake.calls() == []


def test_register_local_false_without_entry_makes_no_call(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A, register_local=False)
    _registrar(paths, options, fake.client()).register_pass(_status(a="ok"))
    entry = _entry(_doc(paths, options), SPEC_A)
    assert entry["registration"] == "missing"
    assert entry["message"] == "Registration is turned off (register_local: false)"
    assert fake.calls() == [] and _local(paths, SPEC_A) is None


def test_register_local_false_only_stops_adding(paths: Paths, fake: Fake) -> None:
    options = _options(register_local=False)
    store = AccessStore(paths)
    listed = store.add(SPEC_A.slug, LOCAL_USER, source="system", specs=options.repositories)
    store.add(SPEC_B.slug, LOCAL_USER, source="system", specs=options.repositories)
    url = _url(listed["hash"])
    _seed_store(fake, url)
    _registrar(paths, options, fake.client()).register_pass(_status(a="ok", b="ok"))
    doc = _doc(paths, options)
    assert _entry(doc, SPEC_A)["registration"] == "registered"
    assert _entry(doc, SPEC_B)["registration"] == "missing"
    assert fake.calls() == ["GET /store/repositories"]


def test_duplicate_409_counts_as_registered(paths: Paths) -> None:
    options = _options(SPEC_A)
    client = StubClient(CallResult(True, 200, []), CallResult(False, 409, error_key=DUPLICATE_ERROR_KEY))
    _registrar(paths, options, client).register_pass(_status(a="ok"))
    assert client.calls == ["GET", "POST"]
    entry = _entry(_doc(paths, options), SPEC_A)
    assert entry["registration"] == "registered" and entry["error"] is None


def test_clone_failure_is_an_error_without_supervisor_text(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    def failing(url: str) -> str:
        raise ValueError(f"Can't clone {url}: git clone exited with 128")

    fake.clone_impl = failing
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    with caplog.at_level(logging.WARNING, logger="test.store"):
        registrar.register_pass(_status(a="ok"))
        registrar.register_pass(_status(a="ok"))
    assert fake.calls() == ["GET /store/repositories", "POST /store/repositories"] * 2
    entry = _entry(_doc(paths, options), SPEC_A)
    assert entry["registration"] == "error"
    assert (entry["error"], entry["error_status"]) == ("add_rejected", 400)
    assert entry["message"] == "The Supervisor rejected the store URL (HTTP 400)"
    text = paths.supervisor_state_file.read_text()
    local = _local(paths, SPEC_A)
    assert local is not None and local["hash"] not in text
    assert "Can't clone" not in text and "git clone" not in text
    failures = [r.getMessage() for r in caplog.records if "registration of" in r.getMessage()]
    assert len(failures) == 1
    assert local["hash"] not in failures[0] and local["hash"][:4] + "…" in failures[0]


def test_post_timeout_is_an_error_and_the_next_pass_starts_with_get(
    paths: Paths, fake: Fake, monkeypatch: pytest.MonkeyPatch
) -> None:
    release = threading.Event()

    def slow(url: str) -> str:
        release.wait(5)  # the Supervisor keeps cloning behind asyncio.shield
        return "Fixture"

    fake.clone_impl = slow
    monkeypatch.setitem(supervisor.TIMEOUTS, ("POST", "/store/repositories"), 0.2)
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    registrar.register_pass(_status(a="ok"))
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["registration"], entry["error"], entry["error_status"]) == ("error", "timeout", None)
    assert entry["message"] == "The Supervisor did not answer in time"
    release.set()
    deadline = time.monotonic() + 5
    while fake.posts() == 0 and time.monotonic() < deadline:
        time.sleep(0.01)
    registrar.register_pass(_status(a="ok"))
    assert fake.calls() == ["GET /store/repositories", "POST /store/repositories", "GET /store/repositories"]
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "registered"


def test_store_list_failure_keeps_in_store_and_recovers(paths: Paths, fake: Fake) -> None:
    options = _options()
    registrar = _registrar(paths, options, fake.client())
    registrar.register_pass(_status(a="ok", b="pending"))
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "registered"

    broken = _registrar(paths, options, fake.client(token=_token()))  # 403 from the middleware
    broken.register_pass(_status(a="ok", b="pending"))
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["error"], entry["error_status"]) == ("error", "store_list_unavailable", 403)
    assert entry["in_store"] is True
    assert entry["message"] == "Store list unavailable (HTTP 403)"
    assert _entry(doc, SPEC_B)["registration"] == "missing"
    assert doc["supervisor"]["last_status"] == 403
    assert fake.posts() == 1

    _registrar(paths, options, fake.client()).register_pass(_status(a="ok", b="pending"))
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["registration"], entry["error"], entry["error_status"]) == ("registered", None, None)
    assert fake.posts() == 1


def test_unreachable_supervisor(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    fake.server.shutdown()
    fake.server.server_close()
    _registrar(paths, options, fake.client()).register_pass(_status(a="ok"))
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["registration"], entry["error"], entry["in_store"]) == ("error", "unreachable", False)
    assert entry["message"] == "The Supervisor is unreachable"


def test_non_list_data_is_a_failed_contact(paths: Paths) -> None:
    options = _options(SPEC_A)
    client = StubClient(CallResult(True, 200, {"repositories": []}))
    _registrar(paths, options, client).register_pass(_status(a="ok"))
    assert client.calls == ["GET"]
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["error"], entry["error_status"]) == ("store_list_unavailable", 200)


def test_two_passes_and_a_restart_post_once(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    first = _registrar(paths, options, fake.client())
    first.register_pass(_status(a="ok"))
    first.register_pass(_status(a="ok"))
    hash_before = _local(paths, SPEC_A)["hash"]  # type: ignore[index]
    second = _registrar(paths, options, fake.client())
    second.register_pass(_status(a="ok"))
    assert fake.posts() == 1
    assert _local(paths, SPEC_A)["hash"] == hash_before  # type: ignore[index]
    assert len([e for e in AccessStore(paths).list_entries(SPEC_A.slug) if e["user"] == LOCAL_USER]) == 1


def test_empty_token_records_token_missing(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    _registrar(paths, options, fake.client(token="")).register_pass(_status(a="ok"))
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["registration"], entry["error"]) == ("error", "token_missing")
    assert entry["message"] == "No Supervisor token in the add-on environment"
    assert fake.state.requests == []


def test_exception_in_one_repository_spares_the_next(paths: Paths, fake: Fake, monkeypatch: pytest.MonkeyPatch) -> None:
    options = _options()
    registrar = _registrar(paths, options, fake.client())
    original = registrar.ensure_local

    def broken(spec: RepoSpec) -> dict:
        if spec == SPEC_A:
            raise RuntimeError("boom")
        return original(spec)

    monkeypatch.setattr(registrar, "ensure_local", broken)
    registrar.register_pass(_status(a="ok", b="ok"))
    doc = _doc(paths, options)
    assert (_entry(doc, SPEC_A)["registration"], _entry(doc, SPEC_A)["error"]) == ("error", "internal_error")
    assert _entry(doc, SPEC_B)["registration"] == "registered"


def test_state_file_mode_order_and_secrets(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_B, SPEC_A)
    _registrar(paths, options, fake.client()).register_pass(_status(a="ok", b="ok"))
    path = paths.supervisor_state_file
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o600
    doc = _doc(paths, options)
    assert [e["repository"] for e in doc["repositories"]] == [SPEC_B.slug, SPEC_A.slug]
    text = path.read_text()
    for spec in (SPEC_A, SPEC_B):
        assert _local(paths, spec)["hash"] not in text  # type: ignore[index]
    assert fake.state.token not in text
    assert not re.search(r"/repo/[^ \"]*[0-9a-f]{32}", text)


def test_after_cycle_runs_the_pass(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    _registrar(paths, options, fake.client()).after_cycle(_status(a="ok"))
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "registered"


# --- D-28: one registration value from four facts ------------------------------------------------------------------


def _expected(in_store: bool, error: str | None, configured: bool, has_leftover: bool) -> str:
    if error:
        return "error"
    if has_leftover or (not configured and in_store):
        return "leftover"
    return "registered" if in_store else "missing"


@pytest.mark.parametrize(
    ("in_store", "error", "configured", "has_leftover", "value"),
    [
        (False, None, False, False, "missing"),
        (False, None, False, True, "leftover"),
        (False, None, True, False, "missing"),
        (False, None, True, True, "leftover"),
        (False, "timeout", False, False, "error"),
        (False, "timeout", False, True, "error"),
        (False, "timeout", True, False, "error"),
        (False, "timeout", True, True, "error"),
        (True, None, False, False, "leftover"),
        (True, None, False, True, "leftover"),
        (True, None, True, False, "registered"),
        (True, None, True, True, "leftover"),
        (True, "timeout", False, False, "error"),
        (True, "timeout", False, True, "error"),
        (True, "timeout", True, False, "error"),
        (True, "timeout", True, True, "error"),
    ],
)
def test_registration_value_precedence(
    in_store: bool, error: str | None, configured: bool, has_leftover: bool, value: str
) -> None:
    got = registration_value(in_store=in_store, error=error, configured=configured, has_leftover=has_leftover)
    assert got == value == _expected(in_store, error, configured, has_leftover)


def test_registration_states_are_exactly_four() -> None:
    assert REGISTRATION_STATES == ("registered", "missing", "leftover", "error")


def test_seeded_foreign_values_are_recomputed(paths: Paths) -> None:
    options = _options(SPEC_A)
    seeded = {
        "schema": 1,
        "hostname": "old-host",
        "repositories": [
            {
                "repository": SPEC_A.slug,
                "registration": "pending",
                "message": "http://old-host:8080/repo/example-org/private-addons/" + "ab" * 16,
                "in_store": True,
                "store_slug": "0123abcd",
                "error": "not-a-code",
            },
            {"repository": "example-org/gone", "registration": "orphaned", "in_store": True, "store_slug": "4567cdef"},
            {"repository": "example-org/never", "registration": "missing"},
        ],
        "leftovers": "not a list",
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=options.repositories)
    assert writer.previous_hostname == "old-host"
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["error"], entry["store_slug"]) == ("registered", None, "0123abcd")
    assert "message" not in entry
    gone = doc["repositories"][1]
    assert (gone["repository"], gone["configured"], gone["registration"]) == ("example-org/gone", False, "leftover")
    assert gone["message"] == "No longer configured; its store repository is still listed"
    assert len(doc["repositories"]) == 2
    assert doc["leftovers"] == [] and doc["requests"] == []


def test_new_document_exists_before_any_pass(paths: Paths) -> None:
    options = _options()
    SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=options.repositories)
    doc = _doc(paths, options)
    assert doc["schema"] == 1 and doc["hostname"] == HOST and doc["register_local"] is True
    assert set(doc) >= {"schema", "updated", "register_local", "hostname", "supervisor", "reload", "repositories",
                        "leftovers", "requests"}
    for entry in doc["repositories"]:
        assert entry["registration"] == "missing"
        assert entry["message"] == "Not in the store yet; added after the next successful sync"


def test_registrar_writes_the_document_at_construction(paths: Paths) -> None:
    options = _options()
    _registrar(paths, options, StubClient(CallResult(True, 200, [])))
    assert [e["registration"] for e in _doc(paths, options)["repositories"]] == ["missing", "missing"]


def test_set_repository_rejects_unknown_error_codes(paths: Paths) -> None:
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    with pytest.raises(ValueError):
        writer.set_repository(SPEC_A.slug, in_store=False, error="boom")


# --- D-29: messages from fixed templates only ----------------------------------------------------------------------


def test_safe_message_falls_back_for_unsafe_text() -> None:
    assert safe_message("Can't remove 'http://h:8080/repo/o/r/abcd…'") == MESSAGE_FALLBACK
    assert safe_message("hash " + secrets.token_hex(16)) == MESSAGE_FALLBACK
    assert safe_message("token " + "gh" + "p_" + secrets.token_hex(8)) == MESSAGE_FALLBACK
    assert safe_message(None) is None
    assert safe_message("  \n ") is None
    assert safe_message("two\nlines") == "two lines"
    assert len(safe_message("x" * 500) or "") == 200


def test_registration_message_is_safe_for_every_combination() -> None:
    for value in REGISTRATION_STATES:
        for error in (None, *ERROR_CODES):
            for status in (None, 400, 503):
                for register_local in (True, False):
                    for configured in (True, False):
                        for reasons in ([], ["in_use"], ["in_use", "orphaned"]):
                            message = registration_message(
                                value,
                                error=error,
                                error_status=status,
                                register_local=register_local,
                                configured=configured,
                                leftover_reasons=reasons,
                            )
                            if value == "registered":
                                assert message is None
                                continue
                            assert isinstance(message, str) and message
                            assert safe_message(message) == message


# --- MRP-09: store reload gate (D-08, D-28) ------------------------------------------------------------------------

WALL = 1_800_000_000.0
INTERVAL = 300  # sync_interval 5 minutes


class Clock:
    """Monotonic fake clock for the reload window."""

    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def _gated(paths: Paths, options: Options, client: Any, clock: Clock) -> Registrar:
    return Registrar(paths, options, client, HOST, logging.getLogger("test.store"), clock=clock, wall=lambda: WALL)


def _gate_options(*specs: RepoSpec, register_local: bool = True) -> Options:
    return Options(repositories=specs or (SPEC_A, SPEC_B), register_local=register_local, sync_interval=5)


@pytest.fixture
def quiet_reload(monkeypatch: pytest.MonkeyPatch) -> None:
    """The fake's reload runs `git ls-remote` per store URL; the internal host does not exist here."""
    monkeypatch.setattr(fake_supervisor, "_ls_remote_head", lambda source: None)


def _registered_stub(paths: Paths, options: Options, reload: CallResult | Exception | None = None) -> StubClient:
    """A stub whose store lists the `local` URL of every configured repository."""
    store = AccessStore(paths)
    items = []
    for spec in options.repositories:
        local = store.add(spec.slug, LOCAL_USER, source="system", specs=options.repositories)
        items.append({"slug": store_slug(_url(local["hash"], spec))})
    return StubClient(CallResult(True, 200, items), reload=reload)


def _reload_doc(paths: Paths) -> dict:
    doc = read_supervisor_state(paths)
    assert doc is not None
    return doc["reload"]


def _store_lines(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.getMessage().startswith("store reload: ")]


@pytest.mark.usefixtures("quiet_reload")
def test_reload_after_a_head_change_of_a_registered_repository(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    options = _gate_options(SPEC_A)
    registrar = _gated(paths, options, fake.client(), Clock())
    registrar.after_cycle(_status(a="ok"))
    assert fake.calls() == ["GET /store/repositories", "POST /store/repositories"]
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert fake.calls()[2:] == ["GET /store/repositories", "POST /store/reload"]
    assert fake.state.reloads == 1
    state = _reload_doc(paths)
    assert (state["last_result"], state["pending"], state["message"]) == ("ok", False, "")
    assert state["last_requested"] == "2027-01-15T08:00:00Z"
    assert registrar.reload_pending is False
    assert _store_lines(caplog) == ["store reload: ok"]


@pytest.mark.usefixtures("quiet_reload")
def test_no_reload_for_repositories_outside_the_store_before_the_pass(paths: Paths, fake: Fake) -> None:
    # Added in this very pass: the add already cloned the current head
    options = _gate_options(SPEC_A)
    registrar = _gated(paths, options, fake.client(), Clock())
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert fake.calls() == ["GET /store/repositories", "POST /store/repositories"]
    # Registration off and nothing listed: missing
    other = Paths.under(paths.data_dir.parent / "other")
    other.data_dir.mkdir(parents=True)
    off = _gate_options(SPEC_B, register_local=False)
    client = StubClient(CallResult(True, 200, []))
    _gated(other, off, client, Clock()).after_cycle(_status(b="ok"), frozenset({SPEC_B.key}))
    assert "RELOAD" not in client.calls
    assert _entry(_doc(other, off), SPEC_B)["registration"] == "missing"
    assert fake.state.reloads == 0


def test_no_reload_for_an_error_without_a_listed_url(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    failing = StubClient(CallResult(False, 503))
    registrar = _gated(paths, options, failing, Clock())
    registrar.after_cycle(_status(a="ok"))
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "error"
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert "RELOAD" not in failing.calls


def test_reload_for_a_leftover_repository_whose_url_is_in_the_store(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    current = client.listing.data[0]["slug"]
    seeded = {
        "schema": 1,
        "repositories": [{"repository": SPEC_A.slug, "in_store": True, "store_slug": current}],
        "leftovers": [{"repository": SPEC_A.slug, "store_slug": "89abcdef", "user": "local.89abcdef",
                       "reason": "in_use"}],
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    registrar = _gated(paths, options, client, Clock())
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "leftover"
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert client.calls == ["GET", "RELOAD"]


def test_two_changed_repositories_give_one_reload(paths: Paths) -> None:
    options = _gate_options()
    client = _registered_stub(paths, options)
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok", b="ok"))
    assert client.calls == ["GET"]
    registrar.after_cycle(_status(a="ok", b="ok"), frozenset({SPEC_A.key, SPEC_B.key}))
    assert client.calls == ["GET", "GET", "RELOAD"]


def test_no_reload_without_change_and_no_calls_without_repositories(paths: Paths) -> None:
    options = _gate_options()
    client = _registered_stub(paths, options)
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok", b="ok"))
    registrar.after_cycle(_status(a="ok", b="ok"), frozenset())
    assert client.calls == ["GET", "GET"]
    empty = Paths.under(paths.data_dir.parent / "empty")
    empty.data_dir.mkdir(parents=True)
    nothing = StubClient(CallResult(True, 200, []))
    _gated(empty, Options(sync_interval=5), nothing, Clock()).after_cycle({"repositories": []}, frozenset())
    assert nothing.calls == []


def test_reload_inside_the_window_is_deferred_and_the_boundary_opens_it(
    paths: Paths, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    clock = Clock()
    registrar = _gated(paths, options, client, clock)
    registrar.after_cycle(_status(a="ok"))
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert client.calls.count("RELOAD") == 1
    assert registrar.interval_seconds == INTERVAL
    clock.now += INTERVAL - 1
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert client.calls.count("RELOAD") == 1
    assert registrar.reload_pending is True
    assert _reload_doc(paths)["pending"] is True
    assert registrar.window_open() is False
    lines = _store_lines(caplog)
    assert lines[0] == "store reload: ok"
    assert lines[1] == "store reload: deferred until 2027-01-15T08:00:01Z"
    clock.now += 1
    assert registrar.window_open() is True


def test_failed_reload_keeps_pending_and_closes_the_window(paths: Paths, caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO)
    options = _gate_options(SPEC_A)
    hash_ = secrets.token_hex(16)
    text = f"Can't pull {_url(hash_)}"
    client = _registered_stub(paths, options, reload=CallResult(False, 400, message=text))
    clock = Clock()
    registrar = _gated(paths, options, client, clock)
    registrar.after_cycle(_status(a="ok"))
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert client.calls.count("RELOAD") == 1
    state = _reload_doc(paths)
    assert (state["last_result"], state["pending"]) == ("failed", True)
    assert state["message"] == "The Supervisor answered HTTP 400"  # a fixed text; the Supervisor's goes to the log
    assert hash_ not in paths.supervisor_state_file.read_text()
    warnings = [r for r in caplog.records if r.levelno == logging.WARNING and "store reload" in r.getMessage()]
    assert len(warnings) == 1 and warnings[0].getMessage().startswith("store reload: failed: Can't pull ")
    assert hash_ not in warnings[0].getMessage()
    clock.now += INTERVAL - 1
    assert registrar.window_open() is False
    clock.now += 1
    assert registrar.window_open() is True


def test_reload_window_closes_before_the_call(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options, reload=RuntimeError("boom"))
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok"))
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert client.calls.count("RELOAD") == 1
    assert registrar.last_reload_at is not None
    assert registrar.window_open() is False
    assert registrar.reload_pending is True
    assert _reload_doc(paths)["pending"] is True


def test_set_reload_validates_and_takes_fixed_codes_only(paths: Paths) -> None:
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    assert writer.reload_state() == {"last_requested": None, "last_result": None, "pending": False, "message": ""}
    with pytest.raises(ValueError):
        writer.set_reload(last_result="maybe")
    with pytest.raises(ValueError):
        writer.set_reload(error=f"x {_url(secrets.token_hex(16))}")
    with pytest.raises(TypeError):
        writer.set_reload(message="free text")  # type: ignore[call-arg]
    writer.set_reload(last_result="failed", pending=True, error="http_error", error_status=503)
    state = writer.reload_state()
    assert state["pending"] is True and state["last_result"] == "failed"
    assert state["message"] == "The Supervisor answered HTTP 503"
    writer.set_reload(error="timeout")
    assert writer.reload_state()["message"] == "The Supervisor did not answer in time"
    writer.set_reload(error=None)
    assert writer.reload_state()["message"] == ""
    state["pending"] = False
    assert writer.reload_state()["pending"] is True  # a copy


def test_work_due_follows_pending_and_the_window(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    clock = Clock()
    registrar = _gated(paths, options, client, clock)
    assert registrar.work_due() is False  # nothing owed
    registrar.after_cycle(_status(a="ok"))
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    clock.now += 10
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert registrar.reload_pending is True
    assert registrar.work_due() is False  # owed, window closed
    registrar.run_due()
    assert client.calls.count("RELOAD") == 1
    clock.now += INTERVAL - 10
    assert registrar.work_due() is True  # boundary
    registrar.run_due()
    assert client.calls.count("RELOAD") == 2
    assert registrar.reload_pending is False and _reload_doc(paths)["pending"] is False
    assert registrar.work_due() is False
    registrar.run_due()
    assert client.calls.count("RELOAD") == 2


def test_restart_sends_a_persisted_pending_reload_after_the_first_cycle(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    clock = Clock()
    first = _gated(paths, options, client, clock)
    first.after_cycle(_status(a="ok"))
    first.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    clock.now += 1
    first.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert _reload_doc(paths)["pending"] is True
    restarted_client = StubClient(client.listing)
    restarted = _gated(paths, options, restarted_client, Clock())
    assert restarted.reload_pending is True and restarted.work_due() is True
    restarted.after_cycle(_status(a="ok"), frozenset())
    assert restarted_client.calls == ["GET", "RELOAD"]
    assert _reload_doc(paths)["pending"] is False
    restarted.after_cycle(_status(a="ok"), frozenset())
    assert restarted_client.calls == ["GET", "RELOAD", "GET"]


def test_restart_without_pending_and_unchanged_heads_sends_no_reload(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    first = _gated(paths, options, client, Clock())
    first.after_cycle(_status(a="ok"))
    first.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert _reload_doc(paths)["pending"] is False
    restarted_client = StubClient(client.listing)
    restarted = _gated(paths, options, restarted_client, Clock())
    assert restarted.work_due() is False
    restarted.after_cycle(_status(a="ok"), frozenset())
    assert restarted_client.calls == ["GET"]


# --- MRP-10: removal through the request queue (D-02, D-09, D-10, D-11, D-27, D-28, D-29) --------------------------

HEX32_RE = re.compile(r"[0-9a-fA-F]{32}")
INVALID_REQUEST_LINE = "ignored an invalid supervisor request file"


def _ok_status(*specs: RepoSpec) -> dict:
    return {"repositories": [{"repository": spec.slug, "status": "ok"} for spec in specs]}


def _register(paths: Paths, fake: Fake, *specs: RepoSpec) -> dict[str, dict]:
    """Register `specs` through the fake with register_local true; returns their `local` entries by key."""
    _registrar(paths, _options(*specs), fake.client()).register_pass(_ok_status(*specs))
    entries = {spec.key: _local(paths, spec) for spec in specs}
    assert all(entries.values())
    return entries  # type: ignore[return-value]


def _slug_of(entry: dict, spec: RepoSpec = SPEC_A) -> str:
    return store_slug(_url(entry["hash"], spec))


def _request(paths: Paths, repository: str = SPEC_A.slug, action: str = "remove", **extra: Any) -> str:
    """Write a request file like `mrp local remove` does; returns its id."""
    id_ = secrets.token_hex(8)
    directory = paths.supervisor_requests_dir
    directory.mkdir(parents=True, exist_ok=True)
    doc = {"id": id_, "action": action, "repository": repository, "created": "2026-11-18T12:00:00Z", **extra}
    (directory / f"{id_}.json").write_text(json.dumps(doc))
    return id_


def _deletes(fake: Fake) -> list[str]:
    return [r["slug"] for r in fake.state.requests if r["method"] == "DELETE"]


def _requests(paths: Paths) -> list[dict]:
    doc = read_supervisor_state(paths)
    assert doc is not None
    return doc["requests"]


def _outcome(paths: Paths) -> tuple[str, str]:
    last = _requests(paths)[-1]
    return last["result"], last["code"]


def _messages(caplog: pytest.LogCaptureFixture, level: int = logging.DEBUG) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.levelno >= level]


def _link(paths: Paths, entry: dict, spec: RepoSpec = SPEC_A) -> Path:
    return paths.link_path(spec.owner, spec.name, entry["hash"])


def test_remove_request_deletes_the_recorded_slug_and_revokes_local(paths: Paths, fake: Fake) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    slug = _slug_of(old)
    options = _options(SPEC_A, register_local=False)
    registrar = _registrar(paths, options, fake.client())
    id_ = _request(paths)
    assert registrar.work_due() is True
    registrar.run_due()
    assert _deletes(fake) == [slug] and slug not in fake.state.repos
    assert _local(paths, SPEC_A) is None and not os.path.lexists(_link(paths, old))
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"]) == ("missing", False)
    last = doc["requests"][-1]
    assert set(last) == {"id", "action", "repository", "result", "code", "finished"}
    assert (last["id"], last["action"], last["repository"], last["result"], last["code"]) == (
        id_, "remove", SPEC_A.slug, "done", "")
    assert list(paths.supervisor_requests_dir.iterdir()) == []
    assert registrar.work_due() is False


def test_remove_request_with_register_local_enabled_is_rejected(paths: Paths, fake: Fake) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    sent = len(fake.state.requests)
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    _request(paths)
    registrar.run_due()
    assert fake.state.requests[sent:] == []
    assert _outcome(paths) == ("rejected", "register_local_enabled")
    assert _local(paths, SPEC_A) == old
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "registered"


def test_unconfigured_repository_is_never_removed_by_a_pass_and_shows_leftover(paths: Paths, fake: Fake) -> None:
    _register(paths, fake, SPEC_A, SPEC_B)
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    for _ in range(3):
        registrar.after_cycle(_ok_status(SPEC_A))
    assert _deletes(fake) == []
    doc = _doc(paths, options)
    other = doc["repositories"][1]
    assert (other["repository"], other["configured"], other["registration"]) == (SPEC_B.slug, False, "leftover")
    assert _local(paths, SPEC_B) is not None


def test_remove_request_for_an_unconfigured_repository_drops_it(paths: Paths, fake: Fake) -> None:
    entries = _register(paths, fake, SPEC_A, SPEC_B)
    slug_b = _slug_of(entries[SPEC_B.key], SPEC_B)
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    _request(paths, SPEC_B.slug)
    registrar.run_due()
    assert _deletes(fake) == [slug_b]
    assert _outcome(paths) == ("done", "")
    doc = _doc(paths, options)
    assert [e["repository"] for e in doc["repositories"]] == [SPEC_A.slug]
    assert _local(paths, SPEC_B) is None
    assert _local(paths, SPEC_A) == entries[SPEC_A.key]


@pytest.mark.parametrize("repository", ["example-org/unknown", "not a repository", "../escape"])
def test_remove_request_for_an_unknown_repository_is_rejected(paths: Paths, repository: str) -> None:
    client = StubClient(CallResult(True, 200, []))
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), client)
    _request(paths, repository)
    registrar.run_due()
    assert client.calls == []
    assert _outcome(paths) == ("rejected", "repository_unknown")


def test_remove_request_with_a_failed_store_list_changes_nothing(paths: Paths, fake: Fake) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    options = _options(SPEC_A, register_local=False)
    before = read_supervisor_state(paths)
    client = StubClient(CallResult(False, 503))
    registrar = _registrar(paths, options, client)
    _request(paths)
    registrar.run_due()
    assert client.calls == ["GET"]
    assert _outcome(paths) == ("failed", "store_list_unavailable")
    assert _local(paths, SPEC_A) == old
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and doc["repositories"] == before["repositories"]


def _refused(paths: Paths, fake: Fake) -> tuple[Registrar, Options, dict, str]:
    """A registered repository whose removal the fake refuses (in use); register_local is false."""
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    slug = _slug_of(old)
    fake.state.in_use.add(slug)
    options = _options(SPEC_A, register_local=False)
    registrar = _registrar(paths, options, fake.client())
    _request(paths)
    registrar.run_due()
    return registrar, options, old, slug


def test_refused_remove_records_a_leftover_and_is_never_retried(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    registrar, options, old, slug = _refused(paths, fake)
    assert _deletes(fake) == [slug]
    assert _outcome(paths) == ("refused", "in_use")
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["repository"], leftover["store_slug"], leftover["user"]) == (SPEC_A.slug, slug, LOCAL_USER)
    assert (leftover["reason"], leftover["revoked"]) == ("in_use", False)
    assert "…" in leftover["masked_url"] and old["hash"] not in leftover["masked_url"]
    assert isinstance(leftover["since"], str) and leftover["since"].endswith("Z")
    assert leftover["message"] == "Still used by installed add-ons"
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"]) == ("leftover", True)
    assert entry["message"] == "1 old store repository left (in_use); see mrp local status"
    assert _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()
    store_warnings = [m for m in _messages(caplog, logging.WARNING) if m.startswith("store: ")]
    assert store_warnings == [f"store: {SPEC_A.slug} leftover {slug} (in_use)"]
    for _ in range(3):
        registrar.after_cycle(_ok_status(SPEC_A))
    assert _deletes(fake) == [slug]
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "leftover"
    assert not HEX32_RE.search(paths.supervisor_state_file.read_text())
    assert not HEX32_RE.search(caplog.text)


def test_dropping_a_leftover_while_listed_returns_to_registered(paths: Paths) -> None:
    options = _options(SPEC_A)
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=options.repositories)
    writer.set_repository(SPEC_A.slug, in_store=True, store_slug="0a1b2c3d", masked_url="masked")
    writer.add_leftover(
        repository=SPEC_A.slug, store_slug="11223344", user="local.11223344", masked_url="", reason="in_use"
    )
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "leftover"
    assert writer.drop_leftover("11223344") is True
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "registered"
    assert writer.drop_leftover("11223344") is False


def test_leftover_gone_from_the_store_is_dropped_by_the_pass_without_delete(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    registrar, options, old, slug = _refused(paths, fake)
    # The operator uninstalled the add-ons and removed the store repository in the Supervisor UI
    fake.state.in_use.discard(slug)
    fake.state.repos.pop(slug)
    caplog.set_level(logging.INFO)
    registrar.register_pass(_ok_status(SPEC_A))
    assert _deletes(fake) == [slug]
    doc = _doc(paths, options)
    assert doc["leftovers"] == []
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"]) == ("missing", False)
    assert _local(paths, SPEC_A) is None and not os.path.lexists(_link(paths, old))
    assert f"store: leftover {slug} of {SPEC_A.slug} is gone; dropped" in _messages(caplog, logging.INFO)


def test_unconfigured_repository_gone_from_the_store_is_dropped_without_delete_or_request(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    entry_b = _register(paths, fake, SPEC_B)[SPEC_B.key]
    fake.state.repos.pop(_slug_of(entry_b, SPEC_B))
    options = _options(SPEC_A, register_local=False)  # no `local` entry wanted or present for SPEC_A
    registrar = _registrar(paths, options, fake.client())
    assert len(_doc(paths, options)["repositories"]) == 2
    caplog.set_level(logging.INFO)
    sent = len(fake.state.requests)
    registrar.register_pass(_ok_status(SPEC_A))
    assert fake.calls()[sent:] == ["GET /store/repositories"]
    assert _deletes(fake) == []
    assert [e["repository"] for e in _doc(paths, options)["repositories"]] == [SPEC_A.slug]
    assert _local(paths, SPEC_B) is None
    line = f"store: {SPEC_B.slug} is no longer configured and its store repository is gone; local entry revoked"
    assert line in _messages(caplog, logging.INFO)


def test_repeated_remove_request_after_success_is_done_without_delete(paths: Paths, fake: Fake) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), fake.client())
    _request(paths)
    registrar.run_due()
    _request(paths)
    registrar.run_due()
    assert _deletes(fake) == [_slug_of(old)]
    assert [r["result"] for r in _requests(paths)] == ["done", "done"]


def test_remove_request_with_register_local_enabled_retries_only_leftovers(paths: Paths, fake: Fake) -> None:
    current = _register(paths, fake, SPEC_A)[SPEC_A.key]
    old_url = _url(secrets.token_hex(16))
    _seed_store(fake, old_url)
    old_slug = store_slug(old_url)
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    registrar.state.add_leftover(
        repository=SPEC_A.slug, store_slug=old_slug, user="local." + old_slug, masked_url="", reason="in_use",
        revoked=True,
    )
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "leftover"
    _request(paths)
    registrar.run_due()
    assert _deletes(fake) == [old_slug]
    assert _outcome(paths) == ("done", "")
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "registered"
    assert _local(paths, SPEC_A) == current and _slug_of(current) in fake.state.repos


def _write_raw(paths: Paths, name: str, content: str) -> Path:
    paths.supervisor_requests_dir.mkdir(parents=True, exist_ok=True)
    path = paths.supervisor_requests_dir / name
    path.write_text(content)
    return path


def _valid(id_: str, **changes: Any) -> str:
    doc = {"id": id_, "action": "remove", "repository": SPEC_A.slug, "created": "2026-11-18T12:00:00Z"}
    doc.update(changes)
    return json.dumps({k: v for k, v in doc.items() if v is not None})


@pytest.mark.parametrize(
    "kind", ["bad_name", "not_json", "missing_key", "revoke_old_key", "id_mismatch", "repository_type", "array"]
)
def test_invalid_request_file_is_deleted_without_supervisor_calls(
    paths: Paths, caplog: pytest.LogCaptureFixture, kind: str
) -> None:
    id_ = secrets.token_hex(8)
    name, content = f"{id_}.json", _valid(id_)
    if kind == "bad_name":
        name = "remove-me.json"
    elif kind == "not_json":
        content = "{not json"
    elif kind == "missing_key":
        content = _valid(id_, created=None)
    elif kind == "revoke_old_key":
        content = json.dumps({**json.loads(_valid(id_)), "revoke_old": True})
    elif kind == "id_mismatch":
        content = _valid(secrets.token_hex(8))
    elif kind == "repository_type":
        content = json.dumps({**json.loads(_valid(id_)), "repository": 123})
    else:
        content = "[]"
    path = _write_raw(paths, name, content)
    client = StubClient(CallResult(True, 200, []))
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), client)
    caplog.set_level(logging.INFO)
    assert registrar.work_due() is True
    registrar.run_due()
    assert not path.exists()
    assert client.calls == []
    assert _requests(paths) == []
    assert INVALID_REQUEST_LINE in _messages(caplog, logging.WARNING)
    assert registrar.work_due() is False


def test_symlinked_request_file_is_deleted_and_its_target_kept(paths: Paths, tmp_path: Path) -> None:
    id_ = secrets.token_hex(8)
    target = tmp_path / "target.json"
    target.write_text(_valid(id_))
    paths.supervisor_requests_dir.mkdir(parents=True)
    link = paths.supervisor_requests_dir / f"{id_}.json"
    link.symlink_to(target)
    client = StubClient(CallResult(True, 200, []))
    _registrar(paths, _options(SPEC_A, register_local=False), client).run_due()
    assert not os.path.lexists(link) and target.exists()
    assert client.calls == [] and _requests(paths) == []


def test_request_with_an_unknown_action_is_rejected_as_invalid_request(paths: Paths) -> None:
    client = StubClient(CallResult(True, 200, []))
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), client)
    id_ = _request(paths, action="purge")
    registrar.run_due()
    assert client.calls == []
    last = _requests(paths)[-1]
    assert (last["id"], last["result"], last["code"]) == (id_, "rejected", "invalid_request")


def _stub_registered(paths: Paths, options: Options) -> StubClient:
    """`local` entries listed by a stub store, with the slugs recorded by one pass."""
    client = _registered_stub(paths, options)
    _registrar(paths, options, client).register_pass(_ok_status(*options.repositories))
    client.calls.clear()
    return client


def test_request_file_is_unlinked_before_execution(paths: Paths) -> None:
    options = _options(SPEC_A, register_local=False)
    client = _stub_registered(paths, options)
    id_ = _request(paths)
    path = paths.supervisor_requests_dir / f"{id_}.json"
    seen: list[bool] = []
    listing = client.list_repositories

    def checking() -> CallResult:
        seen.append(path.exists())
        return listing()

    client.list_repositories = checking  # type: ignore[method-assign]
    _registrar(paths, options, client).run_due()
    assert seen == [False]
    assert _outcome(paths) == ("done", "")


def test_request_created_during_run_due_is_handled_in_the_next_run(paths: Paths) -> None:
    options = _options(SPEC_A, register_local=False)
    client = _stub_registered(paths, options)
    listing = client.list_repositories
    created: list[str] = []

    def adding() -> CallResult:
        if not created:
            created.append(_request(paths))
        return listing()

    client.list_repositories = adding  # type: ignore[method-assign]
    registrar = _registrar(paths, options, client)
    first = _request(paths)
    registrar.run_due()
    assert [r["id"] for r in _requests(paths)] == [first]
    assert registrar.work_due() is True
    registrar.run_due()
    assert [r["id"] for r in _requests(paths)] == [first, created[0]]
    assert registrar.work_due() is False


def test_work_due_follows_request_files_and_ignores_temporary_files(paths: Paths) -> None:
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), StubClient(CallResult(True, 200, [])))
    assert registrar.work_due() is False
    temporary = _write_raw(paths, ".0123456789abcdef.json.x1y2.tmp", "{}")
    (paths.supervisor_requests_dir / "subdir").mkdir()
    assert registrar.work_due() is False
    assert registrar.pending_requests() == []
    _request(paths)
    assert registrar.work_due() is True
    assert len(registrar.pending_requests()) == 1
    registrar.run_due()
    assert registrar.work_due() is False and temporary.exists()


def test_pending_requests_are_sorted_by_mtime_then_name(paths: Paths) -> None:
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), StubClient(CallResult(True, 200, [])))
    ids = [_request(paths) for _ in range(3)]
    for offset, id_ in enumerate(ids):
        stamp = 1_800_000_000 - offset
        os.utime(paths.supervisor_requests_dir / f"{id_}.json", (stamp, stamp))
    assert [p.stem for p in registrar.pending_requests()] == list(reversed(ids))


def test_record_request_keeps_the_last_twenty_and_validates(paths: Paths) -> None:
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    for index in range(supervisor_state.MAX_REQUESTS + 5):
        writer.record_request(id=f"{index:016x}", action="remove", repository=SPEC_A.slug, result="done")
    requests = _requests(paths)
    assert len(requests) == 20 and requests[0]["id"] == f"{5:016x}" and requests[-1]["id"] == f"{24:016x}"
    assert requests[-1]["code"] == "" and requests[-1]["finished"].endswith("Z")
    with pytest.raises(ValueError):
        writer.record_request(id="0" * 16, action="remove", repository=SPEC_A.slug, result="maybe")
    assert supervisor_state.REQUEST_RESULTS == ("done", "refused", "failed", "rejected")


def test_add_leftover_keeps_since_validates_reason_and_takes_fixed_codes_only(paths: Paths) -> None:
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    secret = secrets.token_hex(16)
    with pytest.raises(ValueError):
        writer.add_leftover(
            repository=SPEC_A.slug, store_slug="11223344", user=LOCAL_USER, masked_url="masked", reason="in_use",
            error=f"Can't remove 'http://{HOST}:8080/repo/example-org/private-addons/{secret}'",
        )
    writer.add_leftover(
        repository=SPEC_A.slug, store_slug="11223344", user=LOCAL_USER, masked_url="masked", reason="in_use",
        error="in_use", error_status=400,
    )
    (first,) = writer.leftovers(SPEC_A.slug.upper())
    assert first["message"] == "Still used by installed add-ons"
    writer.add_leftover(
        repository=SPEC_A.slug, store_slug="11223344", user=LOCAL_USER, masked_url="masked", reason="error",
        error="http_error", error_status=500,
    )
    (second,) = writer.leftovers()
    assert second["since"] == first["since"] and second["reason"] == "error"
    assert second["message"] == "The Supervisor answered HTTP 500"
    assert secret not in paths.supervisor_state_file.read_text()
    assert writer.leftovers("example-org/other") == []
    with pytest.raises(ValueError):
        writer.add_leftover(repository=SPEC_A.slug, store_slug="11223344", user=None, masked_url="", reason="gone")
    assert supervisor_state.LEFTOVER_REASONS == ("in_use", "error", "interrupted", "orphaned")


def test_drop_repository_removes_only_an_unconfigured_leftover_entry(paths: Paths) -> None:
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    writer.set_repository(SPEC_B.slug, in_store=True, store_slug="0a1b2c3d", configured=False)
    assert writer.unconfigured_repositories() == [SPEC_B.slug]
    assert writer.drop_repository(SPEC_A.slug) is False
    assert writer.drop_repository(SPEC_B.slug.upper()) is True
    assert [e["repository"] for e in _doc(paths, _options(SPEC_A))["repositories"]] == [SPEC_A.slug]
    assert writer.unconfigured_repositories() == []


def test_carried_leftovers_and_requests_are_type_checked(paths: Paths) -> None:
    secret = secrets.token_hex(16)
    seeded = {
        "schema": 1,
        "repositories": [{"repository": SPEC_A.slug, "in_store": True, "store_slug": "0a1b2c3d"}],
        "leftovers": [
            {"repository": SPEC_A.slug, "store_slug": "11223344", "user": "local", "reason": "in_use",
             "masked_url": f"http://x/{secret}", "message": secret, "revoked": "yes"},
            {"repository": SPEC_A.slug, "store_slug": "not-a-slug", "reason": "in_use"},
            {"repository": 7, "store_slug": "55667788", "reason": "in_use"},
        ],
        "requests": [{"id": f"{i:016x}", "result": "done"} for i in range(30)],
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    (leftover,) = writer.leftovers()
    assert leftover["store_slug"] == "11223344" and leftover["revoked"] is False
    assert leftover["masked_url"] == "" and secret not in json.dumps(leftover)
    assert len(_requests(paths)) == 20


def test_remove_request_with_another_delete_error_records_an_error_leftover(
    paths: Paths, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A, register_local=False)
    client = _stub_registered(paths, options)
    client.remove = CallResult(False, 500, message="boom")
    before = read_supervisor_state(paths)
    assert before is not None
    slug = before["repositories"][0]["store_slug"]
    local = _local(paths, SPEC_A)
    caplog.set_level(logging.WARNING)
    _request(paths)
    _registrar(paths, options, client).run_due()
    assert client.calls == ["GET", f"DELETE {slug}"]
    assert _outcome(paths) == ("failed", "remove_failed")
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"], leftover["revoked"]) == (
        slug, LOCAL_USER, "error", False)
    assert leftover["message"] == "The Supervisor answered HTTP 500"
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"], entry["store_slug"]) == ("leftover", True, slug)
    assert entry["message"] == "1 old store repository left (error); see mrp local status"
    assert _local(paths, SPEC_A) == local
    assert f"store: {SPEC_A.slug} leftover {slug} (error)" in _messages(caplog, logging.WARNING)


def test_remove_request_without_a_recorded_registration_is_not_registered(paths: Paths) -> None:
    client = StubClient(CallResult(True, 200, []))
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), client)
    _request(paths)
    registrar.run_due()
    assert client.calls == []
    assert _outcome(paths) == ("rejected", "not_registered")


def test_request_file_that_cannot_be_unlinked_never_runs_or_keeps_the_loop_busy(
    paths: Paths, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    client = StubClient(CallResult(True, 200, []))
    registrar = _registrar(paths, _options(SPEC_A, register_local=False), client)
    id_ = _request(paths)
    real_unlink = Path.unlink

    def refusing(self: Path, missing_ok: bool = False) -> None:
        if self.name == f"{id_}.json":
            raise PermissionError("read-only")
        real_unlink(self, missing_ok=missing_ok)

    monkeypatch.setattr(Path, "unlink", refusing)
    caplog.set_level(logging.INFO)
    registrar.run_due()
    assert client.calls == [] and _requests(paths) == []
    assert INVALID_REQUEST_LINE in _messages(caplog, logging.WARNING)
    assert registrar.work_due() is False


# --- MRP-10: rotation of the `local` user (D-09, D-10, D-11, D-28, D-29) -------------------------------------------


def _retired_entries(paths: Paths) -> list[dict]:
    return [e for e in AccessStore(paths).list_entries() if str(e.get("user", "")).startswith("local.")]


def _link_names(paths: Paths, spec: RepoSpec = SPEC_A) -> list[str]:
    directory = paths.access_root / spec.owner / spec.name
    return sorted(p.name for p in directory.iterdir()) if directory.is_dir() else []


def _rotate_setup(paths: Paths, fake: Fake) -> tuple[Registrar, Options, dict, str]:
    """A registered repository (register_local true) and a Registrar ready for a rotate request."""
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    options = _options(SPEC_A)
    return _registrar(paths, options, fake.client()), options, old, _slug_of(old)


class CheckingClient:
    """Wraps a real client; runs `check` right before the DELETE is sent."""

    def __init__(self, inner: SupervisorClient, check: Callable[[], None]) -> None:
        self.inner = inner
        self.check = check

    def __getattr__(self, name: str) -> Any:
        return getattr(self.inner, name)

    def remove_repository(self, slug: str) -> CallResult:
        self.check()
        return self.inner.remove_repository(slug)


def test_rotate_request_adds_the_new_url_first_then_removes_the_old_slug(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    registrar, options, old, old_slug = _rotate_setup(paths, fake)
    sent = len(fake.state.requests)
    caplog.set_level(logging.INFO)
    _request(paths, action="rotate")
    registrar.run_due()
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"] and new["source"] == "system"
    new_slug = _slug_of(new)
    assert fake.calls()[sent:] == [
        "GET /store/repositories", "POST /store/repositories", f"DELETE /store/repositories/{old_slug}",
    ]
    assert _outcome(paths) == ("done", "")
    assert _retired_entries(paths) == []
    assert not os.path.lexists(_link(paths, old)) and _link(paths, new).is_symlink()
    assert new_slug in fake.state.repos and old_slug not in fake.state.repos
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"], entry["store_slug"]) == ("registered", True, new_slug)
    assert "message" not in entry and doc["leftovers"] == []
    assert f"store: {SPEC_A.slug} rotated: new {new_slug} registered; old URL revoked" in _messages(caplog)
    assert not HEX32_RE.search(caplog.text) and not HEX32_RE.search(paths.supervisor_state_file.read_text())


def test_rotate_revokes_the_old_url_before_the_delete(paths: Paths, fake: Fake) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    options = _options(SPEC_A)
    seen: list[tuple[bool, bool]] = []

    def check() -> None:
        new = _local(paths, SPEC_A)
        seen.append((os.path.lexists(_link(paths, old)), new is not None and _link(paths, new).is_symlink()))

    registrar = _registrar(paths, options, CheckingClient(fake.client(), check))
    _request(paths, action="rotate")
    registrar.run_due()
    assert seen == [(False, True)]
    assert _outcome(paths) == ("done", "")
    _doc(paths, options)


def test_refused_rotation_records_a_revoked_in_use_leftover_and_is_never_retried(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    registrar, options, old, old_slug = _rotate_setup(paths, fake)
    fake.state.in_use.add(old_slug)
    caplog.set_level(logging.DEBUG)
    _request(paths, action="rotate")
    registrar.run_due()
    assert _outcome(paths) == ("refused", "in_use")
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"]
    new_slug = _slug_of(new)
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["repository"], leftover["store_slug"], leftover["user"]) == (
        SPEC_A.slug, old_slug, f"local.{old_slug}")
    assert (leftover["reason"], leftover["revoked"]) == ("in_use", True)
    assert "…" in leftover["masked_url"] and old["hash"] not in json.dumps(leftover)
    assert _retired_entries(paths) == []
    assert not os.path.lexists(_link(paths, old)) and _link(paths, new).is_symlink()
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"], entry["store_slug"]) == ("leftover", True, new_slug)
    assert entry["message"] == "1 old store repository left (in_use); see mrp local status"
    store_warnings = [m for m in _messages(caplog, logging.WARNING) if m.startswith("store: ")]
    assert store_warnings == [f"store: {SPEC_A.slug} leftover {old_slug} (in_use)"]
    for _ in range(3):
        registrar.after_cycle(_ok_status(SPEC_A))
    assert _deletes(fake) == [old_slug]
    doc = _doc(paths, options)
    assert _entry(doc, SPEC_A)["registration"] == "leftover" and len(doc["leftovers"]) == 1
    assert not HEX32_RE.search(paths.supervisor_state_file.read_text())
    assert not HEX32_RE.search(caplog.text)


def test_failed_add_rolls_the_rotation_back_and_keeps_the_old_url(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    registrar, options, old, old_slug = _rotate_setup(paths, fake)
    before = _entry(_doc(paths, options), SPEC_A)
    during: list[bool] = []

    def failing(url: str) -> str:
        during.append(_link(paths, old).is_symlink())
        raise ValueError(f"Can't clone {url}: git clone exited with 128")

    fake.clone_impl = failing
    caplog.set_level(logging.INFO)
    assert _link(paths, old).is_symlink()
    _request(paths, action="rotate")
    registrar.run_due()
    assert during == [True]
    assert _deletes(fake) == []
    assert _outcome(paths) == ("failed", "add_failed")
    assert _local(paths, SPEC_A) == old and _retired_entries(paths) == []
    assert _link_names(paths) == [old["hash"]] and _link(paths, old).is_symlink()
    after = _entry(_doc(paths, options), SPEC_A)
    for key in ("registration", "in_store", "store_slug", "masked_url", "registered_at"):
        assert after[key] == before[key]
    assert f"store: rotation of {SPEC_A.slug} failed; old registration kept" in _messages(caplog, logging.WARNING)
    assert not HEX32_RE.search(caplog.text)


def test_rotation_with_another_delete_error_records_an_error_leftover(paths: Paths) -> None:
    options = _options(SPEC_A)
    client = _stub_registered(paths, options)
    old = _local(paths, SPEC_A)
    old_slug = _slug_of(old)
    client.remove = CallResult(False, 500, message="boom")
    _request(paths, action="rotate")
    _registrar(paths, options, client).run_due()
    assert client.calls == ["GET", "POST", f"DELETE {old_slug}"]
    assert _outcome(paths) == ("failed", "remove_failed")
    assert not os.path.lexists(_link(paths, old)) and _retired_entries(paths) == []
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["reason"], leftover["revoked"]) == (old_slug, "error", True)
    entry = _entry(doc, SPEC_A)
    assert entry["registration"] == "leftover" and entry["store_slug"] == _slug_of(_local(paths, SPEC_A))


def test_rotate_request_with_register_local_disabled_is_rejected(paths: Paths, fake: Fake) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    sent = len(fake.state.requests)
    options = _options(SPEC_A, register_local=False)
    _request(paths, action="rotate")
    _registrar(paths, options, fake.client()).run_due()
    assert fake.state.requests[sent:] == []
    assert _outcome(paths) == ("rejected", "register_local_disabled")
    assert _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()
    _doc(paths, options)


def test_rotate_request_without_a_local_entry_is_not_registered(paths: Paths) -> None:
    client = StubClient(CallResult(True, 200, []))
    options = _options(SPEC_A)
    _request(paths, action="rotate")
    _registrar(paths, options, client).run_due()
    assert client.calls == []
    assert _outcome(paths) == ("rejected", "not_registered")
    assert AccessStore(paths).list_entries() == []
    _doc(paths, options)


@pytest.mark.parametrize("repository", ["example-org/unknown", "not a repository"])
def test_rotate_request_for_an_unconfigured_repository_is_rejected(paths: Paths, fake: Fake, repository: str) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    sent = len(fake.state.requests)
    options = _options(SPEC_A)
    _request(paths, repository, action="rotate")
    _registrar(paths, options, fake.client()).run_due()
    assert fake.state.requests[sent:] == []
    assert _outcome(paths) == ("rejected", "repository_unknown")
    assert _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()
    _doc(paths, options)


# --- MRP-10: leftovers after a crash, a hand edit or a hostname change (D-10, D-11, D-28; Pitfalls 5-7) ------------

OLD_HOST = "old-host"


def _interrupt_rotation(paths: Paths, fake: Fake, options: Options) -> tuple[dict, str]:
    """A registered repository whose rotation stopped between the retire write and the revoke."""
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    old_slug = _slug_of(old)
    AccessStore(paths).retire_and_replace(SPEC_A.slug, LOCAL_USER, f"local.{old_slug}", specs=options.repositories)
    return old, old_slug


def _leftover_warnings(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [m for m in _messages(caplog, logging.WARNING) if " leftover " in m]


def test_interrupted_rotation_is_revoked_by_the_pass_and_reported(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    assert _link(paths, old).is_symlink()
    registrar = _registrar(paths, options, fake.client())
    caplog.set_level(logging.INFO)
    for _ in range(3):
        registrar.register_pass(_ok_status(SPEC_A))
    assert _retired_entries(paths) == [] and not os.path.lexists(_link(paths, old))
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["repository"], leftover["store_slug"], leftover["user"]) == (
        SPEC_A.slug, old_slug, f"local.{old_slug}")
    assert (leftover["reason"], leftover["revoked"]) == ("interrupted", True)
    assert "…" in leftover["masked_url"] and old["hash"] not in json.dumps(leftover)
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"] and _slug_of(new) in fake.state.repos
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["store_slug"]) == ("leftover", _slug_of(new))
    assert _leftover_warnings(caplog) == [f"store: {SPEC_A.slug} leftover {old_slug} (interrupted)"]
    assert _deletes(fake) == []
    assert not HEX32_RE.search(caplog.text) and not HEX32_RE.search(paths.supervisor_state_file.read_text())


def test_interrupted_rotation_whose_slug_is_gone_is_revoked_without_a_leftover(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    fake.state.repos.pop(old_slug)
    caplog.set_level(logging.INFO)
    _registrar(paths, options, fake.client()).register_pass(_ok_status(SPEC_A))
    assert _retired_entries(paths) == [] and not os.path.lexists(_link(paths, old))
    doc = _doc(paths, options)
    assert doc["leftovers"] == []
    new = _local(paths, SPEC_A)
    assert new is not None
    assert (_entry(doc, SPEC_A)["registration"], _entry(doc, SPEC_A)["store_slug"]) == ("registered", _slug_of(new))
    assert _leftover_warnings(caplog) == [] and _deletes(fake) == []


def _hand_drop_local(paths: Paths, spec: RepoSpec = SPEC_A) -> None:
    """Remove the `local` entry from access.json the way a hand edit would (no lock, no link cleanup)."""
    doc = json.loads(paths.access_file.read_text())
    doc["entries"] = [
        e for e in doc["entries"] if not (e["repository"] == spec.slug and e["user"] == LOCAL_USER)
    ]
    paths.access_file.write_text(json.dumps(doc))


def test_hand_edited_local_entry_reports_the_old_slug_as_orphaned(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A)
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    old_slug = _slug_of(old)
    _hand_drop_local(paths)
    registrar = _registrar(paths, options, fake.client())
    caplog.set_level(logging.INFO)
    for _ in range(3):
        registrar.register_pass(_ok_status(SPEC_A))
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"] and _slug_of(new) in fake.state.repos
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"]) == (old_slug, None, "orphaned")
    assert old["hash"] not in json.dumps(leftover)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["store_slug"]) == ("leftover", _slug_of(new))
    assert _leftover_warnings(caplog) == [f"store: {SPEC_A.slug} leftover {old_slug} (orphaned)"]
    assert _deletes(fake) == [] and old_slug in fake.state.repos


def test_hostname_change_reports_the_old_slug_as_orphaned(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A)
    Registrar(paths, options, fake.client(), OLD_HOST, logging.getLogger("test.store")).register_pass(
        _ok_status(SPEC_A)
    )
    entry = _local(paths, SPEC_A)
    assert entry is not None
    old_slug = store_slug(store_url(internal_base(OLD_HOST), SPEC_A.owner, SPEC_A.name, entry["hash"]))
    assert old_slug in fake.state.repos
    caplog.set_level(logging.INFO)
    registrar = _registrar(paths, options, fake.client())
    hostname_line = "store: hostname changed since the last run; earlier store URLs are reported as leftovers"
    assert _messages(caplog, logging.WARNING).count(hostname_line) == 1
    for _ in range(2):
        registrar.register_pass(_ok_status(SPEC_A))
    new_slug = _slug_of(entry)
    assert new_slug != old_slug and new_slug in fake.state.repos
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"]) == (old_slug, None, "orphaned")
    assert (_entry(doc, SPEC_A)["registration"], _entry(doc, SPEC_A)["store_slug"]) == ("leftover", new_slug)
    assert doc["hostname"] == HOST
    assert _messages(caplog, logging.WARNING).count(hostname_line) == 1
    assert _leftover_warnings(caplog) == [f"store: {SPEC_A.slug} leftover {old_slug} (orphaned)"]
    assert _deletes(fake) == [] and _local(paths, SPEC_A) == entry


def test_same_hostname_logs_no_hostname_warning(paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture) -> None:
    _register(paths, fake, SPEC_A)
    caplog.set_level(logging.INFO)
    _registrar(paths, _options(SPEC_A), fake.client())
    assert not any("hostname changed" in m for m in _messages(caplog))


def test_remove_request_retries_an_orphaned_leftover(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    old_slug = _slug_of(old)
    _hand_drop_local(paths)
    registrar = _registrar(paths, options, fake.client())
    registrar.register_pass(_ok_status(SPEC_A))
    new = _local(paths, SPEC_A)
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "leftover"
    _request(paths)
    registrar.run_due()
    assert _deletes(fake) == [old_slug] and old_slug not in fake.state.repos
    assert _outcome(paths) == ("done", "")
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "registered"
    assert _local(paths, SPEC_A) == new and _link(paths, new).is_symlink()


# --- review fixes (02-REVIEW.md, 02-REVIEW-CODEX.md) ----------------------------------------------------------------


def _append_access_entries(paths: Paths, *entries: dict) -> None:
    """Add raw entries to access.json the way a hand edit (or an older version) would."""
    doc = json.loads(paths.access_file.read_text())
    doc["entries"].extend(entries)
    paths.access_file.write_text(json.dumps(doc))


def test_pass_revokes_only_system_entries_retired_by_a_rotation(paths: Paths, fake: Fake) -> None:
    """IN-01, M4: a `local.{8 hex}` label alone does not make an entry a rotation remnant."""
    options = _options(SPEC_A)
    _register(paths, fake, SPEC_A)
    created = "2026-01-01T00:00:00Z"
    foreign = {"repository": SPEC_A.slug, "user": "local.0a1b2c3d", "hash": secrets.token_hex(16),
               "created": created, "source": "cli"}
    unmarked = {"repository": SPEC_A.slug, "user": "local.4e5f6a7b", "hash": secrets.token_hex(16),
                "created": created, "source": "system"}
    _append_access_entries(paths, foreign, unmarked)
    registrar = _registrar(paths, options, fake.client())
    for _ in range(2):
        registrar.register_pass(_ok_status(SPEC_A))
    store = AccessStore(paths)
    assert store.get(SPEC_A.slug, "local.0a1b2c3d") == foreign
    assert store.get(SPEC_A.slug, "local.4e5f6a7b") == unmarked
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "registered"


# WR-06, H1: an interrupted rotation is settled by presence; the old URL serves until the new one is confirmed


def test_interrupted_rotation_keeps_the_old_url_while_the_new_one_is_not_wanted(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    sent = len(fake.state.requests)
    registrar = _registrar(paths, options, fake.client())
    for _ in range(2):
        registrar.register_pass(_status(a="fetch_failed"))
    assert fake.calls()[sent:] == ["GET /store/repositories"] * 2
    assert _link(paths, old).is_symlink() and len(_retired_entries(paths)) == 1
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"], entry["store_slug"]) == ("registered", True, old_slug)
    assert doc["leftovers"] == []


def test_interrupted_rotation_adds_the_new_url_before_it_revokes_the_old_one(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    during: list[bool] = []

    def cloning(url: str) -> str:
        during.append(_link(paths, old).is_symlink())  # the old URL serves while the Supervisor clones the new one
        return "Fixture"

    fake.clone_impl = cloning
    _registrar(paths, options, fake.client()).register_pass(_ok_status(SPEC_A))
    assert during == [True]
    assert not os.path.lexists(_link(paths, old)) and _retired_entries(paths) == []
    new = _local(paths, SPEC_A)
    assert new is not None and _slug_of(new) in fake.state.repos
    assert fake.posts() == 2  # the first registration and the recovered add; no second POST for the new URL


class Wall:
    """Wall clock for the rotation time bound; starts now, like the stamps access.json gets."""

    def __init__(self) -> None:
        self.now = time.time()

    def __call__(self) -> float:
        return self.now


BOUND = 2 * 15 * 60  # two sync intervals of the default options
ADD_TIMEOUT = 180  # client timeout of POST /store/repositories
WEEK = 7 * 24 * 3600


def _timed(paths: Paths, options: Options, client: Any, wall: Wall) -> Registrar:
    return Registrar(paths, options, client, HOST, logging.getLogger("test.store"), wall=wall)


def _rotations(paths: Paths) -> list[dict]:
    doc = read_supervisor_state(paths)
    assert doc is not None
    return doc["rotations"]


def _tombstones(paths: Paths) -> list[dict]:
    doc = read_supervisor_state(paths)
    assert doc is not None
    return doc["tombstones"]


def test_interrupted_rotation_whose_add_is_rejected_stays_open_until_the_bound(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    new = _local(paths, SPEC_A)
    assert new is not None
    during: list[bool] = []

    def failing(url: str) -> str:
        during.append(_link(paths, old).is_symlink())
        raise ValueError(f"Can't clone {url}: git clone exited with 128")

    fake.clone_impl = failing
    caplog.set_level(logging.INFO)
    wall = Wall()
    registrar = _timed(paths, options, fake.client(), wall)
    registrar.register_pass(_ok_status(SPEC_A))
    assert during == [True]
    # A rejection says nothing about an add that may still be running: both URLs keep serving
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1
    assert _link(paths, old).is_symlink() and _link(paths, new).is_symlink()
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["store_slug"], entry["error"]) == ("error", old_slug, "add_rejected")
    (record,) = doc["rotations"]
    assert (record["repository"], record["store_slug"], record["old_slug"]) == (SPEC_A.slug, _slug_of(new), old_slug)

    wall.now += BOUND
    posts = fake.posts()
    registrar.register_pass(_ok_status(SPEC_A))
    assert fake.posts() == posts  # past the bound the list decides; no further add
    assert _local(paths, SPEC_A) == old and _retired_entries(paths) == []
    assert _link_names(paths) == [old["hash"]] and _link(paths, old).is_symlink()
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["store_slug"], entry["error"]) == ("registered", old_slug, None)
    assert doc["leftovers"] == [] and doc["rotations"] == [] and _deletes(fake) == []
    line = f"store: interrupted rotation of {SPEC_A.slug} rolled back; old registration kept"
    assert line in _messages(caplog, logging.WARNING)
    assert not HEX32_RE.search(caplog.text)


def test_interrupted_rotation_with_register_local_off_stays_open_until_the_bound(paths: Paths, fake: Fake) -> None:
    old, old_slug = _interrupt_rotation(paths, fake, _options(SPEC_A))
    new = _local(paths, SPEC_A)
    assert new is not None
    options = _options(SPEC_A, register_local=False)
    sent = len(fake.state.requests)
    wall = Wall()
    registrar = _timed(paths, options, fake.client(), wall)
    registrar.register_pass(_ok_status(SPEC_A))
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1 and _link(paths, old).is_symlink()
    wall.now += BOUND
    registrar.register_pass(_ok_status(SPEC_A))
    assert fake.calls()[sent:] == ["GET /store/repositories"] * 2  # never an add with register_local off
    assert _local(paths, SPEC_A) == old and _retired_entries(paths) == [] and _link(paths, old).is_symlink()
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "registered" and _rotations(paths) == []


def test_interrupted_rotation_after_the_add_records_the_leftover_before_the_revoke(
    paths: Paths, fake: Fake, monkeypatch: pytest.MonkeyPatch
) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    new = _local(paths, SPEC_A)
    assert new is not None
    _seed_store(fake, _url(new["hash"]))  # the add reached the store before the stop
    registrar = _registrar(paths, options, fake.client())
    seen: list[list[str]] = []
    revoke = registrar.access.revoke

    def recording(*args: Any, **kwargs: Any) -> bool:
        doc = read_supervisor_state(paths)
        assert doc is not None
        seen.append([item["store_slug"] for item in doc["leftovers"]])
        return revoke(*args, **kwargs)

    monkeypatch.setattr(registrar.access, "revoke", recording)
    sent = len(fake.state.requests)
    registrar.register_pass(_ok_status(SPEC_A))
    assert fake.calls()[sent:] == ["GET /store/repositories"]
    assert seen == [[old_slug]]
    assert not os.path.lexists(_link(paths, old)) and _retired_entries(paths) == []
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["reason"], leftover["revoked"], leftover["user"]) == ("interrupted", True, f"local.{old_slug}")
    assert (_entry(doc, SPEC_A)["registration"], _entry(doc, SPEC_A)["store_slug"]) == ("leftover", _slug_of(new))


def test_rotation_stopped_before_the_delete_still_reports_the_old_store_repository(paths: Paths, fake: Fake) -> None:
    registrar, options, old, old_slug = _rotate_setup(paths, fake)

    def stop() -> None:
        raise RuntimeError("stopped")  # stand-in for a process that ends right before the DELETE

    registrar.client = CheckingClient(fake.client(), stop)  # type: ignore[assignment]
    _request(paths, action="rotate")
    registrar.run_due()
    assert _outcome(paths) == ("failed", "internal_error")
    assert not os.path.lexists(_link(paths, old)) and _deletes(fake) == []
    restarted = _registrar(paths, options, fake.client())
    restarted.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"]) == (old_slug, f"local.{old_slug}")
    assert (leftover["reason"], leftover["revoked"]) == ("interrupted", True)
    assert _entry(doc, SPEC_A)["registration"] == "leftover"
    assert old_slug in fake.state.repos and _deletes(fake) == []


def test_rotate_request_while_a_rotation_is_open_is_refused_without_a_call(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    new = _local(paths, SPEC_A)
    sent = len(fake.state.requests)
    registrar = _registrar(paths, options, fake.client())
    _request(paths, action="rotate")
    registrar.run_due()
    assert _outcome(paths) == ("failed", "rotation_pending")
    assert fake.calls()[sent:] == []
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1 and _link(paths, old).is_symlink()


# WR-01, H2: an add without an answer has an unknown outcome; it is checked against the store, never rolled back blind


def test_rotation_whose_add_lands_after_the_client_timeout_is_completed_by_the_next_pass(
    paths: Paths, fake: Fake, monkeypatch: pytest.MonkeyPatch
) -> None:
    registrar, options, old, old_slug = _rotate_setup(paths, fake)
    release = threading.Event()

    def slow(url: str) -> str:
        release.wait(5)  # the Supervisor keeps cloning behind asyncio.shield
        return "Fixture"

    fake.clone_impl = slow
    monkeypatch.setitem(supervisor.TIMEOUTS, ("POST", "/store/repositories"), 0.2)
    _request(paths, action="rotate")
    registrar.run_due()
    assert _outcome(paths) == ("failed", "add_unconfirmed")
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"]
    assert _link(paths, old).is_symlink() and _link(paths, new).is_symlink() and len(_retired_entries(paths)) == 1
    assert _deletes(fake) == []
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["registration"], entry["store_slug"]) == ("registered", old_slug)

    release.set()  # the Supervisor commits the add after the client gave up
    deadline = time.monotonic() + 5
    while _slug_of(new) not in fake.state.repos and time.monotonic() < deadline:
        time.sleep(0.01)
    assert _slug_of(new) in fake.state.repos
    registrar.register_pass(_ok_status(SPEC_A))
    assert not os.path.lexists(_link(paths, old)) and _retired_entries(paths) == []
    assert _local(paths, SPEC_A) == new and _link(paths, new).is_symlink()
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["reason"], leftover["revoked"]) == (old_slug, "interrupted", True)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["in_store"], entry["store_slug"]) == ("leftover", True, _slug_of(new))
    assert fake.posts() == 2 and _deletes(fake) == []  # no second add of the new URL, no DELETE from a pass


def _landing_stub(paths: Paths, options: Options, answer: CallResult, recheck: CallResult | None) -> StubClient:
    """A registered stub whose add returns `answer`; the next list is `recheck`, or the list plus the added URL."""
    client = _stub_registered(paths, options)
    items = list(client.listing.data)

    def add(url: str) -> CallResult:
        client.calls.append("POST")
        client.listing = recheck or CallResult(True, 200, items + [{"slug": store_slug(url)}])
        return answer

    client.add_repository = add  # type: ignore[method-assign]
    return client


@pytest.mark.parametrize("answer", [CallResult(False, 0, message="timeout"), CallResult(False, 0, message="unreachable")])
def test_rotation_whose_add_gets_no_answer_but_is_listed_goes_on(paths: Paths, answer: CallResult) -> None:
    options = _options(SPEC_A)
    client = _landing_stub(paths, options, answer, None)
    old = _local(paths, SPEC_A)
    assert old is not None
    old_slug = _slug_of(old)
    _request(paths, action="rotate")
    _registrar(paths, options, client).run_due()
    assert client.calls == ["GET", "POST", "GET", f"DELETE {old_slug}"]
    assert _outcome(paths) == ("done", "")
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"]
    assert _retired_entries(paths) == [] and not os.path.lexists(_link(paths, old))
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["store_slug"]) == ("registered", _slug_of(new)) and doc["leftovers"] == []


def test_rotation_whose_add_and_recheck_get_no_answer_keeps_both_urls(
    paths: Paths, caplog: pytest.LogCaptureFixture
) -> None:
    options = _options(SPEC_A)
    gone = CallResult(False, 0, message="unreachable")
    client = _landing_stub(paths, options, gone, gone)
    old = _local(paths, SPEC_A)
    assert old is not None
    caplog.set_level(logging.INFO)
    _request(paths, action="rotate")
    _registrar(paths, options, client).run_due()
    assert client.calls == ["GET", "POST", "GET"]
    assert _outcome(paths) == ("failed", "add_unconfirmed")
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"]
    assert _link(paths, old).is_symlink() and _link(paths, new).is_symlink() and len(_retired_entries(paths)) == 1
    assert _entry(_doc(paths, options), SPEC_A)["store_slug"] == _slug_of(old)
    assert any("is not confirmed yet" in m for m in _messages(caplog, logging.WARNING))
    assert not HEX32_RE.search(caplog.text)


# WR-04, H3: a leftover that names the active registration is no removal target and no leftover once it is wanted


def test_refused_removal_is_no_leftover_once_registration_is_on_again(
    paths: Paths, fake: Fake, caplog: pytest.LogCaptureFixture
) -> None:
    _, _, old, slug = _refused(paths, fake)
    options = _options(SPEC_A)  # the operator gave up and turned register_local back on
    registrar = _registrar(paths, options, fake.client())
    assert _entry(_doc(paths, options), SPEC_A)["registration"] == "leftover"
    caplog.set_level(logging.INFO)
    registrar.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert doc["leftovers"] == []
    assert (entry["registration"], entry["in_store"], entry["store_slug"]) == ("registered", True, slug)
    assert "message" not in entry and _local(paths, SPEC_A) == old
    assert f"store: leftover {slug} of {SPEC_A.slug} is the current registration again; dropped" in _messages(caplog)


def test_remove_request_never_targets_the_active_registration_through_an_old_refusal(paths: Paths, fake: Fake) -> None:
    _, _, old, slug = _refused(paths, fake)
    fake.state.in_use.discard(slug)  # the add-ons are gone; a DELETE would succeed now
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())  # no pass yet: the old refusal is still on record
    _request(paths)
    registrar.run_due()
    assert _outcome(paths) == ("rejected", "register_local_enabled")
    assert _deletes(fake) == [slug]  # only the refused one
    assert slug in fake.state.repos and _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()


def _moved(paths: Paths, options: Options, fake: Fake) -> Registrar:
    """The same /data under another hostname: the `local` entry now serves a different store URL."""
    return Registrar(paths, options, fake.client(), "other-host", logging.getLogger("test.store"))


def test_gone_leftover_revokes_local_only_while_it_is_that_store_repository(paths: Paths, fake: Fake) -> None:
    _, options, old, slug = _refused(paths, fake)  # leftover (slug, user `local`), register_local false
    fake.state.repos.pop(slug)  # removed in the Supervisor UI
    _moved(paths, options, fake).register_pass(_ok_status(SPEC_A))
    doc = read_supervisor_state(paths)
    assert doc is not None and doc["leftovers"] == []
    assert _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()


def test_remove_request_revokes_local_only_while_it_is_that_store_repository(paths: Paths, fake: Fake) -> None:
    _, options, old, slug = _refused(paths, fake)
    fake.state.in_use.discard(slug)
    registrar = _moved(paths, options, fake)
    _request(paths)
    registrar.run_due()
    assert _outcome(paths) == ("done", "")
    assert _deletes(fake) == [slug, slug] and slug not in fake.state.repos
    assert _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()


# WR-02: a recorded store slug is never replaced before a store list has compared it (orphan check)


def test_hostname_change_is_reported_as_orphaned_also_after_a_failed_first_list(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    Registrar(paths, options, fake.client(), OLD_HOST, logging.getLogger("test.store")).register_pass(
        _ok_status(SPEC_A)
    )
    entry = _local(paths, SPEC_A)
    assert entry is not None
    old_slug = store_slug(store_url(internal_base(OLD_HOST), SPEC_A.owner, SPEC_A.name, entry["hash"]))
    not_ready = StubClient(CallResult(False, 400, message="System is not ready with state: startup"))
    _registrar(paths, options, not_ready).register_pass(_ok_status(SPEC_A))
    kept = _entry(_doc(paths, options), SPEC_A)
    assert (kept["store_slug"], kept["in_store"], kept["error"]) == (old_slug, True, "store_list_unavailable")
    _registrar(paths, options, fake.client()).register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"]) == (old_slug, None, "orphaned")
    current = _entry(doc, SPEC_A)
    assert (current["registration"], current["store_slug"]) == ("leftover", _slug_of(entry))
    assert _slug_of(entry) in fake.state.repos and old_slug in fake.state.repos


@pytest.mark.parametrize(
    ("specs", "register_local", "statuses"),
    [
        ((SPEC_A,), True, {"a": "fetch_failed"}),  # nothing wants a registration: no early return without a list
        ((SPEC_A,), False, {"a": "ok"}),
        ((SPEC_A, SPEC_B), True, {"a": "fetch_failed", "b": "ok"}),  # another repository causes the list
    ],
)
def test_lost_local_entry_is_reported_as_orphaned_also_when_it_is_not_registered_again(
    paths: Paths, fake: Fake, specs: tuple, register_local: bool, statuses: dict
) -> None:
    old = _register(paths, fake, SPEC_A)[SPEC_A.key]
    old_slug = _slug_of(old)
    _hand_drop_local(paths)
    options = _options(*specs, register_local=register_local)
    registrar = _registrar(paths, options, fake.client())
    registrar.register_pass(_status(**statuses))
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"]) == (old_slug, None, "orphaned")
    assert _entry(doc, SPEC_A)["registration"] == "leftover" and _local(paths, SPEC_A) is None
    registrar.register_pass(_status(**statuses))
    assert len(_doc(paths, options)["leftovers"]) == 1 and _deletes(fake) == []


def test_removed_registration_is_not_reported_as_orphaned(paths: Paths, fake: Fake) -> None:
    _register(paths, fake, SPEC_A)
    options = _options(SPEC_A, register_local=False)
    registrar = _registrar(paths, options, fake.client())
    _request(paths)
    registrar.run_due()
    assert _outcome(paths) == ("done", "")
    for _ in range(2):
        registrar.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "missing"


# WR-03, M6: facts of a repository that is no longer configured follow every successful store list


def test_unconfigured_repository_recovers_from_a_carried_list_error_to_leftover(paths: Paths, fake: Fake) -> None:
    _register(paths, fake, SPEC_A, SPEC_B)
    both = _options(SPEC_A, SPEC_B)
    down = StubClient(CallResult(False, 0, message="unreachable"))
    _registrar(paths, both, down).register_pass(_ok_status(SPEC_A, SPEC_B))
    assert _entry(_doc(paths, both), SPEC_B)["error"] == "unreachable"
    options = _options(SPEC_A)  # SPEC_B leaves the options; the add-on restarts
    registrar = _registrar(paths, options, fake.client())
    other = _doc(paths, options)["repositories"][1]
    assert (other["repository"], other["configured"], other["error"]) == (SPEC_B.slug, False, None)
    for _ in range(2):
        registrar.register_pass(_ok_status(SPEC_A))
    other = _doc(paths, options)["repositories"][1]
    assert (other["configured"], other["registration"], other["in_store"], other["error"]) == (
        False, "leftover", True, None)
    assert other["message"] == "No longer configured; its store repository is still listed"
    assert _local(paths, SPEC_B) is not None and _deletes(fake) == []


def test_unconfigured_repository_whose_add_landed_after_a_client_error_becomes_leftover(
    paths: Paths, fake: Fake
) -> None:
    both = (SPEC_A, SPEC_B)
    local = AccessStore(paths).add(SPEC_B.slug, LOCAL_USER, source="system", specs=both)
    slug = _slug_of(local, SPEC_B)
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=both)
    writer.set_repository(SPEC_B.slug, in_store=False, error="timeout", store_slug=slug, masked_url="masked")
    _seed_store(fake, _url(local["hash"], SPEC_B))  # the Supervisor finished the add after the client gave up
    options = _options(SPEC_A)
    registrar = _registrar(paths, options, fake.client())
    registrar.register_pass(_ok_status(SPEC_A))
    other = _doc(paths, options)["repositories"][1]
    assert (other["repository"], other["configured"], other["registration"], other["in_store"], other["error"]) == (
        SPEC_B.slug, False, "leftover", True, None)
    sent = len(fake.state.requests)
    registrar.register_pass(_ok_status(SPEC_A))
    assert fake.calls()[sent:] == ["GET /store/repositories"]
    assert _doc(paths, options)["repositories"][1] == other  # unchanged facts keep their `last_checked`


# WR-05, M5: an owed store reload is on record before any slow step and survives a stop


def test_owed_reload_is_on_record_before_the_pass_and_survives_a_failing_pass(
    paths: Paths, monkeypatch: pytest.MonkeyPatch
) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok"))
    seen: list[bool] = []

    def failing(status_doc: dict) -> None:
        seen.append(_reload_doc(paths)["pending"])
        raise RuntimeError("boom")

    monkeypatch.setattr(registrar, "register_pass", failing)
    with pytest.raises(RuntimeError):
        registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert seen == [True]
    assert client.calls.count("RELOAD") == 1 and _reload_doc(paths)["pending"] is False


def test_owed_reload_is_on_record_during_the_reload_call(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok"))
    during: list[bool] = []
    reload = client.reload_store

    def watched() -> CallResult:
        during.append(_reload_doc(paths)["pending"])
        return reload()

    client.reload_store = watched  # type: ignore[method-assign]
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert during == [True] and _reload_doc(paths)["pending"] is False


def test_restart_before_the_reload_decision_keeps_the_reload_owed(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    first = _gated(paths, options, client, Clock())
    first.after_cycle(_status(a="ok"))
    # The sync recorded a new head; the process stops before the pass and the reload decision
    assert first.note_head_changes([SPEC_A.key.upper()]) is True
    assert client.calls.count("RELOAD") == 0 and _reload_doc(paths)["pending"] is True
    restarted_client = StubClient(client.listing)
    restarted = _gated(paths, options, restarted_client, Clock())
    restarted.after_cycle(_status(a="ok"), frozenset())  # the head equals the carried one: no change this time
    assert restarted_client.calls == ["GET", "RELOAD"]
    assert _reload_doc(paths)["pending"] is False


def test_restart_during_the_reload_call_keeps_the_reload_owed(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    first = _gated(paths, options, client, Clock())
    first.after_cycle(_status(a="ok"))

    def killed() -> CallResult:
        raise KeyboardInterrupt  # the process ends while the Supervisor still pulls

    client.reload_store = killed  # type: ignore[method-assign]
    with pytest.raises(KeyboardInterrupt):
        first.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))
    assert _reload_doc(paths)["pending"] is True
    restarted_client = StubClient(client.listing)
    restarted = _gated(paths, options, restarted_client, Clock())
    restarted.after_cycle(_status(a="ok"), frozenset())
    assert restarted_client.calls == ["GET", "RELOAD"] and _reload_doc(paths)["pending"] is False


def test_head_change_outside_the_store_owes_no_reload(paths: Paths) -> None:
    options = _gate_options(SPEC_A, SPEC_B)
    registrar = _gated(paths, options, StubClient(CallResult(True, 200, [])), Clock())
    assert registrar.note_head_changes([SPEC_A.key, "example-org/unknown"]) is False
    assert registrar.reload_pending is False and _reload_doc(paths)["pending"] is False


# M2: Supervisor error text never reaches /data/supervisor.json; the file keeps fixed codes and fixed messages


def _credentials() -> tuple[str, str]:
    """Token-shaped sentinels, built at runtime so no such literal sits in the repository."""
    return "gh" + "p_" + secrets.token_hex(18), "Bearer " + secrets.token_urlsafe(24)


def test_echoed_credential_in_list_and_reload_errors_never_reaches_the_state_file(paths: Paths) -> None:
    pat, bearer = _credentials()
    echo = f"denied: {bearer} {pat}"
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options, reload=CallResult(False, 500, message=echo))
    listed = client.listing
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok"))
    registrar.after_cycle(_status(a="ok"), frozenset({SPEC_A.key}))  # the reload fails with the echo
    client.listing = CallResult(False, 400, message=echo)
    registrar.register_pass(_status(a="ok"))  # the store list fails with the echo
    client.listing = listed
    text = paths.supervisor_state_file.read_text()
    assert pat not in text and bearer not in text and "denied" not in text
    doc = read_supervisor_state(paths)
    assert doc is not None
    assert doc["reload"]["message"] == "The Supervisor answered HTTP 500"
    assert (doc["supervisor"]["last_status"], doc["supervisor"]["last_error"]) == (400, "http_error")
    entry = _entry(doc, SPEC_A)
    assert (entry["error"], entry["message"]) == ("store_list_unavailable", "Store list unavailable (HTTP 400)")
    registrar.register_pass(_status(a="ok"))
    doc = read_supervisor_state(paths)
    assert doc is not None and doc["supervisor"]["last_error"] is None


def test_echoed_credential_in_removal_errors_never_reaches_the_state_file(paths: Paths) -> None:
    pat, bearer = _credentials()
    echo = f"{bearer} {pat}"
    options = _options(SPEC_A)
    client = _stub_registered(paths, options)
    client.remove = CallResult(False, 500, message=f"boom {echo}")
    _request(paths, action="rotate")
    _registrar(paths, options, client).run_due()  # the DELETE of the old slug fails with the echo
    assert _outcome(paths) == ("failed", "remove_failed")
    doc = _doc(paths, options)
    (failed,) = doc["leftovers"]
    assert (failed["reason"], failed["message"]) == ("error", "The Supervisor answered HTTP 500")

    client.remove = CallResult(False, 400, message=f"Can't remove '{echo}'. It's used by installed apps")
    _request(paths)
    _registrar(paths, options, client).run_due()  # the retry of that leftover is refused with the echo
    assert _outcome(paths) == ("refused", "in_use")
    doc = _doc(paths, options)
    (refused,) = doc["leftovers"]
    assert (refused["reason"], refused["message"]) == ("in_use", "Still used by installed add-ons")
    text = paths.supervisor_state_file.read_text()
    assert pat not in text and bearer not in text and "boom" not in text and "Can't remove" not in text


def test_carried_supervisor_text_is_dropped_and_fixed_messages_are_kept(paths: Paths) -> None:
    pat, bearer = _credentials()
    seeded = {
        "schema": 1,
        "reload": {"last_result": "failed", "pending": True, "message": f"Can't pull: {bearer}"},
        "supervisor": {"last_contact": "2026-11-18T12:00:00Z", "last_status": 400, "last_error": f"denied {pat}"},
        "repositories": [{"repository": SPEC_A.slug, "in_store": True, "store_slug": "0a1b2c3d"}],
        "leftovers": [
            {"repository": SPEC_A.slug, "store_slug": "11223344", "user": "local.11223344", "reason": "in_use",
             "message": f"Can't remove '{pat}'. It's used by installed apps"},
            {"repository": SPEC_A.slug, "store_slug": "55667788", "user": "local.55667788", "reason": "error",
             "message": "The Supervisor answered HTTP 502"},
        ],
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    text = paths.supervisor_state_file.read_text()
    assert pat not in text and bearer not in text
    assert writer.reload_state()["message"] == "" and writer.reload_state()["pending"] is True
    assert [item["message"] for item in writer.leftovers()] == ["", "The Supervisor answered HTTP 502"]
    assert writer.snapshot()["supervisor"]["last_error"] is None
    with pytest.raises(ValueError):
        writer.set_contact(400, f"denied {pat}")


# L1: a failed explicit DELETE leaves an `error` leftover; the next store list resolves an unclear outcome


def test_failed_removal_that_went_through_is_resolved_by_the_next_pass(paths: Paths) -> None:
    options = _options(SPEC_A, register_local=False)
    client = _stub_registered(paths, options)
    local = _local(paths, SPEC_A)
    assert local is not None
    client.remove = CallResult(False, 0, message="timeout")
    registrar = _registrar(paths, options, client)
    _request(paths)
    registrar.run_due()
    assert _outcome(paths) == ("failed", "remove_failed")
    (leftover,) = _doc(paths, options)["leftovers"]
    assert (leftover["reason"], leftover["message"]) == ("error", "The Supervisor did not answer in time")
    assert _link(paths, local).is_symlink()
    client.listing = CallResult(True, 200, [])  # the Supervisor finished the removal after the client gave up
    registrar.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert doc["leftovers"] == [] and (entry["registration"], entry["in_store"]) == ("missing", False)
    assert _local(paths, SPEC_A) is None and not os.path.lexists(_link(paths, local))


def test_failed_retry_replaces_an_older_refusal_reason(paths: Paths) -> None:
    options = _options(SPEC_A, register_local=False)
    client = _stub_registered(paths, options)
    registrar = _registrar(paths, options, client)
    client.remove = CallResult(False, 400, message="Can't remove 'x'. It's used by installed apps")
    _request(paths)
    registrar.run_due()
    (refused,) = _doc(paths, options)["leftovers"]
    assert refused["reason"] == "in_use"
    client.remove = CallResult(False, 0, message="unreachable")
    _request(paths)
    registrar.run_due()
    assert _outcome(paths) == ("failed", "remove_failed")
    (failed,) = _doc(paths, options)["leftovers"]
    assert (failed["reason"], failed["message"]) == ("error", "The Supervisor is unreachable")
    assert failed["since"] == refused["since"] and failed["store_slug"] == refused["store_slug"]


# F3: the reload debt is durable before the new head is; a stop between the two writes loses nothing


def _record_head(writer: StatusWriter, head: str) -> None:
    writer.record(
        SPEC_A.slug, status="ok", message="", branch="main", branch_source="upstream_default", head=head, addons=[],
        refs_changed=True,
    )


def _status_head(paths: Paths) -> str:
    doc = read_status(paths)
    assert doc is not None
    return doc["repositories"][0]["head"]


def test_stop_between_the_reload_debt_and_the_head_write_loses_no_reload(paths: Paths) -> None:
    options = _gate_options(SPEC_A)
    client = _registered_stub(paths, options)
    registrar = _gated(paths, options, client, Clock())
    registrar.after_cycle(_status(a="ok"))  # the URL is in the store
    writer = StatusWriter(paths, options.repositories, False, 5)
    old, new = "1111111111aa", "2222222222bb"
    _record_head(writer, old)  # a first-ever head is no change

    def stop_after_the_debt(key: str) -> None:
        registrar.note_head_changes([key])
        raise KeyboardInterrupt  # the process ends between the two writes

    writer.on_head_change = stop_after_the_debt
    with pytest.raises(KeyboardInterrupt):
        _record_head(writer, new)
    assert _status_head(paths) == old  # the new head never became durable ...
    assert _reload_doc(paths)["pending"] is True  # ... the reload it owes did
    assert client.calls.count("RELOAD") == 0

    restarted_client = StubClient(client.listing)
    restarted = _gated(paths, options, restarted_client, Clock())
    again = StatusWriter(paths, options.repositories, False, 5)
    again.on_head_change = lambda key: restarted.note_head_changes([key]) and None
    again.begin_cycle("startup")
    _record_head(again, new)
    assert again.head_changes == {SPEC_A.key} and _status_head(paths) == new
    restarted.after_cycle(again.snapshot(), frozenset(again.head_changes))
    assert restarted_client.calls == ["GET", "RELOAD"] and _reload_doc(paths)["pending"] is False


# F4: `revoked` of a leftover is true only after the link is gone, and follows the access state at every start


def _stopping_revoke(registrar: Registrar, monkeypatch: pytest.MonkeyPatch) -> None:
    """The process ends right before the access revoke."""

    def stopped(*args: Any, **kwargs: Any) -> bool:
        raise RuntimeError("stopped")

    monkeypatch.setattr(registrar.access, "revoke", stopped)


def test_rotation_stopped_before_the_revoke_does_not_call_the_old_url_revoked(
    paths: Paths, fake: Fake, monkeypatch: pytest.MonkeyPatch
) -> None:
    registrar, options, old, old_slug = _rotate_setup(paths, fake)
    _stopping_revoke(registrar, monkeypatch)
    _request(paths, action="rotate")
    registrar.run_due()
    assert _outcome(paths) == ("failed", "internal_error")
    (leftover,) = _doc(paths, options)["leftovers"]
    assert (leftover["store_slug"], leftover["revoked"]) == (old_slug, False)
    assert _link(paths, old).is_symlink()  # the old URL does serve, as the record says

    restarted = _registrar(paths, options, fake.client())
    restarted.register_pass(_ok_status(SPEC_A))
    (leftover,) = _doc(paths, options)["leftovers"]
    assert (leftover["store_slug"], leftover["revoked"]) == (old_slug, True)
    assert not os.path.lexists(_link(paths, old)) and _retired_entries(paths) == []


def test_pass_stopped_before_the_revoke_does_not_call_the_old_url_revoked(
    paths: Paths, fake: Fake, monkeypatch: pytest.MonkeyPatch
) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)
    new = _local(paths, SPEC_A)
    assert new is not None
    _seed_store(fake, _url(new["hash"]))
    registrar = _registrar(paths, options, fake.client())
    _stopping_revoke(registrar, monkeypatch)
    registrar.register_pass(_ok_status(SPEC_A))
    (leftover,) = _doc(paths, options)["leftovers"]
    assert (leftover["store_slug"], leftover["reason"], leftover["revoked"]) == (old_slug, "interrupted", False)
    assert _link(paths, old).is_symlink()


def test_revoked_flag_follows_the_access_state_at_start_without_a_supervisor_call(paths: Paths, fake: Fake) -> None:
    options = _options(SPEC_A)
    old, old_slug = _interrupt_rotation(paths, fake, options)  # the retired entry `local.{old slug}` still serves
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=options.repositories)
    writer.add_leftover(
        repository=SPEC_A.slug, store_slug=old_slug, user=f"local.{old_slug}", masked_url="", reason="interrupted",
        revoked=True,  # as an older version wrote it before the revoke
    )
    writer.add_leftover(
        repository=SPEC_A.slug, store_slug="0a1b2c3d", user="local.0a1b2c3d", masked_url="", reason="in_use",
        revoked=False,  # no such access entry: its URL cannot serve
    )
    writer.add_leftover(
        repository=SPEC_A.slug, store_slug="4e5f6a7b", user=None, masked_url="", reason="orphaned", revoked=False
    )
    client = StubClient(CallResult(True, 200, []))
    _registrar(paths, options, client)
    assert client.calls == []
    flags = {item["store_slug"]: item["revoked"] for item in _doc(paths, options)["leftovers"]}
    assert flags == {old_slug: False, "0a1b2c3d": True, "4e5f6a7b": False}  # no label: left as recorded


def test_refused_removal_of_the_current_url_stays_unrevoked_at_the_next_start(paths: Paths, fake: Fake) -> None:
    _, options, old, slug = _refused(paths, fake)
    _registrar(paths, options, fake.client())
    (leftover,) = _doc(paths, options)["leftovers"]
    assert (leftover["user"], leftover["revoked"]) == (LOCAL_USER, False) and _link(paths, old).is_symlink()


# F1: the candidate of a rotation is on record independently of the access labels; a rotation whose add has no
# known outcome is rolled back only two sync intervals after its start and with a fresh list that lacks it


def _unconfirmed(paths: Paths, wall: Wall) -> tuple[StubClient, Options, dict, dict]:
    """A rotation whose add and re-check got no answer: both URLs serve, the request answered add_unconfirmed."""
    options = _options(SPEC_A)
    gone = CallResult(False, 0, message="timeout")
    client = _landing_stub(paths, options, gone, gone)
    old = _local(paths, SPEC_A)
    assert old is not None
    _request(paths, action="rotate")
    _timed(paths, options, client, wall).run_due()
    assert _outcome(paths) == ("failed", "add_unconfirmed")
    new = _local(paths, SPEC_A)
    assert new is not None and new["hash"] != old["hash"]
    client.calls.clear()
    return client, options, old, new


def _listing(*entries: dict) -> CallResult:
    return CallResult(True, 200, [{"slug": _slug_of(entry)} for entry in entries])


def test_rotation_record_names_the_candidate_before_the_add_is_sent(paths: Paths) -> None:
    options = _options(SPEC_A)
    client = _stub_registered(paths, options)
    old = _local(paths, SPEC_A)
    assert old is not None
    seen: list[list[dict]] = []

    def killed(url: str) -> CallResult:
        seen.append(_rotations(paths))
        raise KeyboardInterrupt  # the process ends while the Supervisor still clones

    client.add_repository = killed  # type: ignore[method-assign]
    _request(paths, action="rotate")
    with pytest.raises(KeyboardInterrupt):
        _registrar(paths, options, client).run_due()
    new = _local(paths, SPEC_A)
    assert new is not None
    (record,) = _rotations(paths)
    assert seen == [[record]]
    assert set(record) == {"repository", "store_slug", "old_slug", "masked_url", "started", "last_attempt"}
    assert record["last_attempt"] == record["started"]  # the add of the request is the first attempt
    assert (record["repository"], record["store_slug"], record["old_slug"]) == (
        SPEC_A.slug, _slug_of(new), _slug_of(old))
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", record["started"])
    assert "…" in record["masked_url"] and not HEX32_RE.search(paths.supervisor_state_file.read_text())


def test_unconfirmed_rotation_survives_register_local_off_and_completes_when_the_add_lands(paths: Paths) -> None:
    wall = Wall()
    client, _, old, new = _unconfirmed(paths, wall)
    off = _options(SPEC_A, register_local=False)  # the operator turns registration off; the add-on restarts
    client.listing = _listing(old)
    registrar = _timed(paths, off, client, wall)
    registrar.register_pass(_ok_status(SPEC_A))
    assert client.calls == ["GET"]
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1
    assert _link(paths, old).is_symlink() and _link(paths, new).is_symlink() and len(_rotations(paths)) == 1

    client.listing = _listing(old, new)  # the first add finishes after all
    registrar.register_pass(_ok_status(SPEC_A))
    assert not os.path.lexists(_link(paths, old)) and _link(paths, new).is_symlink()
    assert _retired_entries(paths) == [] and _rotations(paths) == []
    doc = _doc(paths, off)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["reason"], leftover["revoked"]) == (_slug_of(old), "interrupted", True)
    entry = _entry(doc, SPEC_A)
    assert (entry["in_store"], entry["store_slug"]) == (True, _slug_of(new))
    assert not any(call.startswith(("POST", "DELETE")) for call in client.calls)


def test_rejected_retry_of_an_unconfirmed_rotation_does_not_roll_back(paths: Paths) -> None:
    wall = Wall()
    client, options, old, new = _unconfirmed(paths, wall)
    client.listing = _listing(old)
    retried: list[str] = []

    def rejected(url: str) -> CallResult:
        retried.append(url)
        return CallResult(False, 400, message="rejected while the first add still runs")

    client.add_repository = rejected  # type: ignore[method-assign]
    registrar = _timed(paths, options, client, wall)
    wall.now += ADD_TIMEOUT  # the first add can no longer be in flight on the client side
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(retried) == 1
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1
    assert _link(paths, old).is_symlink() and _link(paths, new).is_symlink() and len(_rotations(paths)) == 1
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["registration"], entry["error"], entry["store_slug"]) == ("error", "add_rejected", _slug_of(old))

    client.listing = _listing(old, new)  # the first add lands
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(retried) == 1 and _retired_entries(paths) == [] and _rotations(paths) == []
    assert not os.path.lexists(_link(paths, old)) and _local(paths, SPEC_A) == new
    entry = _entry(_doc(paths, options), SPEC_A)
    assert (entry["in_store"], entry["error"], entry["store_slug"]) == (True, None, _slug_of(new))


def _timing_out(client: StubClient, wall: Wall) -> list[float]:
    """Every further add of the stub gets no answer; returns the list of the wall times they were sent at."""
    sent: list[float] = []

    def add(url: str) -> CallResult:
        sent.append(wall.now)
        return CallResult(False, 0, message="timeout")

    client.add_repository = add  # type: ignore[method-assign]
    return sent


def test_retry_just_before_the_deadline_moves_the_deadline_and_its_late_commit_completes_the_rotation(
    paths: Paths,
) -> None:
    wall = Wall()
    client, options, old, new = _unconfirmed(paths, wall)
    client.listing = _listing(old)
    sent = _timing_out(client, wall)
    registrar = _timed(paths, options, client, wall)

    wall.now += BOUND - 1
    registrar.register_pass(_ok_status(SPEC_A))  # a retry one second before the deadline of the first add
    assert len(sent) == 1
    (record,) = _rotations(paths)
    assert record["last_attempt"] > record["started"]

    wall.now += 2  # past the deadline of the first add; the retry may still be running
    registrar.register_pass(_ok_status(SPEC_A))  # a fresh list without the candidate
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1 and len(_rotations(paths)) == 1
    assert _link(paths, old).is_symlink() and _link(paths, new).is_symlink()
    assert len(sent) == 1  # no further add: the last one may be in flight, and the retry window is over

    client.listing = _listing(old, new)  # the retry commits late
    registrar.register_pass(_ok_status(SPEC_A))  # the next successful list
    assert _retired_entries(paths) == [] and not os.path.lexists(_link(paths, old)) and _local(paths, SPEC_A) == new
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["in_store"], entry["store_slug"], entry["error"]) == (True, _slug_of(new), None)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["reason"], leftover["revoked"]) == (_slug_of(old), "interrupted", True)
    assert doc["rotations"] == [] and doc["tombstones"] == []


def test_candidate_that_commits_after_the_rollback_becomes_a_leftover_that_remove_targets(
    paths: Paths, caplog: pytest.LogCaptureFixture
) -> None:
    wall = Wall()
    client, options, old, new = _unconfirmed(paths, wall)
    listed = _listing(old)
    client.listing = listed
    sent = _timing_out(client, wall)
    registrar = _timed(paths, options, client, wall)

    wall.now += BOUND - 1
    registrar.register_pass(_ok_status(SPEC_A))  # the last add: one second before the retry window closes
    wall.now += BOUND - 1
    registrar.register_pass(_ok_status(SPEC_A))  # one second before the deadline of that add
    assert len(sent) == 1 and _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1

    wall.now += 1
    client.listing = CallResult(False, 0, message="unreachable")
    registrar.register_pass(_ok_status(SPEC_A))
    assert _local(paths, SPEC_A) == new and len(_rotations(paths)) == 1  # past the deadline, but no fresh list

    client.listing = listed
    caplog.set_level(logging.INFO)
    registrar.register_pass(_ok_status(SPEC_A))  # past the deadline and a fresh list without the candidate
    assert len(sent) == 1
    assert _local(paths, SPEC_A) == old and _retired_entries(paths) == [] and _rotations(paths) == []
    assert _link_names(paths) == [old["hash"]]
    doc = _doc(paths, options)
    entry = _entry(doc, SPEC_A)
    assert (entry["registration"], entry["store_slug"]) == ("registered", _slug_of(old)) and doc["leftovers"] == []
    line = f"store: interrupted rotation of {SPEC_A.slug} rolled back; old registration kept"
    assert line in _messages(caplog, logging.WARNING)
    (tombstone,) = doc["tombstones"]
    assert set(tombstone) == {"repository", "store_slug", "masked_url", "rolled_back"}
    assert (tombstone["repository"], tombstone["store_slug"]) == (SPEC_A.slug, _slug_of(new))
    assert "…" in tombstone["masked_url"] and not HEX32_RE.search(paths.supervisor_state_file.read_text())

    client.listing = _listing(old, new)  # the add commits after the rollback
    registrar.register_pass(_ok_status(SPEC_A))  # the next successful list
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"], leftover["revoked"]) == (
        _slug_of(new), None, "interrupted", True)
    assert doc["tombstones"] == [] and _entry(doc, SPEC_A)["registration"] == "leftover"
    assert f"store: {SPEC_A.slug} leftover {_slug_of(new)} (interrupted)" in _messages(caplog, logging.WARNING)

    client.calls.clear()
    _request(paths)  # register_local is on: the request retries leftovers only
    registrar.run_due()
    assert _outcome(paths) == ("done", "") and client.calls == ["GET", f"DELETE {_slug_of(new)}"]
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "registered"
    assert _local(paths, SPEC_A) == old and _link(paths, old).is_symlink()


def test_candidate_that_lands_after_its_serving_stopped_is_recorded_as_a_leftover(
    paths: Paths, caplog: pytest.LogCaptureFixture
) -> None:
    wall = Wall()
    client, options, old, new = _unconfirmed(paths, wall)
    _hand_drop_local(paths)  # nothing serves the candidate any more
    client.listing = _listing(old)
    registrar = _timed(paths, options, client, wall)
    registrar.register_pass(_ok_status(SPEC_A))
    assert _local(paths, SPEC_A) == old and _retired_entries(paths) == []  # the old entry is `local` again
    (record,) = _rotations(paths)
    assert record["store_slug"] == _slug_of(new)  # the candidate stays on record without any access label

    _request(paths, action="rotate")
    registrar.run_due()
    assert _outcome(paths) == ("failed", "rotation_pending")

    client.listing = _listing(old, new)  # the add lands late
    caplog.set_level(logging.WARNING)
    registrar.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"], leftover["revoked"]) == (
        _slug_of(new), None, "interrupted", True)
    assert doc["rotations"] == [] and _entry(doc, SPEC_A)["registration"] == "leftover"
    assert f"store: {SPEC_A.slug} leftover {_slug_of(new)} (interrupted)" in _messages(caplog, logging.WARNING)
    assert not any(call.startswith("DELETE") for call in client.calls)


def test_candidate_record_without_serving_is_dropped_after_the_bound(paths: Paths) -> None:
    wall = Wall()
    client, options, old, new = _unconfirmed(paths, wall)
    _hand_drop_local(paths)
    client.listing = _listing(old)
    registrar = _timed(paths, options, client, wall)
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(_rotations(paths)) == 1
    wall.now += BOUND
    registrar.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    assert doc["rotations"] == [] and doc["leftovers"] == [] and _entry(doc, SPEC_A)["registration"] == "registered"


def test_carried_rotation_records_are_type_checked(paths: Paths) -> None:
    secret = secrets.token_hex(16)
    seeded = {
        "schema": 1,
        "repositories": [{"repository": SPEC_A.slug, "in_store": True, "store_slug": "0a1b2c3d"}],
        "rotations": [
            {"repository": SPEC_A.slug, "store_slug": "11223344", "old_slug": "0a1b2c3d",
             "masked_url": f"http://x/{secret}", "started": "2026-11-18T12:00:00Z"},
            {"repository": SPEC_A.slug, "store_slug": "55667788", "old_slug": secret, "started": secret},
            {"repository": SPEC_A.slug, "store_slug": "not-a-slug"},
            {"repository": 7, "store_slug": "99aabbcc"},
            "junk",
        ],
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    first, second = writer.rotations()
    assert first == {"repository": SPEC_A.slug, "store_slug": "11223344", "old_slug": "0a1b2c3d", "masked_url": "",
                     "started": "2026-11-18T12:00:00Z", "last_attempt": None}
    assert (second["store_slug"], second["old_slug"]) == ("55667788", None)
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", second["started"])
    assert secret not in paths.supervisor_state_file.read_text()
    assert writer.rotations("example-org/other") == [] and writer.drop_rotation("11223344") is True
    assert [item["store_slug"] for item in writer.rotations(SPEC_A.slug.upper())] == ["55667788"]
    with pytest.raises(ValueError):
        writer.set_rotation(repository=SPEC_A.slug, store_slug="nope", old_slug=None, masked_url="", started="x")


# F2: an open rotation of a repository that left the options keeps both identities; explicit cleanup covers both


def _access_users(paths: Paths, spec: RepoSpec = SPEC_A) -> list[str]:
    return [entry["user"] for entry in AccessStore(paths).list_entries(spec.slug)]


def _rows(paths: Paths) -> dict[str, dict]:
    doc = read_supervisor_state(paths)
    assert doc is not None
    return {entry["repository"]: entry for entry in doc["repositories"]}


def test_landed_candidate_of_a_repository_that_left_the_options_is_a_leftover_and_removed_explicitly(
    paths: Paths,
) -> None:
    wall = Wall()
    client, _, old, new = _unconfirmed(paths, wall)
    old_slug, new_slug = _slug_of(old), _slug_of(new)
    options = _options(SPEC_B)  # SPEC_A leaves the options; the add-on restarts
    client.listing = _listing(old, new)  # the add had reached the store
    registrar = _timed(paths, options, client, wall)
    registrar.register_pass(_status(b="pending"))
    assert client.calls == ["GET"]  # nothing is added or deleted on its own
    doc = _doc(paths, options)
    row = _rows(paths)[SPEC_A.slug]
    assert (row["configured"], row["registration"], row["store_slug"], row["in_store"]) == (
        False, "leftover", old_slug, True)
    (leftover,) = doc["leftovers"]
    assert (leftover["repository"], leftover["store_slug"], leftover["user"], leftover["reason"]) == (
        SPEC_A.slug, new_slug, LOCAL_USER, "interrupted")
    assert doc["rotations"] == [] and sorted(_access_users(paths)) == [LOCAL_USER, f"local.{old_slug}"]

    _request(paths, SPEC_A.slug)
    registrar.run_due()
    assert _outcome(paths) == ("done", "")
    assert sorted(client.calls[1:]) == sorted(["GET", f"DELETE {new_slug}", f"DELETE {old_slug}"])
    assert _access_users(paths) == []  # both labels are gone, not only the one called `local`
    doc = _doc(paths, options)
    assert doc["leftovers"] == [] and list(_rows(paths)) == [SPEC_B.slug]


def test_late_candidate_of_a_repository_that_left_the_options_keeps_its_row_until_it_is_settled(paths: Paths) -> None:
    wall = Wall()
    client, _, old, new = _unconfirmed(paths, wall)
    old_slug, new_slug = _slug_of(old), _slug_of(new)
    options = _options(SPEC_B)
    client.listing = _listing(old)  # the candidate is not listed yet
    registrar = _timed(paths, options, client, wall)
    registrar.register_pass(_status(b="pending"))
    assert len(_rotations(paths)) == 1 and _rows(paths)[SPEC_A.slug]["registration"] == "leftover"

    _request(paths, SPEC_A.slug)  # the operator removes what is listed
    registrar.run_due()
    assert _outcome(paths) == ("done", "") and f"DELETE {old_slug}" in client.calls
    assert _access_users(paths) == [LOCAL_USER]  # the retired label of the old URL is gone
    assert SPEC_A.slug in _rows(paths) and len(_rotations(paths)) == 1  # the candidate may still land

    client.listing = _listing(new)
    registrar.register_pass(_status(b="pending"))  # it does
    doc = _doc(paths, options)
    (leftover,) = doc["leftovers"]
    assert (leftover["store_slug"], leftover["user"], leftover["reason"]) == (new_slug, LOCAL_USER, "interrupted")
    row = _rows(paths)[SPEC_A.slug]
    assert (row["configured"], row["registration"]) == (False, "leftover") and doc["rotations"] == []

    _request(paths, SPEC_A.slug)
    registrar.run_due()
    assert _outcome(paths) == ("done", "") and f"DELETE {new_slug}" in client.calls
    assert _access_users(paths) == [] and list(_rows(paths)) == [SPEC_B.slug]


def test_unsettled_candidate_of_a_repository_that_left_the_options_is_forgotten_after_the_bound(paths: Paths) -> None:
    wall = Wall()
    client, _, old, new = _unconfirmed(paths, wall)
    options = _options(SPEC_B)
    client.listing = CallResult(True, 200, [])  # neither URL is listed any more
    registrar = _timed(paths, options, client, wall)
    registrar.register_pass(_status(b="pending"))
    assert SPEC_A.slug in _rows(paths) and len(_rotations(paths)) == 1  # kept: the candidate may still land
    wall.now += BOUND
    registrar.register_pass(_status(b="pending"))
    registrar.register_pass(_status(b="pending"))
    doc = _doc(paths, options)
    assert doc["rotations"] == [] and doc["leftovers"] == [] and list(_rows(paths)) == [SPEC_B.slug]
    assert not any(call.startswith(("POST", "DELETE")) for call in client.calls)


def test_restart_keeps_a_row_for_an_unconfigured_repository_named_only_by_a_leftover_or_a_rotation(
    paths: Paths,
) -> None:
    seeded = {
        "schema": 1,
        "repositories": [{"repository": "example-org/gone", "in_store": False, "store_slug": None}],
        "leftovers": [{"repository": "example-org/gone", "store_slug": "11223344", "user": None,
                       "reason": "interrupted", "revoked": True}],
        "rotations": [{"repository": "example-org/late", "store_slug": "55667788", "old_slug": None,
                       "masked_url": "", "started": "2026-11-18T12:00:00Z"}],
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    options = _options(SPEC_A)
    SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=options.repositories)
    rows = _rows(paths)
    assert list(rows) == [SPEC_A.slug, "example-org/gone", "example-org/late"]
    assert (rows["example-org/gone"]["configured"], rows["example-org/gone"]["registration"]) == (False, "leftover")
    assert rows["example-org/late"]["configured"] is False
    _doc(paths, options)  # D-29 shape


# F1, round 2: the deadline follows the latest add, no add is repeated while one may be in flight, and a rolled-back
# candidate keeps a tombstone


def test_no_add_is_repeated_while_the_last_one_may_still_be_in_flight(paths: Paths) -> None:
    wall = Wall()
    client, options, old, new = _unconfirmed(paths, wall)
    client.listing = _listing(old)
    sent = _timing_out(client, wall)
    registrar = _timed(paths, options, client, wall)
    registrar.register_pass(_ok_status(SPEC_A))
    wall.now += ADD_TIMEOUT - 1
    registrar.register_pass(_ok_status(SPEC_A))
    assert sent == []  # inside the client timeout of the request's own add
    wall.now += 1
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(sent) == 1
    wall.now += ADD_TIMEOUT - 1
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(sent) == 1  # inside the client timeout of the repeated add
    assert _local(paths, SPEC_A) == new and len(_retired_entries(paths)) == 1


def _rolled_back(paths: Paths, wall: Wall) -> tuple[StubClient, Options, dict, dict, Registrar]:
    """An unconfirmed rotation that was rolled back at its deadline: the candidate has a tombstone."""
    client, options, old, new = _unconfirmed(paths, wall)
    client.listing = _listing(old)
    registrar = _timed(paths, options, client, wall)
    wall.now += BOUND
    registrar.register_pass(_ok_status(SPEC_A))
    assert _local(paths, SPEC_A) == old and len(_tombstones(paths)) == 1
    return client, options, old, new, registrar


def test_tombstone_is_dropped_after_seven_days_of_lists_without_the_candidate(paths: Paths) -> None:
    wall = Wall()
    client, options, old, new, registrar = _rolled_back(paths, wall)
    listed = client.listing
    assert registrar.state.rotations(SPEC_A.slug) == []  # a tombstone does not keep the rotation open
    wall.now += WEEK - 1
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(_tombstones(paths)) == 1
    wall.now += 1
    client.listing = CallResult(False, 0, message="unreachable")
    registrar.register_pass(_ok_status(SPEC_A))
    assert len(_tombstones(paths)) == 1  # seven days, but no list that shows the slug absent
    client.listing = listed
    registrar.register_pass(_ok_status(SPEC_A))
    doc = _doc(paths, options)
    assert doc["tombstones"] == [] and doc["leftovers"] == []


def test_tombstone_survives_a_restart_and_does_not_block_a_new_rotation(paths: Paths) -> None:
    wall = Wall()
    client, options, old, new, _ = _rolled_back(paths, wall)
    restarted = _timed(paths, options, client, wall)
    (tombstone,) = _tombstones(paths)
    assert tombstone["store_slug"] == _slug_of(new)
    client.add_repository = lambda url: CallResult(True, 200, {})  # type: ignore[method-assign]
    _request(paths, action="rotate")
    restarted.run_due()
    assert _outcome(paths)[0] in ("done", "refused") and _outcome(paths)[1] != "rotation_pending"
    assert len(_tombstones(paths)) == 1


def test_carried_tombstones_are_type_checked(paths: Paths) -> None:
    secret = secrets.token_hex(16)
    seeded = {
        "schema": 1,
        "repositories": [{"repository": SPEC_A.slug, "in_store": True, "store_slug": "0a1b2c3d"}],
        "tombstones": [
            {"repository": SPEC_A.slug, "store_slug": "11223344", "masked_url": f"http://x/{secret}",
             "rolled_back": "2026-11-18T12:00:00Z", "extra": secret},
            {"repository": SPEC_A.slug, "store_slug": "55667788", "rolled_back": secret},
            {"repository": SPEC_A.slug, "store_slug": "not-a-slug"},
            {"repository": 7, "store_slug": "99aabbcc"},
        ],
    }
    paths.supervisor_state_file.write_text(json.dumps(seeded))
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    first, second = writer.tombstones()
    assert first == {"repository": SPEC_A.slug, "store_slug": "11223344", "masked_url": "",
                     "rolled_back": "2026-11-18T12:00:00Z"}
    assert second["store_slug"] == "55667788"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", second["rolled_back"])
    assert secret not in paths.supervisor_state_file.read_text()
    assert writer.drop_tombstone("11223344") is True and writer.drop_tombstone("11223344") is False
    with pytest.raises(ValueError):
        writer.add_tombstone(repository=SPEC_A.slug, store_slug="nope", masked_url="", rolled_back="x")


def test_missing_row_of_an_unconfigured_repository_promises_no_add(paths: Paths) -> None:
    message = registration_message(
        "missing", error=None, error_status=None, register_local=True, configured=False, leftover_reasons=[]
    )
    assert message == "No longer configured; not in the store"
    assert safe_message(message) == message
    writer = SupervisorStateWriter(paths, hostname=HOST, register_local=True, specs=(SPEC_A,))
    writer.set_repository(SPEC_B.slug, in_store=False, configured=False)
    row = _rows(paths)[SPEC_B.slug]
    assert (row["registration"], row["message"]) == ("missing", "No longer configured; not in the store")
    assert _rows(paths)[SPEC_A.slug]["message"] == "Not in the store yet; added after the next successful sync"

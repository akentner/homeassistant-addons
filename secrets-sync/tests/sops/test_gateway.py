"""SOPS provider, source `gateway`: a loopback HTTP server stands in for the sops-gateway."""

from __future__ import annotations

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from app.providers import gatewaysource
from app.providers import sops as sops_module
from app.providers.base import ProviderError
from app.providers.sops import Provider

TOKEN = "sgw_testid01_" + "SecretPart9Zq7rT2xLm4"
ETAG = '"0123456789abcdef0123456789abcdef"'
REVISION = "dir:" + "a" * 32
BODY = (
    b'"UPPER_Name": "value-b"\n"a_bool": true\n"an_int": 4711\n"leading_zero": "0123"\n'
    b'"looks_like_bool": "yes"\n"with-hyphen": "value-c"\n'
)


class Gateway:
    """Scriptable stand-in: `status`, `body`, `headers` and `location` decide the answer; requests are recorded."""

    def __init__(self) -> None:
        self.status = 200
        self.body = BODY
        self.headers = {"ETag": ETAG, "X-Render-Revision": REVISION, "Content-Type": "application/yaml"}
        self.location = ""
        self.requests: list[tuple[str, str, str | None]] = []  # (method, path, Authorization)
        owner = self

        class Handler(BaseHTTPRequestHandler):
            def _answer(self, with_body: bool) -> None:
                owner.requests.append((self.command, self.path, self.headers.get("Authorization")))
                authorized = self.headers.get("Authorization") == "Bearer " + TOKEN
                status = owner.status if authorized or owner.status != 200 else 401
                if self.path == "/elsewhere":
                    status = 200
                self.send_response(status)
                if owner.location and self.path != "/elsewhere":
                    self.send_header("Location", owner.location)
                if status == 429:
                    self.send_header("Retry-After", "7")
                body = owner.body if status == 200 else b'{"error":"x"}'
                for key, value in owner.headers.items():
                    self.send_header(key, value)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                if with_body:
                    self.wfile.write(body)

            def do_GET(self) -> None:  # noqa: N802
                self._answer(True)

            def do_HEAD(self) -> None:  # noqa: N802
                self._answer(False)

            def log_message(self, *args) -> None:
                return

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self) -> None:
        if self.server is not None:
            self.server.shutdown()
            self.server.server_close()
            self.server = None


@pytest.fixture
def gateway(monkeypatch):
    monkeypatch.setattr(gatewaysource, "ALLOWED_SCHEMES", ("https", "http"))
    monkeypatch.setenv("SS_GATEWAY_TOKEN", TOKEN)
    # A proxy from the environment must never see the token
    for name in ("HTTP_PROXY", "http_proxy", "HTTPS_PROXY", "https_proxy", "ALL_PROXY"):
        monkeypatch.setenv(name, "http://127.0.0.1:1")
    monkeypatch.delenv("NO_PROXY", raising=False)
    monkeypatch.delenv("no_proxy", raising=False)
    gw = Gateway()
    yield gw
    gw.close()


def provider(gw: Gateway, **extra) -> Provider:
    block = {"source": "gateway", "gateway_url": gw.url + "/render/hassio-n2plus", **extra}
    return Provider({"sops": block})


# ---------------------------------------------------------------- happy path


def test_fetch_delivers_names_verbatim_and_values_as_strings(gateway, tmp_path):
    prov = provider(gateway, age_key_file=str(tmp_path / "no-such-key"))  # no age key is needed
    assert prov.validate() == []
    snap = prov.fetch()
    assert snap.secrets == {
        "UPPER_Name": "value-b",
        "a_bool": "true",
        "an_int": "4711",
        "leading_zero": "0123",
        "looks_like_bool": "yes",
        "with-hyphen": "value-c",
    }
    assert snap.check_token == ETAG
    assert snap.revision == REVISION[:16]
    assert gateway.requests == [("GET", "/render/hassio-n2plus", "Bearer " + TOKEN)]


def test_check_is_a_head_request_and_returns_the_etag_of_the_fetch(gateway):
    prov = provider(gateway)
    assert prov.check() == prov.fetch().check_token == ETAG
    assert [r[0] for r in gateway.requests] == ["HEAD", "GET"]


def test_check_without_an_etag_is_unsupported(gateway):
    gateway.headers = {}
    assert provider(gateway).check() is None
    assert provider(gateway).fetch().check_token == ""


@pytest.mark.parametrize("etag", ["no-quotes", '"with space"', '"' + "x" * 200 + '"', '"line\tbreak"'])
def test_a_malformed_etag_or_revision_is_dropped(gateway, etag):
    gateway.headers = {"ETag": etag, "X-Render-Revision": "<script>"}
    snap = provider(gateway).fetch()
    assert (snap.check_token, snap.revision) == ("", "")


def test_an_empty_document_is_an_empty_snapshot(gateway):
    gateway.body = b""
    assert provider(gateway).fetch().secrets == {}


def test_nested_keys_are_flattened_like_the_file_source(gateway):
    gateway.body = b"db:\n  password: p\n"
    assert provider(gateway, flatten_separator="-").fetch().secrets == {"db-password": "p"}


# ---------------------------------------------------------------- failures


@pytest.mark.parametrize(
    ("status", "code"),
    [
        (401, "sops_gateway_unauthorized"),
        (404, "sops_gateway_not_found"),
        (429, "sops_gateway_rate_limited"),
        (503, "sops_gateway_unavailable"),
        (500, "sops_gateway_http_error"),
        (204, "sops_gateway_http_error"),
    ],
)
def test_status_codes_map_to_stable_codes_without_the_token(gateway, status, code):
    gateway.status = status
    for call in (provider(gateway).fetch, provider(gateway).check):
        with pytest.raises(ProviderError) as e:
            call()
        assert e.value.code == code
        assert TOKEN not in str(e.value) and "SecretPart" not in str(e.value)
        # no chained exception: an HTTP error object would carry the response
        assert e.value.__cause__ is None and (e.value.__context__ is None or e.value.__suppress_context__)


def test_a_wrong_token_is_unauthorized(gateway, monkeypatch):
    monkeypatch.setenv("SS_GATEWAY_TOKEN", TOKEN[:-5] + "wrong")
    with pytest.raises(ProviderError) as e:
        provider(gateway).fetch()
    assert e.value.code == "sops_gateway_unauthorized"


def test_a_redirect_is_not_followed(gateway):
    gateway.status, gateway.location = 302, gateway.url + "/elsewhere"
    with pytest.raises(ProviderError) as e:
        provider(gateway).fetch()
    assert e.value.code == "sops_gateway_http_error"
    assert [r[1] for r in gateway.requests] == ["/render/hassio-n2plus"]  # the token never reached /elsewhere


def test_an_oversize_body_is_refused(gateway, monkeypatch):
    monkeypatch.setattr(gatewaysource, "MAX_BODY_BYTES", 16)
    with pytest.raises(ProviderError) as e:
        provider(gateway).fetch()
    assert e.value.code == "sops_gateway_too_large"


@pytest.mark.parametrize("body", [b"- a\n- b\n", b"just a string\n", b"a: [unclosed\n", b"\xff\xfe"])
def test_a_body_that_is_not_a_yaml_mapping_is_refused_without_quoting_it(gateway, body):
    gateway.body = body
    with pytest.raises(ProviderError) as e:
        provider(gateway).fetch()
    assert e.value.code == "sops_gateway_invalid_yaml"
    assert "unclosed" not in str(e.value)


def test_a_list_value_is_unsupported_and_only_names_the_key(gateway):
    gateway.body = b"hosts: [a, b]\nok: v\n"
    with pytest.raises(ProviderError) as e:
        provider(gateway).fetch()
    assert e.value.code == "sops_unsupported_value"
    assert "hosts" in str(e.value)


def test_an_unreachable_gateway(gateway):
    url = gateway.url
    gateway.close()
    prov = Provider({"sops": {"source": "gateway", "gateway_url": url + "/render/x"}})
    with pytest.raises(ProviderError) as e:
        prov.fetch()
    assert e.value.code == "sops_gateway_unreachable"


# ---------------------------------------------------------------- validation


def codes(monkeypatch, url: str | None, token: str | None = TOKEN) -> list[str]:
    if token is None:
        monkeypatch.delenv("SS_GATEWAY_TOKEN", raising=False)
    else:
        monkeypatch.setenv("SS_GATEWAY_TOKEN", token)
    block = {"source": "gateway"}
    if url is not None:
        block["gateway_url"] = url
    return [p.code for p in Provider({"sops": block}).validate()]


GOOD_URL = "https://sops-gateway.example.ts.net/render/hassio-n2plus"


def test_a_complete_gateway_block_validates(monkeypatch):
    assert codes(monkeypatch, GOOD_URL) == []
    assert codes(monkeypatch, "https://gw.example:8443/render/smoke") == []


def test_missing_url_and_missing_token(monkeypatch):
    assert codes(monkeypatch, None) == ["sops_gateway_missing_url"]
    assert codes(monkeypatch, "  ") == ["sops_gateway_missing_url"]
    assert codes(monkeypatch, GOOD_URL, token=None) == ["sops_gateway_missing_token"]
    assert codes(monkeypatch, GOOD_URL, token="") == ["sops_gateway_missing_token"]


@pytest.mark.parametrize(
    "url",
    [
        "http://sops-gateway.example.ts.net/render/x",  # plain http
        "https://user:pw@sops-gateway.example.ts.net/render/x",  # credentials
        "https://sops-gateway.example.ts.net/render/x?token=abc",  # query
        "https://sops-gateway.example.ts.net/render/x?",  # empty query
        "https://sops-gateway.example.ts.net/render/x#frag",
        "https://sops-gateway.example.ts.net/render/",  # no instance
        "https://sops-gateway.example.ts.net/render/a/b",
        "https://sops-gateway.example.ts.net/render/../admin",
        "https://sops-gateway.example.ts.net/render/UPPER",
        "https://sops-gateway.example.ts.net/healthz",
        "https://sops-gateway.example.ts.net",
        "https:///render/x",  # no host
        "https://host:notaport/render/x",
        "file:///etc/passwd",
    ],
)
def test_bad_urls_are_one_problem_that_never_echoes_the_url(monkeypatch, url):
    monkeypatch.setenv("SS_GATEWAY_TOKEN", TOKEN)
    problems = Provider({"sops": {"source": "gateway", "gateway_url": url}}).validate()
    assert [p.code for p in problems] == ["sops_gateway_url_invalid"]
    assert "pw" not in problems[0].message and "abc" not in problems[0].message


@pytest.mark.parametrize("token", ["with space", "line\nbreak", "tab\there", "x" * 129, "bell\x07", "umläut"])
def test_bad_tokens_are_reported_without_the_token(monkeypatch, token):
    monkeypatch.setenv("SS_GATEWAY_TOKEN", token)
    problems = Provider({"sops": {"source": "gateway", "gateway_url": GOOD_URL}}).validate()
    assert [p.code for p in problems] == ["sops_gateway_token_invalid"]
    assert token not in problems[0].message


def test_fetch_and_check_refuse_an_invalid_configuration_before_any_request(gateway, monkeypatch):
    monkeypatch.delenv("SS_GATEWAY_TOKEN")
    for call in (provider(gateway).fetch, provider(gateway).check):
        with pytest.raises(ProviderError) as e:
            call()
        assert e.value.code == "sops_invalid_config"
    assert gateway.requests == []


def test_the_other_sources_ignore_the_gateway_options(monkeypatch):
    monkeypatch.delenv("SS_GATEWAY_TOKEN", raising=False)
    assert Provider({"sops": {"source": "file", "gateway_url": "not a url"}}).validate() == []
    assert Provider({"sops": {"source": "file"}}).check() is None


def test_unknown_source_names_all_three():
    problems = Provider({"sops": {"source": "vault"}}).validate()
    assert [p.code for p in problems] == ["sops_invalid_source"]
    assert "gateway" in problems[0].message


# ---------------------------------------------------------------- credential hygiene


def test_the_sops_child_never_sees_the_gateway_token(monkeypatch, tmp_path):
    monkeypatch.setenv("SS_GATEWAY_TOKEN", TOKEN)
    seen: dict[str, str] = {}

    class Done:
        returncode, stdout = 0, b"a: b\n"

    def fake_run(argv, **kwargs):
        seen.update(kwargs["env"])
        return Done()

    monkeypatch.setattr(sops_module.subprocess, "run", fake_run)
    key = tmp_path / "age.key"
    key.write_text("x")
    key.chmod(0o600)
    Provider({"sops": {"age_key_file": str(key)}})._decrypt(tmp_path / "f.yaml")
    assert seen and "SS_GATEWAY_TOKEN" not in seen

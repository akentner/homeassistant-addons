"""HTTP access to a sops-gateway render endpoint (see docs/SPEC.md, "SOPS gateway source").

The gateway decrypts and renders; this module only transports the rendered bytes. The bearer token comes from the
environment (`SS_GATEWAY_TOKEN`, exported by run.sh) and is sent in the `Authorization` header only: never in the URL,
argv, logs, error messages or state.
"""

from __future__ import annotations

import os
import re
import socket
import ssl
import urllib.error
import urllib.request
from dataclasses import dataclass
from urllib.parse import urlsplit

from .base import ProviderError

TIMEOUT = 30  # seconds, per request
MAX_BODY_BYTES = 2 * 1024 * 1024  # the gateway caps its own output at 1 MiB by default
MAX_TOKEN_BYTES = 128  # the gateway rejects longer tokens
ALLOWED_SCHEMES = ("https",)  # tests add "http" for a loopback server
_PATH = re.compile(r"^/render/[a-z0-9][a-z0-9_-]{0,62}$")
_ETAG = re.compile(r'^(W/)?"[\x21\x23-\x7e]{1,128}"$')
_REVISION = re.compile(r"^[a-z]{1,8}:[0-9a-f]{1,64}$")

# HTTP status -> stable code. Every other status is `sops_gateway_http_error`.
_STATUS_CODES = {
    401: ("sops_gateway_unauthorized", "the gateway refused the token"),
    404: ("sops_gateway_not_found", "the gateway does not serve this path for this client"),
    429: ("sops_gateway_rate_limited", "the gateway rate limit is active"),
    503: ("sops_gateway_unavailable", "the gateway cannot deliver the instance"),
}


def url_problem(url: str) -> str | None:
    """Why `url` is not an acceptable render URL, or None. Never echoes the URL (it could hold credentials)."""
    try:
        parts = urlsplit(url)
        port = parts.port  # raises ValueError on a malformed port
    except ValueError:
        return "is not a valid URL"
    del port
    if parts.scheme not in ALLOWED_SCHEMES:
        return "must be an https URL"
    if parts.username is not None or parts.password is not None:
        return "must not contain credentials"
    if not parts.hostname:
        return "has no host"
    if parts.query or parts.fragment or "?" in url or "#" in url:
        return "must not contain a query or fragment"
    if not _PATH.match(parts.path):
        return "must end in /render/<instance>"
    return None


def token_problem(token: str) -> str | None:
    """Why `token` cannot be sent as a bearer token, or None. Never echoes the token."""
    if not token:
        return "is not set"
    if len(token.encode("utf-8", "replace")) > MAX_TOKEN_BYTES:
        return f"is longer than {MAX_TOKEN_BYTES} bytes"
    if not token.isascii() or any(ch.isspace() or ord(ch) < 0x21 or ord(ch) == 0x7F for ch in token):
        return "contains white space or control characters"
    return None


def token_from_env() -> str:
    return os.environ.get("SS_GATEWAY_TOKEN", "")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """A redirect would send the bearer token to another URL: refuse it."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[no-untyped-def]
        return None


@dataclass(frozen=True)
class Rendered:
    body: bytes
    etag: str  # validated ETag header, "" when absent or malformed
    revision: str  # validated X-Render-Revision header, "" when absent or malformed


class GatewaySource:
    def __init__(self, url: str, token: str) -> None:
        self._url = url
        self._token = token
        # No proxy from the environment (the token must not pass through one) and no redirects
        self._opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())

    def fetch(self) -> Rendered:
        """GET the rendered file. Raises ProviderError."""
        headers, body = self._request("GET")
        return Rendered(body=body, etag=_clean(headers.get("ETag"), _ETAG),
                        revision=_clean(headers.get("X-Render-Revision"), _REVISION))

    def probe(self) -> str | None:
        """HEAD the rendered file and return its ETag, or None when the gateway sent none. Raises ProviderError."""
        headers, _ = self._request("HEAD")
        return _clean(headers.get("ETag"), _ETAG) or None

    def _request(self, method: str):  # type: ignore[no-untyped-def]
        request = urllib.request.Request(self._url, method=method)
        request.add_unredirected_header("Authorization", "Bearer " + self._token)
        request.add_header("Accept", "application/yaml")
        request.add_header("User-Agent", "secrets-sync")
        try:
            with self._opener.open(request, timeout=TIMEOUT) as response:
                status = response.status
                body = b"" if method == "HEAD" or status != 200 else response.read(MAX_BODY_BYTES + 1)
                headers = response.headers
        except urllib.error.HTTPError as exc:
            # Never chain or read the body: only the status leaves this function
            status = exc.code
            exc.close()
            code, message = _STATUS_CODES.get(status, ("sops_gateway_http_error", f"gateway answered status {status}"))
            raise ProviderError(code, message) from None
        except urllib.error.URLError as exc:
            reason = exc.reason
            if isinstance(reason, ssl.SSLError):
                raise ProviderError("sops_gateway_tls_failed", "TLS verification of the gateway failed") from None
            if isinstance(reason, (TimeoutError, socket.timeout)):
                raise ProviderError("sops_gateway_timeout", "the gateway did not answer in time") from None
            raise ProviderError("sops_gateway_unreachable", "the gateway cannot be reached") from None
        except ssl.SSLError:
            raise ProviderError("sops_gateway_tls_failed", "TLS verification of the gateway failed") from None
        except (TimeoutError, socket.timeout):
            raise ProviderError("sops_gateway_timeout", "the gateway did not answer in time") from None
        except (OSError, ValueError):
            raise ProviderError("sops_gateway_unreachable", "the gateway cannot be reached") from None
        if status != 200:  # another 2xx: not a rendered file
            raise ProviderError("sops_gateway_http_error", f"gateway answered status {status}")
        if len(body) > MAX_BODY_BYTES:
            raise ProviderError("sops_gateway_too_large", f"gateway response exceeds {MAX_BODY_BYTES} bytes")
        return headers, body


def _clean(value: str | None, pattern: re.Pattern[str]) -> str:
    """A header value is display and comparison data from the network: keep it only when it has the expected shape."""
    value = (value or "").strip()
    return value if pattern.match(value) else ""

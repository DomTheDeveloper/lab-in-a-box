"""Loopback-only dashboard: explicit static allowlist and CSRF-protected demo run."""
from __future__ import annotations

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
from pathlib import Path
import secrets
import threading
from urllib.parse import unquote, urlsplit

from . import __version__
from .common import ROOT, LabboxError, canonical
from .runner import run_demo
from .store import public_summary


def make_server(workspace: Path, port: int = 8765) -> ThreadingHTTPServer:
    token, run_lock = secrets.token_urlsafe(32), threading.Lock()
    site = (ROOT / "site").resolve()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            pass  # Do not log inputs or browser metadata.

        def _host_allowed(self):
            allowed = {f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}"}
            return self.headers.get("Host") in allowed

        def _send(self, payload, status=200, content_type="application/json; charset=utf-8"):
            content = payload if isinstance(payload, bytes) else canonical(payload)
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(content)

        def do_GET(self):
            if not self._host_allowed():
                return self._send({"error": "Unrecognized local host"}, 403)
            path = unquote(urlsplit(self.path).path)
            if path == "/api/status":
                return self._send({"local": True, "csrf_token": token, "version": __version__,
                                   "busy": run_lock.locked()})
            if path == "/data.json":
                try:
                    return self._send(public_summary(workspace))
                except (OSError, ValueError, KeyError) as exc:
                    return self._send({"error": str(exc)}, 400)
            relative = "index.html" if path == "/" else path.lstrip("/")
            target = (site / relative).resolve()
            allowed = relative in {"index.html", "styles.css", "app.js", "favicon.svg"} or relative.startswith("assets/")
            if not allowed or not target.is_relative_to(site) or not target.is_file():
                return self._send({"error": "Not found"}, 404)
            content_type = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
            return self._send(target.read_bytes(), content_type=content_type)

        def do_HEAD(self):
            self.do_GET()

        def do_POST(self):
            if not self._host_allowed() or urlsplit(self.path).path != "/api/demo":
                return self._send({"error": "Not found"}, 404)
            expected_origin = "http://" + self.headers.get("Host", "")
            if self.headers.get("Origin", expected_origin) != expected_origin:
                return self._send({"error": "Origin does not match this local server"}, 403)
            if not secrets.compare_digest(self.headers.get("X-CSRF-Token", ""), token):
                return self._send({"error": "Missing or invalid CSRF token"}, 403)
            if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
                return self._send({"error": "Use application/json"}, 415)
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 1024:
                    return self._send({"error": "Request must contain 1–1024 bytes"}, 413)
                self.connection.settimeout(5)
                body = json.loads(self.rfile.read(length))
                if not isinstance(body, dict) or set(body) - {"seed"}:
                    raise LabboxError("Only the seed field is accepted")
                seed = body.get("seed", 42)
                if type(seed) is not int or not 0 <= seed <= 2**32 - 1:
                    raise LabboxError("Seed must be an integer between 0 and 4294967295")
                if not run_lock.acquire(blocking=False):
                    return self._send({"error": "An experiment is already running"}, 409)
                try:
                    return self._send(run_demo(workspace, seed))
                finally:
                    run_lock.release()
            except (ValueError, OSError) as exc:
                return self._send({"error": str(exc)}, 400)

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(workspace: Path, port: int = 8765) -> None:
    server = make_server(workspace, port)
    print(f"NU AI Foundry: http://127.0.0.1:{server.server_port} (Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

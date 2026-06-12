"""Small stdlib HTTP API for the RelayTrust prototype."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from .detector import DetectionRequest, build_report


HOST = "127.0.0.1"
PORT = 8787


class Handler(BaseHTTPRequestHandler):
    server_version = "RelayTrustPrototype/0.1"

    def do_OPTIONS(self) -> None:
        self._send_json({"ok": True})

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json({"ok": True, "service": "relaytrust"})
            return
        self._send_json({"error": "not_found"}, status=404)

    def do_POST(self) -> None:
        if self.path != "/api/detect":
            self._send_json({"error": "not_found"}, status=404)
            return

        payload = self._read_json()
        request = DetectionRequest(
            protocol=str(payload.get("protocol", "openai")),
            base_url=str(payload.get("base_url", "")),
            model=str(payload.get("model", "")),
            mode=str(payload.get("mode", "standard")),
        )

        if not request.base_url or not request.model:
            self._send_json({"error": "base_url_and_model_required"}, status=400)
            return

        self._send_json(build_report(request))

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("content-length", "0"))
        if length == 0:
            return {}
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            return {}
        if isinstance(payload, dict):
            return payload
        return {}

    def _send_json(self, payload: dict[str, Any], status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("access-control-allow-origin", "*")
        self.send_header("access-control-allow-methods", "GET, POST, OPTIONS")
        self.send_header("access-control-allow-headers", "content-type")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"RelayTrust API listening at http://{HOST}:{PORT}")
    httpd.serve_forever()


if __name__ == "__main__":
    main()

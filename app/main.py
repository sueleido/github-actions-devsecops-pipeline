#!/usr/bin/env python3
"""Minimal microservice used to demonstrate CI/CD and DevSecOps checks."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


def build_health_payload() -> dict:
    return {
        "status": "ok",
        "service": os.getenv("SERVICE_NAME", "devsecops-demo"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
    }


class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/health":
            payload = build_health_payload()
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format: str, *args) -> None:
        return


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    HTTPServer(("0.0.0.0", port), AppHandler).serve_forever()

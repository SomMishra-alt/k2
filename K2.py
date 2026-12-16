"""Pure-Python web server for the K Stone Consultant (K2) website.

Uses only the Python standard library (zero external dependencies).
Run:
    python K2.py
"""

import argparse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlparse
import webbrowser

from data import DEPARTMENTS
from templates import FAVICON_SVG, render_department_page, render_home_page

DEPARTMENT_BY_ID = {dept["id"]: dept for dept in DEPARTMENTS}


class K2RequestHandler(BaseHTTPRequestHandler):
    """HTTP request handler serving all K2 pages and assets."""

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"

        if path == "/":
            self._send_html(HTTPStatus.OK, render_home_page())
            return

        if path == "/favicon.svg":
            self._send_bytes(HTTPStatus.OK, FAVICON_SVG.encode("utf-8"), "image/svg+xml; charset=utf-8")
            return

        if path == "/health":
            payload = json.dumps({"status": "ok", "departments": len(DEPARTMENTS)}).encode("utf-8")
            self._send_bytes(HTTPStatus.OK, payload, "application/json; charset=utf-8")
            return

        if path.startswith("/department/"):
            dept_id = path[len("/department/"):]
            dept = DEPARTMENT_BY_ID.get(dept_id)
            if dept is not None:
                self._send_html(HTTPStatus.OK, render_department_page(dept))
                return

        self._send_html(
            HTTPStatus.NOT_FOUND,
            "<!doctype html><html><body style='font-family:sans-serif;padding:3rem;background:#f3f9f6;'>"
            "<h1>404 — Page Not Found</h1>"
            "<p><a href='/' style='color:#2563eb;'>Return to K Stone Consultant Home</a></p>"
            "</body></html>",
        )

    def log_message(self, format: str, *args: object) -> None:
        print(f"[K2] {self.address_string()} - {format % args}")

    def _send_html(self, status: HTTPStatus, content: str) -> None:
        self._send_bytes(status, content.encode("utf-8"), "text/html; charset=utf-8")

    def _send_bytes(self, status: HTTPStatus, data: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def build_static(output_dir: Path) -> None:
    """Export static HTML files into output_dir (default: docs/) for GitHub Pages."""
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")
    (output_dir / "favicon.svg").write_text(FAVICON_SVG, encoding="utf-8")
    (output_dir / "index.html").write_text(render_home_page(static_mode=True), encoding="utf-8")

    for dept in DEPARTMENTS:
        dept_dir = output_dir / "department" / dept["id"]
        dept_dir.mkdir(parents=True, exist_ok=True)
        (dept_dir / "index.html").write_text(
            render_department_page(dept, static_mode=True),
            encoding="utf-8",
        )

    print(f"Built static GitHub Pages site in: {output_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the pure-Python K2 website.")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind (default: 8000)")
    parser.add_argument("--open", action="store_true", help="Open the website in the default browser")
    parser.add_argument(
        "--build",
        action="store_true",
        help="Export static HTML files into docs/ for GitHub Pages instead of starting the server",
    )
    parser.add_argument(
        "--output",
        default="docs",
        help="Output folder for --build (default: docs)",
    )
    args = parser.parse_args()

    if args.build:
        build_static(Path(__file__).resolve().parent / args.output)
        return

    server = ThreadingHTTPServer((args.host, args.port), K2RequestHandler)
    url = f"http://{args.host}:{args.port}/"
    print(f"K2 Python website running at {url} (Press Ctrl+C to stop)")

    if args.open:
        webbrowser.open(url)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down K2 server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

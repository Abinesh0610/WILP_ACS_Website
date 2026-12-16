import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from resource_catalog import get_resource_json


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            body = get_resource_json()
        except OSError as error:
            self.send_error(500, f"Could not scan resource folders: {error}")
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

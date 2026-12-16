import json
import mimetypes
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, urlsplit


PROJECT_ROOT = Path(__file__).resolve().parent
RESOURCE_ROOT = PROJECT_ROOT / "resources"
RESOURCE_GROUPS = {
    "ACS": "acs",
    "ACE": "ace",
    "Guides": "guides",
}


class ProjectRequestHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def do_GET(self):
        if urlsplit(self.path).path == "/api/resources":
            self.send_resource_catalog()
            return
        super().do_GET()

    def send_resource_catalog(self):
        try:
            groups = {}
            for label, folder_name in RESOURCE_GROUPS.items():
                folder = RESOURCE_ROOT / folder_name
                if not folder.is_dir():
                    raise FileNotFoundError(f"Missing resource folder: {folder}")

                files = []
                for path in folder.rglob("*"):
                    if not path.is_file() or path.is_symlink():
                        continue

                    relative_path = path.relative_to(PROJECT_ROOT).as_posix()
                    suffix = path.suffix.lstrip(".").upper()
                    files.append(
                        {
                            "name": path.name,
                            "type": suffix or "FILE",
                            "url": "/" + quote(relative_path, safe="/"),
                        }
                    )

                groups[label] = sorted(
                    files,
                    key=lambda item: (
                        item["name"].casefold() != "intro_acs.pptx" if label == "ACS" else False,
                        item["name"].casefold(),
                        item["url"].casefold(),
                    ),
                )
        except OSError as error:
            self.send_error(500, f"Could not scan resource folders: {error}")
            return

        body = json.dumps(groups, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def guess_type(self, path):
        if path.lower().endswith(".pptx"):
            return "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        return mimetypes.guess_type(path)[0] or "application/octet-stream"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    host = "0.0.0.0" if "PORT" in os.environ else "127.0.0.1"
    server = ThreadingHTTPServer((host, port), ProjectRequestHandler)
    print(f"Serving ACS_LAB on {host}:{port} (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

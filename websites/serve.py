"""Serve the seven pages and their local evidence on loopback."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SCENE = "evals/scroll-3d-trial/site"
EVIDENCE = (
    "evals/projects/moc-an/",
    "evals/projects/cham-nho/",
    "evals/projects/kho-nhip/",
    "evals/projects/tu-sach/",
    "evals/media-trial/",
    SCENE + "/",
)


class ShowcaseHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        if urlsplit(self.path).path == "/":
            self.send_response(302)
            self.send_header("Location", "/websites/")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        return super().send_head()

    def translate_path(self, path):
        request_path = unquote(urlsplit(path).path)
        if request_path in {"/scene.js", "/scene.css"} or request_path.startswith("/assets/"):
            request_path = "/" + SCENE + request_path

        # Resolve before checking allowed mounts, including symlink destinations.
        target = (ROOT / request_path.lstrip("/")).resolve()
        if target.is_relative_to(ROOT):
            relative = target.relative_to(ROOT).as_posix()
            roots = ("websites/", *EVIDENCE)
            if any(relative == mount.rstrip("/") or relative.startswith(mount) for mount in roots):
                return str(target)
        return str(ROOT / "websites" / ".unavailable")

    def list_directory(self, path):
        self.send_error(404)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8770)
    args = parser.parse_args()
    handler = partial(ShowcaseHandler, directory=ROOT)
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"http://127.0.0.1:{args.port}/websites/", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()

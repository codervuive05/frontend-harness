"""Check the media page in Chromium using temporary synthetic assets."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    with TemporaryDirectory() as folder:
        site = Path(folder)
        assets = site / "assets"
        assets.mkdir()
        for name in ("index.html", "mark.svg"):
            shutil.copyfile(ROOT / name, site / name)
        subprocess.run([
            args.ffmpeg, "-v", "error", "-f", "lavfi", "-i",
            "testsrc2=size=320x180:rate=12", "-t", "2", "-an", "-c:v", "libvpx",
            str(assets / "exhibition.webm"),
        ], check=True)
        subprocess.run([
            args.ffmpeg, "-v", "error", "-i", str(assets / "exhibition.webm"),
            "-frames:v", "1", str(assets / "hero.webp"),
        ], check=True)
        handler = partial(SimpleHTTPRequestHandler, directory=site)
        with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            Thread(target=server.serve_forever, daemon=True).start()
            url = f"http://127.0.0.1:{server.server_port}/"
            try:
                with sync_playwright() as playwright:
                    browser = playwright.chromium.launch()
                    for width in (320, 1440):
                        page = browser.new_page(viewport={"width": width, "height": 850},
                                                reduced_motion="reduce")
                        page.goto(url)
                        video = page.locator("video")
                        assert video.evaluate("v => v.paused && v.playsInline && !v.autoplay")
                        page.get_by_role("button", name="Phát phim", exact=True).press("Enter")
                        page.wait_for_function("document.querySelector('video').currentTime > .2")
                        page.get_by_role("button", name="Tạm dừng phim", exact=True).press("Enter")
                        assert video.evaluate("v => v.paused")
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                        page.close()
                    page = browser.new_page()
                    page.route("**/exhibition.webm", lambda request: request.abort())
                    page.goto(url)
                    page.get_by_role("button", name="Phát phim", exact=True).click()
                    page.get_by_role("status").wait_for(state="visible")
                    assert page.get_by_role("heading", name="Đất qua lửa").is_visible()
                    browser.close()
            finally:
                server.shutdown()
    print("Chromium media smoke passed: keyboard playback/pause, reduced motion, layout and failure.")


if __name__ == "__main__":
    main()

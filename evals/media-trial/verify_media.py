"""Export the local exhibition assets and exercise them in Chrome."""

import argparse
import base64
import json
import subprocess
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "evidence"
checks = []


def require(condition, description):
    assert condition, description
    checks.append(description)


def export_assets(page, url, ffmpeg, authored_clip=True):
    page.goto(url + "/assets/master.png")
    files = page.evaluate("""async () => {
      const image = document.querySelector("img");
      await image.decode();
      const mark = new Image();
      mark.src = "/mark.svg";
      await mark.decode();
      const canvas = document.createElement("canvas");
      const ctx = canvas.getContext("2d");
      canvas.width = image.naturalWidth;
      canvas.height = image.naturalHeight;
      ctx.drawImage(image, 0, 0);
      const hero = canvas.toDataURL("image/webp", .86);
      canvas.width = 960;
      canvas.height = 540;
      ctx.fillStyle = "#2e4b37";
      ctx.fillRect(0, 0, 960, 540);
      ctx.drawImage(mark, 414, 204, 132, 132);
      return {"hero.webp": hero, "intro.png": canvas.toDataURL("image/png")};
    }""")
    for name, value in files.items():
        (ASSETS / name).write_bytes(base64.b64decode(value.split(",", 1)[1]))

    if not authored_clip:
        return
    subprocess.run([
        ffmpeg, "-y", "-loglevel", "error",
        "-loop", "1", "-framerate", "24", "-i", str(ASSETS / "intro.png"),
        "-loop", "1", "-framerate", "24", "-i", str(ASSETS / "hero.webp"),
        "-filter_complex", (
            "[0:v]format=yuv444p[a];[1:v]scale=960:540,setsar=1,format=yuv444p[b];"
            "[a][b]xfade=transition=fade:duration=0.55:offset=1,format=yuv420p"
        ),
        "-t", "3.3", "-an", "-c:v", "libvpx", "-b:v", "800k", str(ASSETS / "exhibition.webm"),
    ], check=True)


def import_generated_video(ffmpeg, source):
    """Create web derivatives of a supplied clip and preserve the authored trial."""
    if not source.is_file():
        raise SystemExit(f"Generated video input not found: {source}")
    video = ASSETS / "ai-exhibition.webm"
    poster = ASSETS / "ai-poster.jpg"
    if source in {video.resolve(), poster.resolve()}:
        raise SystemExit("Choose a source outside the generated web output paths.")
    subprocess.run([
        ffmpeg, "-y", "-loglevel", "error", "-i", str(source), "-map", "0:v:0",
        "-vf", "scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2,setsar=1",
        "-an", "-c:v", "libvpx", "-pix_fmt", "yuv420p", "-b:v", "800k", str(video),
    ], check=True)
    subprocess.run([
        ffmpeg, "-y", "-loglevel", "error", "-i", str(video),
        "-frames:v", "1", "-update", "1", str(poster),
    ], check=True)
    markup = (ROOT / "index.html").read_text(encoding="utf-8")
    markup = markup.replace("assets/exhibition.webm", "assets/ai-exhibition.webm")
    markup = markup.replace('poster="assets/hero.webp"', 'poster="assets/ai-poster.jpg"')
    markup = markup.replace(
        "Đoạn phim ngắn không lời mở đầu bằng dấu hiệu hình bình, rồi chuyển sang ba hiện vật trong phòng trưng bày.",
        "Clip minh họa không lời do AI tạo cho triển lãm gốm.",
    )
    (ROOT / "ai-preview.html").write_text(markup, encoding="utf-8")


def verify(browser, url, generated=False):
    filename = "ai-exhibition.webm" if generated else "exhibition.webm"
    label = "exhibition-ai" if generated else "exhibition"
    for width in (320, 390, 768, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900}, reduced_motion="reduce")
        page.goto(url)
        page.locator("#hero").evaluate("image => image.decode()")
        require(page.locator('#hero').is_visible(), f"{width}: hero decoded and displayed")
        require(page.locator(".brand img").evaluate("image => image.complete && image.naturalWidth > 0"),
                f"{width}: brand mark decoded")
        require(page.evaluate("document.documentElement.scrollWidth === innerWidth"), f"{width}: no horizontal overflow")
        action = page.get_by_role("link", name="Xem phim giới thiệu")
        action.focus()
        page.keyboard.press("Enter")
        require(page.evaluate("location.hash === '#phim'"), f"{width}: keyboard reaches film")
        page.evaluate("document.fonts.ready")
        session = page.context.new_cdp_session(page)
        session.send("DOM.enable")
        session.send("CSS.enable")
        root = session.send("DOM.getDocument")["root"]["nodeId"]
        heading = session.send("DOM.querySelector", {"nodeId": root, "selector": "#title"})["nodeId"]
        fonts = session.send("CSS.getPlatformFontsForNode", {"nodeId": heading})["fonts"]
        require(bool(fonts) and all(f["familyName"] == "Noto Serif" and f["isCustomFont"] for f in fonts),
                f"{width}: Noto Serif rendered the Vietnamese heading without fallback")
        video = page.locator("video")
        require(video.evaluate("v => v.paused && v.controls && v.playsInline && !v.autoplay"),
                f"{width}: poster with user-controlled inline playback")
        if generated:
            require(video.evaluate("""async v => {
              const poster = new Image();
              poster.src = v.poster;
              await poster.decode();
              return poster.naturalWidth === 960 && poster.src.endsWith('/assets/ai-poster.jpg');
            }"""), f"{width}: generated poster decoded from separate web asset")
            require(video.evaluate("v => v.currentSrc.endsWith('/assets/ai-exhibition.webm')"),
                    f"{width}: video points to the generated web export")
        page.get_by_role("button", name="Phát phim", exact=True).click()
        page.wait_for_function("document.querySelector('video').currentTime > .2")
        require(video.evaluate("v => v.videoWidth === 960 && v.videoHeight === 540"), f"{width}: exported WebM plays")
        require(video.evaluate("(v, minimum) => Number.isFinite(v.duration) && v.duration > minimum",
                               0.8 if generated else 3),
                f"{width}: export reports its finite duration")
        if generated:
            page.wait_for_function("document.querySelector('video').currentTime >= .5")
        else:
            page.wait_for_function("document.querySelector('video').currentTime >= 2.2")
            colors = video.evaluate("""v => {
              const c = document.createElement('canvas');
              c.width = 960;
              c.height = 540;
              const context = c.getContext('2d');
              context.drawImage(v, 0, 0);
              const videoPixel = context.getImageData(700, 70, 1, 1).data;
              context.drawImage(document.querySelector('#hero'), 0, 0, 960, 540);
              const imagePixel = context.getImageData(700, 70, 1, 1).data;
              return [Array.from(videoPixel), Array.from(imagePixel)];
            }""")
            require(max(abs(a - b) for a, b in zip(*colors)) < 20,
                    f"{width}: later frame displays the exhibition image {colors}")
        page.get_by_role("button", name="Tạm dừng phim", exact=True).click()
        require(video.evaluate("v => v.paused"), f"{width}: video pauses")
        page.evaluate("window.scrollTo(0,0)")
        page.screenshot(path=OUT / f"{label}-{width}.png", full_page=True)
        page.close()

    page = browser.new_page()
    page.route("**/assets/hero.webp", lambda route: route.abort())
    page.route(f"**/assets/{filename}", lambda route: route.abort())
    page.goto(url)
    page.locator("#image-status").wait_for(state="visible")
    require(page.get_by_role("heading", name="Dấu Men").is_visible(), "image error preserves exhibition content")
    page.get_by_role("button", name="Phát phim", exact=True).click()
    page.locator("#media-status").wait_for(state="visible")
    require(page.get_by_role("heading", name="Đất qua lửa").is_visible(), "video error retains text and status")
    page.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--generated-video", type=Path, help="Silent exhibit clip to import and test separately")
    args = parser.parse_args()
    if not (ASSETS / "master.png").is_file():
        raise SystemExit("Place the generated source image at assets/master.png first.")
    OUT.mkdir(exist_ok=True)
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=ROOT)) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(channel="chrome")
                page = browser.new_page()
                export_assets(page, url, args.ffmpeg, authored_clip=not args.generated_video)
                page.close()
                if args.generated_video:
                    import_generated_video(args.ffmpeg, args.generated_video.resolve())
                verify(browser, url + ("/ai-preview.html" if args.generated_video else ""),
                       generated=bool(args.generated_video))
        finally:
            server.shutdown()
    names = ["master.png", "hero.webp"]
    names += ["ai-exhibition.webm", "ai-poster.jpg"] if args.generated_video else ["exhibition.webm"]
    result = {"checks": checks, "asset_bytes": {name: (ASSETS / name).stat().st_size for name in names}}
    (OUT / ("report-ai.json" if args.generated_video else "report.json")).write_text(
        json.dumps(result, indent=2), encoding="utf-8")
    print(f"{len(checks)} checks passed. {result['asset_bytes']}")


if __name__ == "__main__":
    main()

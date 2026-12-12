"""Capture independent source reloads without overwriting the historical baseline."""
import json
from pathlib import Path

from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops, ImageStat

ROOT = Path(__file__).resolve().parent
SOURCE = json.loads((ROOT / "evidence/source/capture.json").read_text(encoding="utf-8"))
OUT = ROOT / "evidence/framing-retest"
OUT.mkdir(parents=True, exist_ok=True)
POSE = SOURCE["views"]["768"]["states"][3]["cards"][3]["orientation"]
CAMERA = """m => {
    const {x,y,z} = m.getCameraTarget();
    const {theta,phi,radius} = m.getCameraOrbit();
    return {x,y,z,theta,phi,radius,fov:m.getFieldOfView()};
}"""


def main():
    captures = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for attempt in (1, 2):
            page = browser.new_page(viewport={"width": 768, "height": 900})
            page.goto(SOURCE["url"], wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.locator(".cards").evaluate("e => e.scrollLeft = 3*e.clientWidth")
            model = page.locator("model-viewer").nth(2)
            page.wait_for_function("document.querySelectorAll('model-viewer')[2].loaded", timeout=60000)
            model.evaluate("(m, pose) => m.orientation = pose", POSE)
            page.wait_for_timeout(600)
            page.screenshot(path=OUT / f"source-{attempt}.png")
            captures.append({"camera": model.evaluate(CAMERA), "pose": POSE})
            page.close()
        page = browser.new_page(viewport={"width": 768, "height": 900}, reduced_motion="reduce")
        pending = []
        model_name = Path(SOURCE["models"][2]["src"]).name
        page.route(f"**/{model_name}", lambda route: pending.append(route))
        page.goto("http://127.0.0.1:8767/", wait_until="domcontentloaded")
        page.locator(".cards").focus()
        for _ in range(3):
            page.keyboard.press("ArrowRight")
            page.wait_for_timeout(100)
        model = page.locator("model-viewer").nth(2)
        page.wait_for_function("!!customElements.get('model-viewer')")
        page.locator(".product").nth(2).locator(".fallback").wait_for(state="visible")
        assert model.evaluate("m => !m.loaded && m.orientation.split(/\\s+/).every(v => parseFloat(v) === 0)")
        assert len(pending) == 1, "Adidas request should be pending while its loading UI is visible"
        pending[0].continue_()
        page.wait_for_function("document.querySelectorAll('model-viewer')[2].orientation === '0deg 0deg -225deg'")
        model.evaluate("(m, pose) => m.orientation = pose", POSE)
        page.wait_for_timeout(600)
        page.screenshot(path=OUT / "local-late-load.png")
        camera = model.evaluate(CAMERA)
        assert max(abs(camera[k] - captures[0]["camera"][k]) for k in camera) <= .001
        with Image.open(OUT / "source-1.png") as source, Image.open(OUT / "local-late-load.png") as local:
            crop = (92, 252, 676, 711)
            diff = ImageChops.difference(source.convert("RGB").crop(crop), local.convert("RGB").crop(crop))
            error = sum(ImageStat.Stat(diff).mean) / 3
        assert error <= 1, error
        (OUT / "local-late-load.json").write_text(
            json.dumps({"camera": camera, "pose": POSE, "central_mae": error}, indent=2), encoding="utf-8"
        )
        browser.close()
    (OUT / "source.json").write_text(json.dumps(captures, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

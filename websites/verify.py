"""Browser smoke check for the Frontend Harness showcase."""

import argparse
import json
import os
import subprocess
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import expect, sync_playwright
from serve import ShowcaseHandler, ThreadingHTTPServer


class QuietHandler(ShowcaseHandler):
    def log_request(self, code="-", size="-"):
        if str(code).startswith(("4", "5")):
            super().log_request(code, size)


ROOT = Path(__file__).resolve().parents[1]
PAGES = ("01-overview", "02-gallery", "03-compare", "04-catalog",
         "05-workbench", "06-motion", "07-playbook")


def verify_data():
    live = json.loads((ROOT / "skills/frontend-harness/data/design-directions.json").read_text(encoding="utf-8"))
    snapshot = json.loads((ROOT / "websites/shared/catalog-data.json").read_text(encoding="utf-8"))
    narrative_keys = {"context", "distribution", "layout"}
    for source, localized in zip(live["directions"], snapshot, strict=True):
        assert {key:value for key,value in source.items() if key not in narrative_keys} == {
            key:value for key,value in localized.items() if key not in narrative_keys
        }, source["id"]
        assert all(localized[key].strip() for key in narrative_keys), source["id"]
    exports = (ROOT / "websites/shared/routes.js").read_text(encoding="utf-8")
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    for example in json.loads(exports.removeprefix("export const routes = ").strip().removesuffix(";")):
        result = subprocess.check_output(
            [sys.executable, "-m", "frontend_harness", "route", example["brief"]],
            cwd=ROOT, env=env, text=True, encoding="utf-8",
        )
        actual = json.loads(result)
        for key in ("modes", "deliverable", "references", "criteria"):
            value = [item["id"] for item in actual[key]] if key == "criteria" else actual[key]
            assert example[key] == value, (example["title"], key)


def verify_page(page, base, name, width, screenshots, checked_links=None, public=False):
    response = page.goto(urljoin(base, name + "/"), wait_until="networkidle")
    assert response and response.ok, name
    local_evidence = not public and urlsplit(base).hostname in {"localhost", "127.0.0.1", "::1"}
    if checked_links is None:
        checked_links = set()
    assert page.locator("h1").count() == 1
    expect(page.locator("html")).to_have_attribute("lang", "en")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (name, width)
    assert page.locator("#footer nav a").count() == 8
    for link in page.locator("a[href]").evaluate_all("links => links.map(link => link.href)"):
        if urlsplit(link).netloc != urlsplit(base).netloc:
            continue
        path, _, fragment = link.partition("#")
        if path not in checked_links:
            # Retry transport resets only; HTTP failures must still fail the suite.
            response = page.request.head(path, max_retries=2)
            assert response.ok, (name, link, response.status)
            checked_links.add(path)
        if fragment and path == page.url:
            assert page.evaluate("id => !!document.getElementById(id)", fragment), link

    if screenshots and width in {390, 1440}:
        page.screenshot(path=str(screenshots / f"{name}-{width}.png"), animations="disabled")

    if name == "01-overview":
        page.get_by_role("button", name="Stock Pulse", exact=True).click()
        if width == 1440:
            page.locator("#audit-playback").scroll_into_view_if_needed()
            expect(page.locator("#audit-round")).to_contain_text("issues resolved", timeout=4500)
            page.get_by_role("button", name="Replay fixes").click()
            expect(page.locator("#audit-round")).to_contain_text("Checking the fixes")
            expect(page.locator("#audit-round")).to_contain_text("issues resolved", timeout=4500)
        expect(page.locator("#hero-shot")).to_have_attribute("href", urljoin(base, "02-gallery/?case=stock"))
        page.get_by_role("button", name="390 px", exact=True).click()
        expect(page.locator("#proof-display")).to_have_attribute("data-view", "phone")
        expect(page.locator("#proof-result")).to_contain_text("Date selection")
        page.get_by_role("button", name="768 px", exact=True).click()
        expect(page.locator("#proof-display img")).to_have_attribute("alt", "Stock Pulse, tablet screenshot")
        page.get_by_role("button", name="Design only").click()
        expect(page.locator("#route-result")).to_contain_text("design-artifact")
        install_tab = page.get_by_role("tab", name="CLI", exact=True)
        install_tab.press("ArrowRight")
        expect(page.get_by_role("tab", name="Codex", exact=True)).to_have_attribute("aria-selected", "true")
        expect(page.get_by_role("tabpanel")).to_contain_text("$frontend-harness")
        page.get_by_role("tab", name="Antigravity", exact=True).click()
        expect(page.get_by_role("tabpanel")).to_contain_text("/frontend-harness")
        page.get_by_role("button", name="Play first draft", exact=True).click()
        before = page.locator("#revision-0")
        expect(before).to_be_visible()
        page.wait_for_function("document.querySelector('#revision-0').scrollTop > 0")
        page.get_by_role("button", name="Play review", exact=True).click()
        expect(page.locator(".session-status")).to_contain_text("Read the brief")
        next_label = "Next step" if width == 390 else "Pause review"
        page.get_by_role("button", name=next_label, exact=True).click()
        if width == 390:
            expect(page.locator(".session-status")).to_contain_text("Review the initial design")
        else:
            expect(page.get_by_role("button", name="Resume review", exact=True)).to_be_visible()
        page.get_by_text("Do I need the CLI?", exact=True).click()
        expect(page.get_by_text("No. Agents can read the skill", exact=False)).to_be_visible()
    elif name == "02-gallery":
        page.get_by_role("button", name="Media", exact=True).click()
        expect(page.locator("#case-count")).to_have_text("1 project")
        opener = page.get_by_role("button", name="Open project Glaze Marks")
        opener.click()
        dialog = page.get_by_role("dialog", name="Glaze Marks")
        expect(dialog).to_be_visible()
        dialog.get_by_role("button", name="Mobile").click()
        expect(dialog.locator(".mobile-preview")).to_be_visible()
        demo = dialog.get_by_role("link", name="Open demo")
        if local_evidence:
            expect(demo).to_have_attribute("href", "../../evals/media-trial/ai-preview.html")
        else:
            expect(demo).to_have_count(0)
        page.keyboard.press("Escape")
        expect(dialog).to_be_hidden()
        expect(opener).to_be_focused()
        page.goto(urljoin(base, "02-gallery/?case=art"))
        expect(page.get_by_role("dialog", name="Little Dots")).to_be_visible()
    elif name == "03-compare":
        reel = page.locator("#compare-reel a").first
        first_href = reel.get_attribute("href")
        page.get_by_role("button", name="Shuffle previews").click()
        assert reel.get_attribute("href") != first_href
        page.get_by_role("button", name="Little Dots").click()
        slider = page.get_by_role("slider")
        slider.focus()
        slider.press("ArrowRight")
        expect(slider).to_have_value("51")
        stage = page.locator("#comparison-stage")
        assert stage.evaluate("el => el.style.getPropertyValue('--split')") == "51%"
        stage.scroll_into_view_if_needed()
        bounds = stage.bounding_box()
        y = bounds["y"] + bounds["height"] / 2
        page.mouse.move(bounds["x"] + bounds["width"] * .35, y)
        page.mouse.down()
        page.mouse.move(bounds["x"] + bounds["width"] * .8, y, steps=5)
        page.mouse.up()
        expect(slider).to_have_value("80")
    elif name == "04-catalog":
        expect(page.locator("#catalog-count")).to_have_text("20 design directions")
        expect(page.locator("body")).to_have_class("catalog-light")
        page.locator("#catalog-theme").click()
        expect(page.locator("body")).not_to_have_class("catalog-light")
        page.locator("#catalog-theme").click()
        expect(page.locator("body")).to_have_class("catalog-light")
        query = page.get_by_role("searchbox")
        query.fill("warehouse operations")
        expect(page.locator("#catalog-count")).to_have_text("1 design direction")
        page.get_by_text("Colors, distribution, and layout").click()
        expect(page.get_by_text("#F4F7FA")).to_be_visible()
        page.locator("#catalog-surface").select_option("reading")
        expect(page.locator("#catalog-count")).to_have_text("0 design directions")
    elif name == "05-workbench":
        page.get_by_role("button", name="Generate media").click()
        expect(page.locator("#route-result")).to_contain_text("video-assets.md")
        expect(page.locator(".route-criteria")).to_contain_text("media")
        page.locator(".prompt-cards button").last.click()
        expect(page.locator("#route-result")).to_contain_text("design-artifact")
    elif name == "06-motion":
        page.locator("#transform-angle").press("ArrowRight")
        expect(page.locator("#angle-value")).to_have_text("33°")
        page.get_by_role("button", name="Model 2", exact=True).click()
        expect(page.locator("#motion-caption")).to_contain_text("Model 2")
        page.wait_for_function("document.querySelector('#motion-frame img').naturalWidth > 0")
        if not local_evidence:
            expect(page.get_by_role("link", name="Try the interactive 3D study")).to_have_attribute("href", "#transform-title")
            expect(page.locator('.motion-description')).to_contain_text('captured frames')
        if local_evidence and page.context.browser.browser_type.name == "chromium" and width == 1440:
            page.get_by_role("button", name="Open WebGL demo", exact=True).click()
            frame = page.frame_locator("#live-motion iframe")
            expect(frame.locator(".card").first).to_be_visible(timeout=12000)
            frame.locator("[data-state='ready']").first.wait_for(timeout=25000)
            frame.locator("#next").click()
            frame.locator("#motion").click()
            expect(frame.locator("#motion")).to_have_attribute("aria-pressed", "true")
            frame.locator("#about").click()
            expect(frame.locator("dialog")).to_be_visible()
            frame.get_by_role("button", name="Close", exact=True).click()
            page.get_by_role("button", name="Close WebGL demo").click()
            expect(page.locator("#live-motion")).to_be_hidden()
    elif name == "07-playbook":
        expect(page.locator("#guide-count")).to_have_text("18 playbooks")
        page.locator("#guide-output").select_option("evidence")
        expect(page.locator("#guide-count")).to_have_text("3 playbooks")
        page.locator("#guide-output").select_option("")
        page.locator("#guide-order").select_option("name")
        page.get_by_role("button", name="Media", exact=True).click()
        expect(page.locator("#guide-count")).to_have_text("5 playbooks")
        page.get_by_role("searchbox").fill("graphics and charts")
        expect(page.locator("#guide-count")).to_have_text("1 playbook")
        expect(page.locator("#guide-grid")).to_contain_text("Graphics and charts")
        page.locator("summary").get_by_text("Antigravity").click()
        expect(page.get_by_text("~/.gemini/config/skills/", exact=True)).to_be_visible()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", help="Use an already running preview server")
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--browser", choices=("all", "chrome", "chromium", "webkit"), default="all")
    parser.add_argument("--public", action="store_true", help="Test the built public tree without optional local demos")
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    verify_data()
    server = None
    if not args.url:
        handler = QuietHandler
        if args.public:
            directory = ROOT / "dist/showcase"
            if not (directory / "index.html").is_file():
                parser.error("build the public tree with websites/build_public.py first")
            handler = partial(SimpleHTTPRequestHandler, directory=str(directory))
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        Thread(target=server.serve_forever, daemon=True).start()
        args.url = f"http://127.0.0.1:{server.server_port}/websites/"
    try:
        run_browser_checks(args.url, args.screenshots, args.browser, args.public)
    finally:
        if server:
            server.shutdown()
            server.server_close()


def run_browser_checks(url, output, selected="all", public=False):
    with sync_playwright() as playwright:
        engines = []
        if selected in {"all", "chrome", "chromium"}:
            options = {"args": ["--enable-unsafe-swiftshader"]}
            if selected != "chromium":
                options["channel"] = "chrome"
            engines.append((playwright.chromium, options, (320, 390, 768, 1440)))
        if selected in {"all", "webkit"}:
            engines.append((playwright.webkit, {}, (390, 1440)))
        checked_links = set()
        for engine, options, widths in engines:
            browser = engine.launch(**options)
            for width in widths:
                context = browser.new_context(
                    viewport={"width": width, "height": 900 if width >= 768 else 844},
                    reduced_motion="reduce" if width == 390 else "no-preference",
                    has_touch=width <= 390,
                )
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error, errors=errors: errors.append(str(error)))
                for name in PAGES:
                    screenshots = output if engine.name == "chromium" else None
                    verify_page(page, url, name, width, screenshots, checked_links, public)
                    assert not errors, (name, errors)
                if not public and urlsplit(url).hostname in {"localhost", "127.0.0.1", "::1"} and engine.name == "chromium" and width == 1440:
                    page.goto(urljoin(url, "../evals/media-trial/ai-preview.html"))
                    page.locator("#play-film").click()
                    page.wait_for_function("document.querySelector('video').currentTime > 0", timeout=10000)
                    assert not errors, errors
                print(f"{engine.name} {width}: {len(PAGES)} pages passed", flush=True)
                context.close()
            browser.close()


if __name__ == "__main__":
    main()

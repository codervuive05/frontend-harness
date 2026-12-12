"""Build the public Cloudflare Pages static assets for the showcase."""

import argparse
from pathlib import Path
from shutil import copyfile

SITE = Path(__file__).resolve().parent
PAGES = (
    "01-overview", "02-gallery", "03-compare", "04-catalog",
    "05-workbench", "06-motion", "07-playbook",
)
SHARED = ("app.js", "cases.js", "routes.js", "catalog-data.json", "style.css")


def build(output: Path) -> None:
    paths = [Path("index.html"), Path("01-overview/overview.js")]
    paths.extend(Path(page, name) for page in PAGES for name in ("index.html", "page.css"))
    paths.extend(Path("shared", name) for name in SHARED)
    paths.extend(
        path.relative_to(SITE)
        for path in sorted((SITE / "shared/assets").iterdir())
        if path.suffix in {".webp", ".woff"} or path.name == "font-license.txt"
    )
    allowed = {Path("websites", path) for path in paths} | {Path("index.html")}
    existing = {path.relative_to(output) for path in output.rglob("*") if path.is_file()}
    if existing - allowed:
        extra = ", ".join(str(path) for path in sorted(existing - allowed))
        raise ValueError(f"Output contains files outside the public showcase: {extra}")
    for relative in paths:
        destination = output / "websites" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        copyfile(SITE / relative, destination)
        if relative == Path("shared/app.js"):
            source = destination.read_text(encoding="utf-8")
            lines = source.splitlines(keepends=True)
            assert sum(line.startswith("const localEvidence = ") for line in lines) == 1
            destination.write_text("".join(
                "const localEvidence = false;\n" if line.startswith("const localEvidence = ") else line
                for line in lines
            ), encoding="utf-8")
    root_page = (SITE / "index.html").read_text(encoding="utf-8")
    (output / "index.html").write_text(
        root_page.replace("01-overview/", "/websites/01-overview/"), encoding="utf-8"
    )
    print(f"Built {len(allowed)} public files in {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SITE.parent / "dist/showcase")
    build(parser.parse_args().output.resolve())

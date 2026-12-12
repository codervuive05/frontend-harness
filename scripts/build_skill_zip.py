"""Build the portable Agent Skill archive from its canonical source tree."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "frontend-harness"
EXCLUDED = {".DS_Store", "Thumbs.db", "__pycache__"}


def build(target: Path) -> None:
    if not (SKILL / "SKILL.md").is_file():
        raise ValueError(f"missing skill entry point: {SKILL / 'SKILL.md'}")
    files = []
    for path in sorted(SKILL.rglob("*")):
        relative = path.relative_to(SKILL)
        if EXCLUDED.intersection(relative.parts) or path.suffix in {".pyc", ".pyo"}:
            continue
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"cannot archive a redirected skill file: {relative}")
        if path.is_file():
            files.append(path)
    target = target.resolve()
    if target.is_relative_to(SKILL):
        raise ValueError("archive output must be outside the skill source directory")
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "w") as archive:
        for path in files:
            entry = ZipInfo(path.relative_to(SKILL.parent).as_posix())
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = (0o100644 << 16)
            archive.writestr(entry, path.read_bytes())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/frontend-harness-skill.zip")
    args = parser.parse_args()
    try:
        build(args.output)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"build-skill-zip: {exc}\n")
    print(args.output.resolve())


if __name__ == "__main__":
    main()

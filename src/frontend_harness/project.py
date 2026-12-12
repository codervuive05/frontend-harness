"""Project-local storage and read-only repository inspection."""

import json
import os
import subprocess
import tempfile
from pathlib import Path


DIRECTORY = ".frontend-harness"
CONFIG = "config.json"
PLAN = "local/plan.json"
DEFAULT_CONFIG = {"schema_version": 1, "design_documents": [], "checks": {}}
IGNORES = "/local/\n"


def contained(root: Path, value: str) -> Path:
    candidate = Path(value)
    if candidate.anchor or ".." in candidate.parts:
        raise ValueError(f"expected a project-relative path: {value}")
    result = (root / candidate).resolve()
    if not result.is_relative_to(root):
        raise ValueError(f"path leaves the project: {value}")
    return result


def harness_path(root: Path, relative: str) -> Path:
    path = root / DIRECTORY / relative
    if path != path.resolve():
        raise ValueError(f"harness storage cannot use redirected paths: {path}")
    return path


def read_object(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"invalid UTF-8 JSON in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"expected a JSON object in {path}")
    return data


def source_state(root: Path) -> dict:
    """Capture revision and dirty state without recording filenames or remotes."""
    def git(*args):
        return subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True,
            timeout=5, check=False,
        )
    try:
        revision = git("rev-parse", "HEAD")
        status = git("status", "--porcelain", "--untracked-files=normal")
    except (OSError, subprocess.TimeoutExpired):
        return {"status": "unavailable", "commit": None, "dirty": None}
    if revision.returncode or status.returncode:
        return {"status": "unavailable", "commit": None, "dirty": None}
    return {"status": "observed", "commit": revision.stdout.decode("ascii").strip(),
            "dirty": bool(status.stdout)}


def write_object(path: Path, data: dict, *, create_only=False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if create_only:
        with path.open("x", encoding="utf-8") as stream:
            stream.write(content)
        return
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, prefix=".write-", delete=False
        ) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def initialize(root: Path) -> dict:
    config_path = harness_path(root, CONFIG)
    ignores = harness_path(root, ".gitignore")
    config_path.parent.mkdir(exist_ok=True)
    try:
        with ignores.open("x", encoding="utf-8") as stream:
            stream.write(IGNORES)
    except FileExistsError:
        verify_ignores(root)
    try:
        write_object(config_path, DEFAULT_CONFIG, create_only=True)
        return {"status": "created", "config": str(config_path)}
    except FileExistsError:
        read_config(root)
        return {"status": "present", "config": str(config_path)}


def verify_ignores(root: Path) -> None:
    path = harness_path(root, ".gitignore")
    if not path.is_file() or "/local/" not in path.read_text(encoding="utf-8-sig").splitlines():
        raise ValueError(f"add /local/ to {path} or initialize project storage first")


def read_config(root: Path) -> dict:
    path = harness_path(root, CONFIG)
    if not path.exists():
        return DEFAULT_CONFIG
    config = read_object(path)
    if type(config.get("schema_version")) is not int or config["schema_version"] != 1:
        raise ValueError(f"unsupported schema_version in {path}")
    documents = config.get("design_documents", [])
    if not isinstance(documents, list) or any(not isinstance(item, str) or not item for item in documents):
        raise ValueError("design_documents must be a list of non-empty project-relative paths")
    for document in documents:
        contained(root, document)
    checks = config.get("checks", {})
    if not isinstance(checks, dict):
        raise ValueError("checks must be a JSON object")
    for name, check in checks.items():
        if not name.strip() or not isinstance(check, dict):
            raise ValueError("each check must have a non-empty name and a JSON object")
        argv = check.get("argv")
        if not isinstance(argv, list) or not argv or any(
            not isinstance(arg, str) or not arg or "\x00" in arg for arg in argv
        ):
            raise ValueError(f"{name}: argv must be a non-empty array of non-empty strings")
        cwd = check.get("cwd", ".")
        if not isinstance(cwd, str) or not cwd:
            raise ValueError(f"{name}: cwd must be a project-relative path")
        contained(root, cwd)
        timeout = check.get("timeout_seconds", 60)
        if type(timeout) is not int or not 1 <= timeout <= 3600:
            raise ValueError(f"{name}: timeout_seconds must be an integer from 1 to 3600")
    return {"schema_version": 1, "design_documents": documents, "checks": checks}


def inspect_project(root: Path) -> dict:
    config = read_config(root)
    candidates = (
        "AGENTS.md", "PRODUCT.md", "DESIGN.md", "design-system/MASTER.md",
        "package.json", "pnpm-workspace.yaml", "pnpm-lock.yaml", "yarn.lock",
        "package-lock.json", "bun.lock", "bun.lockb", "index.html", "src",
        "app", "pages", "components", "public", "assets", "app.json",
        "pubspec.yaml", "Package.swift", "build.gradle.kts", ".storybook",
        ".harness/router.md", *config["design_documents"],
    )
    paths = [path for path in dict.fromkeys(candidates) if (root / path).exists()]
    missing = [path for path in config["design_documents"] if path not in paths]
    return {
        "project": str(root),
        "observed_paths": paths,
        "missing_design_documents": missing,
        "configured_checks": list(config["checks"]),
        "initialized": harness_path(root, CONFIG).is_file(),
    }

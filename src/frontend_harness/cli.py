"""Command-line entry point for the design router and check evidence."""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from .catalog import catalog
from .library import learn, library_path
from .checks import run_check
from .preview import preview
from .project import (
    PLAN, contained, harness_path, initialize, inspect_project, read_config,
    read_object, source_state, verify_ignores, write_object,
)
from .routing import CAPABILITIES, CRITERIA, MODES, suggest


def skill_root() -> Path:
    package = Path(__file__).resolve().parent
    bundled = package / "skill"
    if (bundled / "SKILL.md").is_file():
        return bundled
    checkout = package.parent.parent / "skills" / "frontend-harness"
    if (checkout / "SKILL.md").is_file():
        return checkout
    raise ValueError("could not locate the packaged frontend-harness skill")


def verification(args, root: Path) -> tuple[dict, int]:
    config = read_config(root)
    checks = config["checks"]
    requested = set(args.run)
    unknown = requested - checks.keys()
    if unknown:
        raise ValueError(f"unknown check: {', '.join(sorted(unknown))}")

    plan_file = harness_path(root, PLAN)
    plan = read_object(plan_file) if plan_file.is_file() else None
    if plan is None:
        criterion_ids = []
    else:
        raw_criteria = plan.get("criteria")
        if not isinstance(raw_criteria, list) or any(
            not isinstance(item, dict) or not isinstance(item.get("id"), str)
            or item["id"] not in CRITERIA for item in raw_criteria
        ):
            raise ValueError("invalid criteria in the saved route; save a fresh route")
        criterion_ids = list(dict.fromkeys(item["id"] for item in raw_criteria))

    observations = {}
    for name, status, note in args.record:
        if name not in criterion_ids or name in observations:
            raise ValueError(f"criterion is missing from the saved route or repeated: {name}")
        if status not in {"passed", "failed", "blocked", "source-only"} or not note.strip():
            raise ValueError("--record requires a supported status and a concrete evidence note")
        observations[name] = {"status": status, "note": note, "source": "reported"}

    criteria = [
        {"id": key, "description": CRITERIA[key], **observations.get(key, {"status": "not-run"})}
        for key in criterion_ids
    ]
    now = datetime.now(timezone.utc)
    report_path = None
    result = {
        "observed_at": now.isoformat(), "request": plan.get("request") if plan else None,
        "checks": [], "criteria": criteria, "status": "in-progress",
        "source_state": source_state(root),
    }
    if args.save:
        verify_ignores(root)
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{uuid4().hex[:8]}.json"
        report_path = harness_path(root, f"local/reports/{name}")
        result["report"] = str(report_path)
        write_object(report_path, result, create_only=True)

    for name, spec in checks.items():
        result["checks"].append(run_check(root, name, spec, name in requested))
        if report_path is not None:
            write_object(report_path, result)
    statuses = [item["status"] for item in [*result["checks"], *criteria]]
    if "failed" in statuses:
        status = "failed"
    elif statuses and all(item == "passed" for item in statuses):
        status = "passed"
    else:
        status = "pending"
    result["status"] = status
    if report_path is not None:
        write_object(report_path, result)
    return result, {"passed": 0, "failed": 1, "pending": 3}[status]


def doctor(root: Path) -> tuple[dict, int]:
    info = inspect_project(root)
    config = read_config(root)
    repository_issues = [f"missing design document: {path}" for path in info["missing_design_documents"]]
    if info["initialized"]:
        try:
            verify_ignores(root)
        except ValueError as exc:
            repository_issues.append(str(exc))
    repository_issues.extend(
        f"missing check directory: {name}"
        for name, check in config["checks"].items()
        if not contained(root, check.get("cwd", ".")).is_dir()
    )
    references = {rule.reference for rule in [*MODES.values(), *CAPABILITIES.values()]}
    directory = skill_root()
    if not (directory / "data" / "design-directions.json").is_file():
        repository_issues.append("missing design direction catalog")
    repository_issues.extend(
        f"missing skill reference: {name}"
        for name in sorted(references) if not (directory / "references" / f"{name}.md").is_file()
    )
    info.update(skill_directory=str(directory), issues=repository_issues)
    return info, bool(repository_issues)


def emit(value) -> None:
    # Escaping makes redirected JSON usable on Windows shells with legacy code pages.
    print(json.dumps(value, ensure_ascii=not sys.stdout.isatty(), indent=2))


def parser() -> argparse.ArgumentParser:
    command = argparse.ArgumentParser(prog="frontend-harness")
    command.add_argument("--project", type=Path, default=Path.cwd(), help="project folder")
    subs = command.add_subparsers(dest="action", required=True)
    subs.add_parser("init", help="create project-local configuration without overwriting it")
    subs.add_parser("inspect", help="show candidate project documents, entry points and checks")
    subs.add_parser("doctor", help="validate configuration, paths and bundled skill references")
    subs.add_parser("skill-path", help="show the directory that contains SKILL.md")
    design_catalog = subs.add_parser("catalog", help="show bundled design direction examples")
    design_catalog.add_argument(
        "--surface", choices=("marketing", "product-ui", "reading", "data-ui", "native-mobile", "immersive"),
    )
    design_catalog.add_argument("--preview", type=Path, metavar="HTML", help="write a new offline HTML specimen")
    design_catalog.add_argument("--query", help="filter context, font, distribution and layout words (accent-insensitive)")
    design_catalog.add_argument("--library", type=Path, help="shared local library; defaults to FRONTEND_HARNESS_LIBRARY")
    design_catalog.add_argument("--include-candidates", action="store_true", help="include unverified proposals")
    learning = subs.add_parser("learn", help="add original reusable directions to an explicit local library")
    learning.add_argument("input_json", type=Path)
    learning.add_argument("--library", type=Path, help="shared local library; defaults to FRONTEND_HARNESS_LIBRARY")
    route = subs.add_parser("route", help="suggest a design route from a Vietnamese or English request")
    route.add_argument("request")
    route.add_argument("--mode", action="append", choices=MODES, default=[])
    route.add_argument("--capability", action="append", choices=CAPABILITIES, default=[])
    route.add_argument("--save", action="store_true", help="replace the active local plan")
    verify = subs.add_parser("verify", help="preview checks or capture fresh verification evidence")
    verify.add_argument("--run", action="append", default=[], metavar="CHECK", help="run a trusted configured one-shot check")
    verify.add_argument("--record", action="append", nargs=3, default=[], metavar=("CRITERION", "STATUS", "NOTE"))
    verify.add_argument("--save", action="store_true", help="save a fresh, unique evidence report")
    return command


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure") and sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    args = parser().parse_args(argv)
    try:
        if args.action == "skill-path":
            print(os.fspath(skill_root()))
            return 0
        if args.action == "catalog":
            result = catalog(skill_root(), args.surface, args.library, args.include_candidates, args.query)
            if args.preview is not None:
                with args.preview.open("x", encoding="utf-8") as output:
                    output.write(preview(result))
                result["preview"] = str(args.preview.resolve())
            emit(result)
            return 0
        if args.action == "learn":
            emit(learn(args.input_json, library_path(args.library),
                       read_object(skill_root() / "data" / "design-directions.json")))
            return 0
        root = args.project.resolve(strict=True)
        if not root.is_dir():
            raise ValueError(f"project is not a directory: {root}")
        code = 0
        if args.action == "init":
            result = initialize(root)
        elif args.action == "inspect":
            result = inspect_project(root)
        elif args.action == "doctor":
            result, code = doctor(root)
        elif args.action == "route":
            result = suggest(args.request, args.mode, args.capability)
            result["project_context"] = inspect_project(root)
            if args.save:
                verify_ignores(root)
                path = harness_path(root, PLAN)
                write_object(path, result)
                result["plan"] = str(path)
        elif args.action == "verify":
            result, code = verification(args, root)
        emit(result)
        return int(code)
    except (OSError, ValueError) as exc:
        print(f"frontend-harness: {exc}", file=sys.stderr)
        return 2

"""Run an explicitly selected project check and collect its observed outcome."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

from .project import contained


def windows_node_command(argv: list[str]) -> list[str]:
    executable = shutil.which(argv[0])
    name = Path(argv[0]).stem.casefold()
    if name not in {"npm", "npx"} or executable is None or Path(executable).suffix.lower() != ".cmd":
        return argv

    node = shutil.which("node")
    if node:
        for directory in (Path(executable).parent, Path(node).parent):
            script = directory / "node_modules" / "npm" / "bin" / f"{name}-cli.js"
            if script.is_file():
                return [node, str(script), *argv[1:]]
    raise OSError(f"{name}: cannot locate the Node.js CLI script for {executable}")


def run_check(root: Path, name: str, spec: dict, selected: bool) -> dict:
    cwd = contained(root, spec.get("cwd", "."))
    result = {"id": name, "argv": spec["argv"], "cwd": str(cwd), "status": "not-run"}
    if not selected:
        return result
    try:
        argv = windows_node_command(spec["argv"]) if os.name == "nt" else spec["argv"]
        result["executed_argv"] = argv
        # A subprocess streams to stderr while stdout stays machine-readable JSON.
        process = subprocess.run(
            argv, cwd=cwd, stdin=subprocess.DEVNULL,
            stdout=sys.stderr, stderr=sys.stderr, timeout=spec.get("timeout_seconds", 60),
            check=False,
        )
        result.update(status="passed" if process.returncode == 0 else "failed", exit_code=process.returncode)
    except subprocess.TimeoutExpired:
        result.update(status="failed", reason="timeout")
    except OSError as exc:
        result.update(status="failed", reason=str(exc))
    return result

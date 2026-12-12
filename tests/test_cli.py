import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import frontend_harness


class CliTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.config = self.root / ".frontend-harness" / "config.json"
        self.env = {**os.environ, "PYTHONPATH": str(Path(frontend_harness.__file__).resolve().parent.parent)}

    def cli(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-m", "frontend_harness", "--project", str(self.root), *args],
            env=self.env, encoding="utf-8", capture_output=True, timeout=20, check=False,
        )
        self.assertEqual(result.returncode, expected, result.stderr or result.stdout)
        return json.loads(result.stdout) if result.stdout else result.stderr

    def write_config(self, **options):
        self.config.write_text(json.dumps({"schema_version": 1, **options}), encoding="utf-8")

    def test_init_inspect_doctor_and_repeat(self):
        self.assertEqual(self.cli("init")["status"], "created")
        self.write_config(design_documents=["DESIGN.md", "docs/theme.md"])
        (self.root / "DESIGN.md").write_text("# Design", encoding="utf-8")
        self.assertEqual(self.cli("init")["status"], "present")
        info = self.cli("inspect")
        self.assertIn("DESIGN.md", info["observed_paths"])
        self.assertEqual(info["missing_design_documents"], ["docs/theme.md"])
        self.assertEqual(self.cli("doctor", expected=1)["issues"], ["missing design document: docs/theme.md"])

    def test_verify_previews_and_only_executes_requested_check(self):
        self.cli("init")
        command = [sys.executable, "-c", "from pathlib import Path; Path('ran.txt').touch()"]
        self.write_config(checks={
            "smoke": {"argv": command},
            "failing": {"argv": [sys.executable, "-c", "raise SystemExit(8)"]},
        })
        preview = self.cli("verify", expected=3)
        self.assertEqual([row["status"] for row in preview["checks"]], ["not-run", "not-run"])
        self.assertFalse((self.root / "ran.txt").exists())
        report = self.cli("verify", "--run", "smoke", "--run", "failing", "--save", expected=1)
        self.assertTrue((self.root / "ran.txt").is_file())
        self.assertEqual([row["status"] for row in report["checks"]], ["passed", "failed"])
        self.assertEqual(report["checks"][1]["exit_code"], 8)
        self.assertEqual(json.loads(Path(report["report"]).read_text(encoding="utf-8")), report)

    def test_evidence_keeps_source_and_pending_distinct(self):
        self.cli("init")
        plan = self.cli("route", "Sửa menu bị vỡ trên mobile", "--save")
        self.assertTrue(Path(plan["plan"]).is_file())
        first = self.cli(
            "verify", "--record", "render", "source-only", "Reviewed CSS",
            "--save", expected=3,
        )
        self.assertEqual(first["criteria"][0]["source"], "reported")
        self.assertEqual(first["criteria"][0]["status"], "source-only")
        self.assertEqual(first["criteria"][1]["status"], "not-run")
        second = self.cli(
            "verify", "--record", "render", "passed", "Viewport noted",
            "--record", "interaction", "passed", "Menu opened and closed",
            "--record", "accessibility", "passed", "Keyboard focus restored",
            "--save",
        )
        self.assertNotEqual(first["report"], second["report"])

    def test_invalid_config_cannot_trigger_check(self):
        self.cli("init")
        self.write_config(checks={"escape": {"argv": [sys.executable], "cwd": "../other"}})
        error = self.cli("verify", "--run", "escape", expected=2)
        self.assertIn("project-relative", error)

    def test_invalid_encoding_is_a_configuration_error(self):
        self.cli("init")
        self.config.write_bytes(b'\xff\xfeinvalid')
        error = self.cli("verify", expected=2)
        self.assertIn("invalid UTF-8 JSON", error)
        self.assertNotIn("Traceback", error)

    def test_reports_capture_revision_and_dirty_state(self):
        self.cli("init")
        self.assertEqual(self.cli("verify", expected=3)["source_state"]["status"], "unavailable")
        def git(*args):
            return subprocess.run(["git", "-C", str(self.root), *args],
                                  check=True, capture_output=True, text=True)
        git("init")
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-m", "Fixture")
        expected = git("rev-parse", "HEAD").stdout.strip()
        self.cli("route", "Fix the mobile menu", "--save")
        clean = self.cli("verify", "--save", expected=3)["source_state"]
        self.assertEqual(clean, {"status": "observed", "commit": expected, "dirty": False})
        (self.root / "index.html").write_text("changed", encoding="utf-8")
        self.assertTrue(self.cli("verify", expected=3)["source_state"]["dirty"])

    def test_media_plan_records_blocked_generation_without_success_claim(self):
        self.cli("init")
        plan = self.cli("route", "Tạo video logo outro cho website", "--save")
        self.assertEqual(plan["deliverable"], "media-asset")
        report = self.cli("verify", "--record", "media", "blocked",
                          "No video generation tool configured; no clip produced", "--save", expected=3)
        criteria = {item["id"]: item for item in report["criteria"]}
        self.assertEqual(criteria["media"]["status"], "blocked")
        self.assertEqual(criteria["media"]["source"], "reported")
        self.assertEqual(criteria["brand"]["status"], "not-run")

    def test_commands_and_observations_require_matching_names(self):
        self.cli("init")
        self.assertIn("unknown check", self.cli("verify", "--run", "missing", expected=2))
        self.assertIn("missing from the saved route", self.cli(
            "verify", "--record", "render", "passed", "A screenshot exists", expected=2,
        ))

    def test_no_files_for_read_only_route(self):
        output = self.cli("route", "Design a landing page")
        self.assertEqual(output["surfaces"], ["marketing"])
        self.assertEqual(list(self.root.iterdir()), [])

    def test_design_catalog_filters_and_validates_its_bundled_examples(self):
        examples = self.cli("catalog")["examples"]
        self.assertEqual(len({item["id"] for item in examples}), len(examples))
        self.assertEqual({item["surface"] for item in examples}, {
            "marketing", "product-ui", "reading", "data-ui", "native-mobile", "immersive",
        })
        for item in examples:
            self.assertEqual(len(item["text_contrast"]), 5)
            self.assertTrue(all(pair["meets_4_5"] for pair in item["text_contrast"]), item["id"])
            self.assertEqual(set(item["typography"].values()), set(item["font_sources"]))
        marketing = self.cli("catalog", "--surface", "marketing")["examples"]
        self.assertGreater(len(marketing), 1)
        self.assertEqual(marketing, [item for item in examples if item["surface"] == "marketing"])
        self.assertEqual(list(self.root.iterdir()), [])

    def test_preview_contains_selected_examples_and_never_overwrites(self):
        target = self.root / "compare.html"
        self.cli("catalog", "--surface", "marketing", "--preview", str(target))
        content = target.read_text(encoding="utf-8")
        expected = self.cli("catalog", "--surface", "marketing")["examples"]
        self.assertEqual(content.count("<article "), len(expected))
        self.assertIn('data-id="destination-guide"', content)
        self.assertIn("#843A25", content)
        self.assertIn("Xem độ tương phản", content)
        self.cli("catalog", "--preview", str(target), expected=2)
        self.assertEqual(target.read_text(encoding="utf-8"), content)

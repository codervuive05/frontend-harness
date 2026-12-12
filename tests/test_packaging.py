from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile


class SkillArchiveTests(unittest.TestCase):
    def test_standalone_archive_matches_skill_source(self):
        root = Path(__file__).resolve().parents[1]
        source = root / "skills" / "frontend-harness"
        expected = {
            path.relative_to(source.parent).as_posix(): path.read_bytes()
            for path in source.rglob("*")
            if path.is_file() and path.suffix in {".md", ".json"}
        }
        with TemporaryDirectory() as temporary:
            target = Path(temporary) / "first.zip"
            other = Path(temporary) / "second.zip"
            for output in (target, other):
                subprocess.run(
                    [sys.executable, str(root / "scripts" / "build_skill_zip.py"), "--output", str(output)],
                    capture_output=True, check=True, timeout=20,
                )
            with ZipFile(target) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(set(archive.namelist()), set(expected))
                for name, content in expected.items():
                    self.assertEqual(archive.read(name), content)
            self.assertEqual(target.read_bytes(), other.read_bytes())

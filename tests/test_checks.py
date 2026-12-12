from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from frontend_harness.checks import windows_node_command


class CheckCommandTests(unittest.TestCase):
    def test_npm_and_npx_cmd_shims_use_node_cli(self):
        with TemporaryDirectory() as temporary:
            prefix = Path(temporary)
            node = prefix / "node.exe"
            scripts = prefix / "node_modules" / "npm" / "bin"
            scripts.mkdir(parents=True)
            for command in ("npm", "npx"):
                with self.subTest(command=command):
                    script = scripts / f"{command}-cli.js"
                    script.touch()
                    shim = prefix / f"{command}.CMD"
                    with patch("frontend_harness.checks.shutil.which", side_effect=[str(shim), str(node)]):
                        self.assertEqual(
                            windows_node_command([command, "run", "example"]),
                            [str(node), str(script), "run", "example"],
                        )

    def test_native_executables_keep_the_original_argv(self):
        with patch("frontend_harness.checks.shutil.which", return_value="npm.exe"):
            command = ["npm", "--version"]
            self.assertEqual(windows_node_command(command), command)

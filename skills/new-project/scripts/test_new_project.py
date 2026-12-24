import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parent
SCRIPT = SCRIPTS / "new_project.py"
GUARD = SCRIPTS.parent / "hooks" / "guard_manifest.py"
STACKS = json.loads((SCRIPTS / "stacks.json").read_text(encoding="utf-8"))


class Workspace(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.bin = self.root / "bin"
        self.bin.mkdir()

    def fake(self, name, body):
        program = self.bin / name
        program.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
        program.chmod(0o755)

    def project(self, *arguments):
        # Only the fake tools are on PATH, so nothing is downloaded.
        env = dict(os.environ, PATH=f"{self.bin}:/usr/bin:/bin")
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *arguments], cwd=self.root, env=env,
                              capture_output=True, text=True)


class CreateTest(Workspace):
    def fake_mise(self):
        self.fake("mise", 'if [ "$1" = exec ]; then while [ "$1" != -- ]; do shift; done; shift; exec "$@"; fi')

    def test_every_stack_is_complete(self):
        for name, stack in STACKS.items():
            for key in ("title", "docs", "tools", "command", "defaults", "expect", "checks"):
                self.assertIn(key, stack, name)
            self.assertTrue(stack["docs"].startswith("https://"), name)

    def test_create_then_verify(self):
        self.fake_mise()
        self.fake("cargo", 'if [ "$1" = new ]; then mkdir -p "$2/src"; touch "$2/Cargo.toml"; fi')
        created = self.project("create", "rust", "demo")
        self.assertEqual(created.returncode, 0, created.stderr)
        self.assertEqual(json.loads((self.root / "demo/.scaffold").read_text())["stack"], "rust")
        verified = self.project("verify", "demo")
        self.assertEqual(verified.returncode, 0, verified.stderr)
        self.assertIn("3 check(s) passed", verified.stdout)

    def test_failed_cli_is_reported(self):
        self.fake_mise()
        self.fake("cargo", "exit 7")
        result = self.project("create", "rust", "demo")
        self.assertEqual(result.returncode, 1)
        self.assertIn("exit code 7", result.stderr)
        self.assertFalse((self.root / "demo").exists())

    def test_cli_that_creates_nothing_is_a_failure(self):
        self.fake_mise()
        self.fake("cargo", "exit 0")
        result = self.project("create", "rust", "demo")
        self.assertEqual(result.returncode, 1)
        self.assertIn("without creating", result.stderr)

    def test_existing_files_are_kept(self):
        (self.root / "demo").mkdir()
        (self.root / "demo/notes.txt").write_text("keep")
        result = self.project("create", "rust", "demo")
        self.assertEqual(result.returncode, 2)
        self.assertEqual((self.root / "demo/notes.txt").read_text(), "keep")

    def test_required_option_and_name(self):
        self.assertEqual(self.project("plan", "flutter", "my_app").returncode, 2)
        self.assertEqual(self.project("plan", "flutter", "my-app", "--", "--org", "br.com.example").returncode, 2)
        self.assertEqual(self.project("plan", "flutter", "my_app", "--", "--org", "br.com.example").returncode, 0)
        self.assertEqual(self.project("plan", "go", "api").returncode, 2)

    def test_failed_check_fails_verify(self):
        self.fake_mise()
        self.fake("cargo", 'if [ "$1" = new ]; then mkdir -p "$2/src"; touch "$2/Cargo.toml"; '
                           'elif [ "$1" = test ]; then exit 3; fi')
        self.assertEqual(self.project("create", "rust", "demo").returncode, 0)
        self.assertEqual(self.project("verify", "demo").returncode, 1)


class GuardTest(Workspace):
    def setUp(self):
        super().setUp()
        self.repo = self.root / "work" / "repo"
        (self.repo / ".git").mkdir(parents=True)

    def guard(self, tool_input, **environment):
        # Point the temporary directory elsewhere: the guard ignores files in it.
        env = dict(os.environ, TMPDIR=str(self.bin), **environment)
        return subprocess.run([sys.executable, "-I", str(GUARD)], env=env, capture_output=True, text=True,
                              input=json.dumps({"cwd": str(self.repo), "tool_input": tool_input})).returncode

    def test_blocks_first_manifest(self):
        for tool_input in (
            {"file_path": str(self.repo / "package.json"), "content": "{}"},
            {"path": "app/pubspec.yaml", "content": ""},
            {"command": "cat > package.json <<'EOF'\n{}\nEOF"},
            {"command": "mkdir -p api && cd api && echo 'module x' > go.mod"},
            {"command": "echo x | tee Cargo.toml"},
            {"command": "echo x > go.mod", "workdir": str(self.repo / "api")},
            {"command": "*** Begin Patch\n*** Add File: web/package.json\n+{}\n*** End Patch"},
        ):
            with self.subTest(tool_input):
                self.assertEqual(self.guard(tool_input), 2)

    def test_allows_ordinary_work(self):
        (self.repo / "Cargo.toml").touch()
        for tool_input in (
            {"file_path": str(self.repo / "Cargo.toml"), "content": "x"},
            {"file_path": str(self.repo / "crates/core/Cargo.toml"), "content": "x"},
            {"file_path": str(self.repo / "tests/fixtures/package.json"), "content": "{}"},
            {"file_path": str(self.repo / "src/main.rs"), "content": "x"},
            {"file_path": str(self.bin / "package.json"), "content": "{}"},
            {"path": "package.json"},
            {"command": "go mod init example.com/x"},
            {"command": "cat package.json > /dev/null"},
            {"command": "echo x > package.json.bak"},
        ):
            with self.subTest(tool_input):
                self.assertEqual(self.guard(tool_input), 0)

    def test_new_app_of_another_stack_is_still_blocked(self):
        (self.repo / "package.json").touch()
        self.assertEqual(self.guard({"path": "mobile/pubspec.yaml", "content": ""}), 2)

    def test_off_switch(self):
        self.assertEqual(self.guard({"path": "package.json", "content": "{}"}, NEW_PROJECT_GUARD="off"), 0)


if __name__ == "__main__":
    unittest.main()

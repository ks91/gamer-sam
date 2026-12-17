"""Opt-in integration test: LOGLM_TEST_EXECUTABLE=/absolute/path/to/loglm."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOGLM = os.environ.get("LOGLM_TEST_EXECUTABLE")


@unittest.skipUnless(LOGLM, "Set LOGLM_TEST_EXECUTABLE to test local loglm integration")
class LoglmTests(unittest.TestCase):
    def test_install_preserves_rules_and_registers_version(self):
        env = dict(os.environ, LOGLM_AGENT_INSTALL_NO_LAUNCH="1")
        with tempfile.TemporaryDirectory(prefix="gamer-sam-install-") as directory:
            for agent, filename in (("codex", "AGENTS.md"), ("claude", "CLAUDE.md")):
                with self.subTest(agent=agent):
                    target = Path(directory) / agent
                    target.mkdir()
                    original = "# Existing project rules\nKeep this content.\n"
                    (target / filename).write_text(original, encoding="utf-8")
                    result = subprocess.run(
                        ["bash", LOGLM, "agent", "install", str(ROOT), "--agent", agent],
                        cwd=target, env=env, input="y\n", text=True,
                        capture_output=True, timeout=30,
                    )
                    self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                    installed = (target / "GAMER-SAM.md").read_bytes()
                    provenance, body = installed.split(b"\n", 1)
                    self.assertTrue(provenance.startswith(b"<!-- source: local:"))
                    self.assertEqual((ROOT / "AGENT_INSTALL.md").read_bytes(), body)
                    instructions = (target / filename).read_text(encoding="utf-8")
                    self.assertIn(original, instructions)
                    self.assertIn("GAMER-SAM.md", instructions)
                    result = subprocess.run(
                        ["bash", LOGLM, "agent", "list", "--agent", agent, "--verbose"],
                        cwd=target, env=env, text=True, capture_output=True, timeout=30,
                    )
                    self.assertEqual(0, result.returncode, result.stderr)
                    version = (ROOT / "AGENT_INSTALL.md").read_text().split("prompt-agent-version: ")[1].split()[0]
                    self.assertIn(version, result.stdout)


if __name__ == "__main__":
    unittest.main()

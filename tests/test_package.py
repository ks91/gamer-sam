"""Distribution contract checks, not an evaluation of LLM behavior."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def package_errors(raw):
    errors = []
    if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
        errors.append("encoding")
    text = raw.decode("utf-8")
    headings = re.findall(r"^#{1,6} .+$", text, re.M)
    if not headings or headings[0] != "## Non-Negotiable Rules":
        errors.append("first section")
    if not re.search(r"<!-- prompt-agent-version: \d+\.\d+\.\d+(?:-[\w.]+)? -->", text):
        errors.append("version")
    if re.search(r"<!-- loglm:(?:begin|end)", text):
        errors.append("managed marker collision")
    for heading in ("Role and Attitudes", "Design Mode", "Implementation Mode",
                    "NPCs", "Release Gate", "PQC Policy", "Requirements",
                    "Preflight", "Session State"):
        if f"## {heading}\n" not in text:
            errors.append(heading)
    # loglm copies only the prompt; local Markdown links would break at destination.
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if not target.startswith(("https://", "http://", "#")):
            errors.append("external file dependency")
    return errors


class PackageTests(unittest.TestCase):
    def test_install_source(self):
        self.assertEqual([], package_errors((ROOT / "AGENT_INSTALL.md").read_bytes()))

    def test_single_shared_source(self):
        self.assertEqual(["AGENT_INSTALL.md"], sorted(p.name for p in ROOT.glob("AGENT_INSTALL*.md")))
        self.assertFalse(list(ROOT.glob("*-instructions.txt")))

    def test_readme_version(self):
        prompt = (ROOT / "AGENT_INSTALL.md").read_text()
        version = re.search(r"prompt-agent-version: ([^ ]+)", prompt).group(1)
        self.assertIn(f"`{version}`", (ROOT / "README.md").read_text())

    def test_checker_rejects_packaging_mutations(self):
        original = (ROOT / "AGENT_INSTALL.md").read_bytes()
        mutations = {
            "BOM": b"\xef\xbb\xbf" + original,
            "CRLF": original.replace(b"\n", b"\r\n"),
            "version": original.replace(b"prompt-agent-version:", b"sam-version:"),
            "first heading": b"# Wrong first section\n" + original,
            "marker": original + b"\n<!-- loglm:begin accidental -->\n",
            "missing gate": original.replace(b"## Release Gate\n", b"## Removed\n"),
            "local dependency": original + b"\n[required](missing.md)\n",
        }
        for name, mutant in mutations.items():
            with self.subTest(mutation=name):
                self.assertNotEqual(original, mutant)
                self.assertTrue(package_errors(mutant))


if __name__ == "__main__":
    unittest.main()

"""Static text checks. Never install or execute skills."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "archicad-multiconn": ("omnibridge-mcp", "ebebd21ac97abde2ed42d90e257c49de2cfaf296"),
    "revit-dynamo": ("archi-studio", "3a9b421d5ade830b9e73756ad949a6fbf1995501"),
}


class AecSkillRoutes(unittest.TestCase):
    def test_canonical_names_and_pinned_links(self):
        for name, (repo, pin) in PINS.items():
            path = ROOT / name / "SKILL.md"
            source = path.read_text("utf-8")
            self.assertRegex(source, rf"\A---\nname: {re.escape(name)}\ndescription: [^\n]+\n---\n")
            self.assertIn(f"https://github.com/lwoityczka-ops/{repo}/commit/{pin}", source)
            self.assertEqual([p.name for p in path.parent.iterdir()], ["SKILL.md"])
            self.assertIn("5271027bc3f7a99b0a3cfc90873ff7f1cf9af0a1/ai-learning-loop/CONSTITUTION.md", source)

    def test_approval_and_evidence_boundaries(self):
        for name in PINS:
            source = (ROOT / name / "SKILL.md").read_text("utf-8")
            for phrase in ("R0", "Spec Kit", "AI Learning Loop", "NOT TESTED", "separate approval",
                           "no automatic merge", "no installation", "independent"):
                self.assertIn(phrase.lower(), source.lower())
            self.assertNotRegex(source, r"(?im)^\s*(?:pip install|uv add|npm install|dotnet restore|git clone|curl|wget)\b")

    def test_upstream_and_version_notes(self):
        archicad = (ROOT / "archicad-multiconn/SKILL.md").read_text()
        self.assertIn("8d676841d8f344e6d352f548e18edc9a955cecd5", archicad)
        self.assertIn("c5e57ca7e382254f31f0c9e2b7b8acd8b87240b3", archicad)
        self.assertIn("abcc559a557cd1a05d28ce8cbe82d429d19f65c2", archicad)
        self.assertIn("aaffb4ee1cde19c92e3e7c6cf1279b8ceb50bf39", archicad)
        dynamo = (ROOT / "revit-dynamo/SKILL.md").read_text()
        for phrase in ("net8.0-windows", "net10.0-windows", "DynamoMCP", "NOT TESTED"):
            self.assertIn(phrase, dynamo)


if __name__ == "__main__":
    unittest.main()

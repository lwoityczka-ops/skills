import importlib.util
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "scripts" / "check-production-evidence.py"
spec = importlib.util.spec_from_file_location("gate", path)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

def fixture():
    return {"project": "synthetic", "revision": "fixture", "environment": "isolated",
            "reviewer": "example only", "controls": [
        {"id": i, "status": "PASS", "critical": True, "owner": "fictional",
         "evidence": "synthetic reference", "next_action": "retain"}
        for i in sorted(gate.REQUIRED)]}

class EvidenceTests(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(gate.check(fixture()), [])

    def test_missing_and_duplicate(self):
        r = fixture()
        r["controls"][-1] = r["controls"][0].copy()
        self.assertTrue(gate.check(r))

    def test_critical_failure_and_not_tested(self):
        for status in ("FAIL", "NOT TESTED"):
            r = fixture()
            r["controls"][0]["status"] = status
            self.assertTrue(any("critical control" in x for x in gate.check(r)))

    def test_na_requires_rationale_and_not_critical(self):
        r = fixture()
        row = r["controls"][0]
        row["status"] = "N/A"
        self.assertTrue(gate.check(r))
        row["critical"] = False
        row["rationale"] = "No corresponding service in isolated fixture"
        self.assertFalse(gate.check(r))

    def test_pass_without_evidence(self):
        r = fixture()
        r["controls"][0]["evidence"] = ""
        self.assertTrue(gate.check(r))

    def test_malformed(self):
        self.assertTrue(gate.check([]))
        r = fixture()
        r["controls"][0]["critical"] = "true"
        self.assertTrue(gate.check(r))

if __name__ == "__main__":
    unittest.main()

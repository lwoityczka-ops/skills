import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install-learning-loop.py"

class InstallerTests(unittest.TestCase):
    def run_installer(self, dest, flag):
        return subprocess.run([sys.executable, str(SCRIPT), flag, "--dest", str(dest)], capture_output=True, text=True)

    def test_install_verify_idempotence_and_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            self.assertNotEqual(self.run_installer(dest, "--verify-installed").returncode, 0)
            self.assertFalse(dest.exists())
            self.assertEqual(self.run_installer(dest, "--install").returncode, 0)
            self.assertEqual(self.run_installer(dest, "--verify-installed").returncode, 0)
            self.assertEqual(self.run_installer(dest, "--install").returncode, 0)
            skill = dest / "ai-learning-loop" / "SKILL.md"
            skill.write_text("custom content", encoding="utf-8")
            self.assertNotEqual(self.run_installer(dest, "--install").returncode, 0)
            self.assertNotEqual(self.run_installer(dest, "--verify-installed").returncode, 0)
            self.assertEqual(skill.read_text(encoding="utf-8"), "custom content")

    def test_refuse_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            dest.mkdir()
            other = Path(tmp) / "other"
            other.mkdir()
            (dest / "ai-learning-loop").symlink_to(other, target_is_directory=True)
            self.assertNotEqual(self.run_installer(dest, "--install").returncode, 0)
            self.assertEqual(list(other.iterdir()), [])

if __name__ == "__main__":
    unittest.main()

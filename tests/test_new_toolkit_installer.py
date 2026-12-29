import importlib.util
import tempfile
import unittest
from pathlib import Path

script = Path(__file__).resolve().parents[1] / "scripts/install-new-toolkit-skills.py"
spec = importlib.util.spec_from_file_location("installer", script)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class InstallerTests(unittest.TestCase):
    def test_pinned_install_no_overwrite_and_idempotence(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            cache, dest = root/"cache", root/"dest"
            cache.mkdir()
            data = b"---\nname: sample\ndescription: Sample\n---\n"
            sha = m.blob_hash(data)
            (cache/sha).write_bytes(data)
            skill = {"name":"sample", "repo":"a/b", "revision":"a"*40, "files":[{"path":"skills/sample/SKILL.md", "target":"SKILL.md", "sha":sha, "mode":"100644"}]}
            m.install([skill], dest, cache)
            self.assertTrue(m.verify(dest/"sample", skill))
            m.install([skill], dest, cache)
            (dest/"sample/SKILL.md").write_text("custom")
            with self.assertRaises(ValueError):
                m.install([skill], dest, cache)
            self.assertEqual((dest/"sample/SKILL.md").read_text(), "custom")
    def test_corrupted_source_not_activated(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            cache, dest = root/"cache", root/"dest"
            cache.mkdir()
            sha = m.blob_hash(b"expected")
            (cache/sha).write_bytes(b"corrupt")
            s = {"name":"sample","files":[{"target":"SKILL.md","sha":sha,"mode":"100644"}]}
            with self.assertRaises(ValueError):
                m.install([s], dest, cache)
            self.assertFalse((dest/"sample").exists())
    def test_path_traversal_rejected(self):
        for path in ("../escape", "/absolute", "a/../b", ".git/config", "a\\b"):
            with self.assertRaises(ValueError):
                m.safe_path(path)
    def test_real_manifest_unique_complete(self):
        skills = m.load_manifest(m.DEFAULT_MANIFEST)
        self.assertEqual(len(skills), 18)
        self.assertTrue(all(any(f["target"]=="SKILL.md" for f in s["files"]) for s in skills))

if __name__ == "__main__":
    unittest.main()

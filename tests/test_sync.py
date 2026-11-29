import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("manage", Path(__file__).parents[1] / "scripts/manage.py")
manage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manage)


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.source = Path(self.temp.name) / "source"
        self.entries = []
        for name in ("one", "two"):
            relative = f"skills/quality/{name}"
            target = self.root / relative
            source = self.source / name
            target.mkdir(parents=True)
            source.mkdir(parents=True)
            for folder in (target, source):
                (folder / "SKILL.md").write_text("original\n")
            self.entries.append({"name": name, "category": "quality", "path": relative,
                                 "sourceFolder": name, "files": ["SKILL.md"]})
        (self.root / "catalog.json").write_text(json.dumps({"schemaVersion": 1, "skills": self.entries}))

    def target(self, name="one"):
        return self.root / f"skills/quality/{name}/SKILL.md"

    def test_compare_is_read_only_and_write_preserves_source(self):
        source = self.source / "one/SKILL.md"
        source.write_text("changed\n")
        self.assertEqual(manage.sync(self.root, self.source), 1)
        self.assertEqual(self.target().read_text(), "original\n")
        self.assertEqual(manage.sync(self.root, self.source, True), 0)
        self.assertEqual(self.target().read_bytes(), source.read_bytes())
        self.assertEqual(source.read_text(), "changed\n")
        self.assertEqual(manage.sync(self.root, self.source), 0)

    def test_unknown_files_block_before_any_write(self):
        (self.source / "one/SKILL.md").write_text("changed\n")
        (self.source / "two/.env").write_text("PRIVATE=yes\n")
        with self.assertRaises(ValueError):
            manage.sync(self.root, self.source, True)
        self.assertEqual(self.target().read_text(), "original\n")

    def test_symlink_is_rejected(self):
        path = self.source / "two/SKILL.md"
        path.unlink()
        path.symlink_to(self.source / "one/SKILL.md")
        with self.assertRaises(ValueError):
            manage.sync(self.root, self.source, True)

    def test_secret_is_rejected_without_partial_update(self):
        (self.source / "one/SKILL.md").write_text("changed\n")
        (self.source / "two/SKILL.md").write_text("ghp_" + "a" * 30)
        with self.assertRaises(ValueError):
            manage.sync(self.root, self.source, True)
        self.assertEqual(self.target().read_text(), "original\n")

    def test_catalog_cannot_escape_source_root(self):
        self.entries[0]["sourceFolder"] = "../outside"
        (self.root / "catalog.json").write_text(json.dumps({"schemaVersion": 1, "skills": self.entries}))
        with self.assertRaises(ValueError):
            manage.sync(self.root, self.source, True)

    def test_symlink_in_destination_parent_is_rejected(self):
        category = self.root / "skills/quality"
        moved = self.root / "outside"
        category.rename(moved)
        category.symlink_to(moved, target_is_directory=True)
        (self.source / "one/SKILL.md").write_text("changed\n")
        with self.assertRaises(ValueError):
            manage.sync(self.root, self.source, True)
        self.assertEqual((moved / "one/SKILL.md").read_text(), "original\n")


if __name__ == "__main__":
    unittest.main()

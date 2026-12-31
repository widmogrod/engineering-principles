import io
import re
import shutil
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

import catalog


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.log = io.StringIO()
        self.enterContext(redirect_stdout(self.log))
        self.records = catalog.load()

    def test_round_trip(self):
        self.assertFalse(catalog.sync(self.records, root=self.root))
        self.assertTrue(catalog.sync(self.records, True, self.root))
        self.assertTrue(catalog.sync(self.records, root=self.root))
        refs = self.root / catalog.SKILL / "references"
        next(refs.glob("*.md")).write_text("stale")
        self.assertFalse(catalog.sync(self.records, root=self.root))
        self.assertTrue(catalog.sync(self.records, True, self.root))
        (refs / "old.md").touch()
        self.assertFalse(catalog.sync(self.records, root=self.root))

    def test_broken_link(self):
        target = self.root / "principles"
        shutil.copytree(catalog.ROOT / "principles", target)
        (target / "verify-output.toml").unlink()
        with self.assertRaisesRegex(ValueError, "invalid principle"):
            catalog.load(self.root)

    def test_imports(self):
        service = self.root / "feature/services/sub/worker.py"
        service.parent.mkdir(parents=True)
        service.write_text("from fastapi.routing import APIRouter\nimport os, starlette as s\n")
        self.assertFalse(catalog.lint(self.records, self.root))
        self.assertIn("worker.py:1 [transport-boundary] imports fastapi.routing", self.log.getvalue())
        self.assertIn("worker.py:2 [transport-boundary] imports starlette", self.log.getvalue())
        service.write_text("# import fastapi\nimport fastapi_tools\nfrom .fastapi import local\n")
        (self.root / "router.py").write_text("import fastapi")
        self.assertTrue(catalog.lint(self.records, self.root))

    def test_empty_scope(self):
        with self.assertRaisesRegex(ValueError, "No matching"):
            catalog.lint(self.records, self.root)

    def test_experiments_are_opt_in(self):
        default = catalog.selected(self.records, False)
        all_entries = catalog.selected(self.records, True)
        self.assertIn("cqrs", default)
        self.assertNotIn("policy-placement", default)
        self.assertNotIn("runtime-recovery", default)
        self.assertEqual(self.records, all_entries)
        self.assertTrue(any(k.startswith("correlated-await/") for k in catalog.cases(default)))

    def test_skill_links_resolve(self):
        skill = catalog.ROOT / catalog.SKILL
        for path in skill.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+\.md)\)", path.read_text()):
                self.assertTrue((path.parent / target).is_file(), f"{path} links to {target}")

    def test_scoring(self):
        dataset = catalog.cases(self.records)
        self.assertEqual(len(dataset), 2 * len(self.records))
        answers = {k: v[2] for k, v in dataset.items()}
        self.assertTrue(catalog.score(dataset, answers))
        self.assertFalse(catalog.score(dataset, dict.fromkeys(answers, "pass")))
        missing = next(iter(answers))
        answers["unknown"] = answers.pop(missing)
        with self.assertRaises(ValueError) as error:
            catalog.score(dataset, answers)
        self.assertEqual(str(error.exception),
                         f"Missing case IDs: {missing}\nUnexpected case IDs: unknown")


if __name__ == "__main__":
    unittest.main()

import tempfile
import unittest
from pathlib import Path

from validate_skills import validate


class CatalogTest(unittest.TestCase):
    def test_regressions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "skills/example"
            folder.mkdir(parents=True)
            readme = root / "README.md"
            readme.write_text("[example](skills/example/SKILL.md)")
            doc = folder / "SKILL.md"
            good = "---\nname: example\ndescription: Sample\nmetadata:\n  version: 1.0.0\n---\n" + "Instruction. " * 10
            doc.write_text(good)
            self.assertEqual(validate(root), [])
            for bad in (good.replace("example", "other"), good.replace("Sample", "[]"),
                        good.replace("metadata:", "other:"), good.replace("Sample", "["),
                        good + "references/missing.md", good[:good.index("Instruction")]):
                with self.subTest(document=bad):
                    doc.write_text(bad)
                    self.assertTrue(validate(root))
            doc.write_text(good)
            readme.write_text("")
            self.assertTrue(validate(root))
            doc.unlink()
            folder.rmdir()
            self.assertTrue(validate(root))

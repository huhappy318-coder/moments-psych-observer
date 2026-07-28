import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.package_skill import build_package


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "dist" / "moments-psych-observer.skill"


class PackageTest(unittest.TestCase):
    def test_packager_includes_every_skill_file(self):
        with TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "observer.skill"
            build_package(ROOT / "moments-psych-observer", output)
            with zipfile.ZipFile(output) as archive:
                self.assertIn("moments-psych-observer/SKILL.md", archive.namelist())
                self.assertIn("moments-psych-observer/references/theory.md", archive.namelist())

    def test_package_contains_the_committed_skill_safety_contract(self):
        with zipfile.ZipFile(PACKAGE) as archive:
            names = set(archive.namelist())
            expected = {
                "moments-psych-observer/SKILL.md",
                "moments-psych-observer/agents/openai.yaml",
                "moments-psych-observer/references/evidence-and-safety.md",
            }
            self.assertTrue(expected.issubset(names))
            self.assertEqual(
                archive.read("moments-psych-observer/SKILL.md"),
                (ROOT / "moments-psych-observer" / "SKILL.md").read_bytes(),
            )


if __name__ == "__main__":
    unittest.main()

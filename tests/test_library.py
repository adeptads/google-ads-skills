from io import BytesIO
from pathlib import Path
import re
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class LibraryTest(unittest.TestCase):
    def test_routing(self):
        for skill in SKILLS.iterdir():
            with self.subTest(skill=skill.name):
                text = (skill / "SKILL.md").read_text()
                self.assertTrue(text.startswith("---\nname: " + skill.name + "\n"))
                self.assertRegex(text, r"\ndescription: .{40,}\n---\n")
                self.assertIn(
                    f"skills/{skill.name}/SKILL.md", (ROOT / "CATALOG.md").read_text()
                )

    def test_relative_links(self):
        pages = [
            p
            for p in ROOT.rglob("*.md")
            if not any(s.startswith(".") for s in p.relative_to(ROOT).parts)
        ]
        for doc in pages:
            for ref in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                if ref.startswith(("https://", "#")):
                    continue
                with self.subTest(page=doc.name, link=ref):
                    path = (doc.parent / ref.split("#")[0]).resolve()
                    self.assertIn(ROOT, path.parents)
                    self.assertTrue(path.exists(), str(path))

    def test_individual_archives(self):
        downloads = ROOT / "downloads"
        with ZipFile(downloads / "all-skills.zip") as full, ZipFile(
            downloads / "individual-skills.zip"
        ) as singles:
            self.assertEqual(
                set(singles.namelist()), {p.name + ".zip" for p in SKILLS.iterdir()}
            )
            unpacked = set()
            for filename in singles.namelist():
                name = Path(filename).stem
                with ZipFile(BytesIO(singles.read(filename))) as bundle:
                    self.assertIn(name + "/SKILL.md", bundle.namelist())
                    for path in bundle.namelist():
                        self.assertTrue(path.startswith(name + "/"))
                        self.assertNotIn("..", Path(path).parts)
                        self.assertEqual(
                            bundle.read(path), (SKILLS / path).read_bytes()
                        )
                        self.assertEqual(full.read(path), bundle.read(path))
                        unpacked.add(path)
            self.assertEqual(unpacked, set(full.namelist()))

    def test_topic_packs(self):
        downloads = ROOT / "downloads"
        paths = set()
        for archive in downloads.glob("*.zip"):
            if archive.name in {"all-skills.zip", "individual-skills.zip"}:
                continue
            with ZipFile(archive) as pack:
                self.assertIsNone(pack.testzip())
                self.assertFalse(paths.intersection(pack.namelist()))
                paths.update(pack.namelist())
        with ZipFile(downloads / "all-skills.zip") as full:
            self.assertEqual(set(full.namelist()), paths)

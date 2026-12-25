import io
import runpy
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills" / "google-ads-ad-copy"
checker = runpy.run_path(str(SKILL / "scripts" / "check.py"))
check = checker["check"]
sample = (SKILL / "examples" / "ads.csv").read_text(encoding="utf-8-sig")


class CreativeTests(unittest.TestCase):
    def test_sample_asset_counts(self):
        report = check(io.StringIO(sample))
        self.assertEqual(report["issues"], [])
        self.assertEqual([row["units"] for row in report["fields"]], [21, 21, 26, 75, 71])

    def test_width_and_unicode(self):
        self.assertEqual(checker["units"]("Cafe\u0301"), 4)
        self.assertEqual(checker["units"]("東京 ABC"), 8)
        report = check(io.StringIO(sample + "leaks,path," + "花" * 8 + "\n"))
        self.assertEqual(len(report["issues"]), 1)
        self.assertIn("exceeds path limit by 1", report["issues"][0])

    def test_grouping_and_duplicates(self):
        draft = sample + "new,headline,Leak Repair in Austin\nleaks,headline,LEAK REPAIR IN AUSTIN\n"
        issues = check(io.StringIO(draft))["issues"]
        self.assertEqual(len(issues), 3)
        self.assertEqual(sum("duplicate" in msg for msg in issues), 1)
        self.assertEqual(sum(msg.startswith("new:") for msg in issues), 2)

    def test_reject_incomplete_or_unknown_input(self):
        for text in ("", "ad_id,asset,text\n", sample + "x,headline\n", sample + "x,banner,y\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                check(io.StringIO(text))

    def test_maximum_headlines(self):
        draft = sample + "".join(f"leaks,headline,Option {n}\n" for n in range(12))
        self.assertFalse(check(io.StringIO(draft))["issues"])
        self.assertTrue(check(io.StringIO(draft + "leaks,headline,One more\n"))["issues"])

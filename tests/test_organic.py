import io
import runpy
import unittest
from decimal import Decimal
from pathlib import Path

BASE = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "marketing-search-console-opportunities"
)
tool = runpy.run_path(str(BASE / "scripts" / "prioritize.py"))
read_rows, prioritize = tool["read_rows"], tool["prioritize"]
HEADER = "Top queries,Clicks,Impressions,CTR,Position\n"


class OrganicTests(unittest.TestCase):
    def test_examples(self):
        rows = prioritize(
            *(
                tool["load"](BASE / "examples" / f"{name}.csv")
                for name in ["current", "previous"]
            )
        )
        self.assertEqual(len(rows), 7)
        self.assertEqual(rows[0]["action"], "investigate-loss")
        self.assertEqual(rows[0]["click_delta"], -7)
        self.assertEqual(rows[0]["position_delta"], 7)
        self.assertEqual(rows[1]["action"], "review-snippet")
        overlap = [r for r in rows if r["multiple_current_pages"]]
        self.assertEqual({r["page"] for r in overlap}, {"/repairs", "/parts"})
        self.assertEqual(rows[-1]["action"], "absent-current")
        self.assertIsNone(rows[-1]["click_delta"])
        self.assertIsNone(rows[-1]["current"])

    def test_ctr_and_thresholds(self):
        raw = HEADER + '"花,配達",1,30,99%,10\nB,0,50,0%,10.1\nC,0,1,0%,1\n'
        rows = prioritize(read_rows(io.StringIO(raw)))
        self.assertEqual(
            [r["action"] for r in rows], ["improve-match", "monitor", "thin-sample"]
        )
        self.assertEqual(rows[1]["current"]["ctr_pct"], Decimal("3.33"))
        self.assertIsNone(rows[1]["multiple_current_pages"])
        self.assertEqual(
            prioritize(read_rows(io.StringIO(raw)), minimum=1)[0]["query"], "C"
        )

    def test_bad_inputs(self):
        for body in (
            "",
            "x,0,0,0%,2",
            "x,2,1,2%,2",
            "x,3,50,6%,NaN",
            "x,0,50,0%,0",
            "x,1,30,4%,4\nX,2,88,1%,3",
        ):
            with self.subTest(body=body), self.assertRaises(ValueError):
                read_rows(io.StringIO(HEADER + body))
        with self.assertRaises(ValueError):
            prioritize(
                read_rows(io.StringIO(HEADER + "A,0,22,0%,3")),
                tool["load"](BASE / "examples/current.csv"),
            )

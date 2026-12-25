import io
import runpy
import unittest
from decimal import Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "google-ads-weekly-report"
lib = runpy.run_path(str(SKILL / "scripts" / "compare.py"))
data = (SKILL / "examples" / "florist.csv").read_text(encoding="utf-8")


class ReportTests(unittest.TestCase):
    def test_sample(self):
        old, new = lib["parse"](io.StringIO(data))
        self.assertEqual(lib["metrics"](old)["Cost per conversion"], 30)
        self.assertEqual(lib["metrics"](new)["Cost per conversion"], 40)
        self.assertEqual(lib["metrics"](new)["Conversions per click (%)"], 4)
        output = lib["compare"](io.StringIO(data))
        self.assertIn("+33.33%", output)
        self.assertIn("-1.00 pp", output)

    def test_zero_and_missing(self):
        for conversions in ("", "0", "0.5"):
            with self.subTest(conversions=conversions):
                _, new = lib["parse"](
                    io.StringIO(data.replace(",15\n", f",{conversions}\n"))
                )
                result = lib["metrics"](new)
                self.assertEqual(
                    result["Conversions"], Decimal(conversions) if conversions else None
                )
                self.assertEqual(
                    result["Cost per conversion"],
                    1200 if conversions == "0.5" else None,
                )
        self.assertEqual(lib["change"]("Clicks", 0, 3), "—")
        _, empty = lib["parse"](
            io.StringIO(data.replace("600,12500,375,15", "0,0,0,0"))
        )
        for name in ("Cost per click", "CTR (%)", "Conversions per click (%)"):
            self.assertIsNone(lib["metrics"](empty)[name])

    def test_noncomparable_inputs(self):
        for old, new in (
            ("EUR", "USD"),
            ("Wedding inquiries", "Calls"),
            ("11-08", "11-09"),
            ("11-08", "11-07"),
            ("600", "NaN"),
            ("400", "1.5"),
            ("375", "-1"),
            ("12000", ""),
        ):
            with self.subTest(old=old, new=new), self.assertRaises(ValueError):
                lib["parse"](io.StringIO(data.replace(old, new, 1)))

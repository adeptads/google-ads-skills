import io
import runpy
import unittest
from decimal import Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "google-ads-budget-pacing"
pace = runpy.run_path(str(SKILL / "scripts" / "pace.py"))["pace"]
sample = (SKILL / "examples" / "budget.csv").read_text(encoding="utf-8")


def calculate(data=sample, **overrides):
    options = dict(
        start="2026-06-01",
        through="2026-06-05",
        end="2026-06-10",
        budget="1000",
        currency="EUR",
        tolerance="5",
    )
    return pace(io.StringIO(data), **{**options, **overrides})


class BudgetTests(unittest.TestCase):
    def test_sample_and_reordered_days(self):
        result = calculate()
        self.assertEqual(result["Actual"], 600)
        self.assertEqual(result["Planned to date"], 500)
        self.assertEqual(result["Gap"], 100)
        self.assertEqual(result["Projected final"], 1200)
        self.assertEqual(result["Daily allowance"], 80)
        self.assertEqual(result["Review"], "Above plan")
        header, *rows = sample.splitlines()
        self.assertEqual(calculate("\n".join([header, *reversed(rows)])), result)

    def test_tolerance_includes_the_boundary(self):
        self.assertEqual(calculate(tolerance="20")["Review"], "Within tolerance")
        self.assertEqual(calculate(tolerance="19.99")["Review"], "Above plan")
        self.assertEqual(calculate(budget="1300")["Review"], "Below plan")

    def test_leap_day_and_explicit_idle_day(self):
        rows = "date,currency,spend\n2024-02-28,EUR,0\n2024-02-29,EUR,100.01\n"
        result = calculate(
            rows, start="2024-02-28", through="2024-02-29", end="2024-03-01"
        )
        self.assertEqual(result["Projected final"], Decimal("150.015"))
        self.assertEqual(result["Daily allowance"], Decimal("899.99"))

    def test_closed_and_exhausted(self):
        for budget in ("600", "590"):
            result = calculate(budget=budget)
            self.assertEqual(result["Remaining funds"], 0)
            self.assertEqual(result["Daily allowance"], 0)
            self.assertEqual(result["Review"], "Budget exhausted")
        closed = calculate(end="2026-06-05", budget="590")
        self.assertEqual(closed["Review"], "Closed")
        self.assertEqual(closed["Gap"], 10)
        self.assertEqual(closed["Projected final"], 600)
        self.assertIsNone(closed["Daily allowance"])

    def test_reject_unreconciled_exports(self):
        for data in (
            sample + "2026-06-01,EUR,1\n",
            sample + "2026-06-06,EUR,1\n",
            sample.replace("EUR", "USD", 1),
            sample.replace("140.00", "-1"),
            sample.replace("140.00", "NaN"),
            sample.replace("140.00", ""),
            sample.replace("140.00", "1,40"),
            sample.replace("2026-06-01", "2026-02-29"),
            sample.replace("spend", "budget"),
            sample[: sample.index("2026-06-04")],
        ):
            with self.subTest(data=data), self.assertRaises(ValueError):
                calculate(data)

    def test_reject_invalid_plan(self):
        for fields in (
            dict(start="2026-06-06"),
            dict(end="2026-06-04"),
            dict(tolerance="101"),
            dict(budget="0"),
            dict(currency="eur"),
        ):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                calculate(**fields)

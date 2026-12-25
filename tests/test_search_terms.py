import io
import runpy
import unittest
from decimal import Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "google-ads-search-terms"
review = runpy.run_path(str(SKILL / "scripts" / "review.py"))["review"]


class SearchTermTests(unittest.TestCase):
    def test_localized_exports(self):
        for locale, currency, scale in [
            ("en", "USD", 1),
            ("fr", "EUR", 1),
            ("es", "EUR", 1),
            ("de", "EUR", 1),
            ("tr", "TRY", 10),
            ("ja", "JPY", 100),
            ("zh-Hans", "CNY", 5),
        ]:
            with self.subTest(locale=locale):
                path = SKILL / "examples" / f"florist-{locale}.csv"
                with path.open(encoding="utf-8-sig", newline="") as stream:
                    items = review(stream, locale, currency, Decimal(10 * scale))
                self.assertEqual(len(items), 4)
                self.assertEqual(sum(i["clicks"] for i in items), 54)
                self.assertEqual(sum(i["cost"] for i in items), 152 * scale)
                (buyer,) = [i for i in items if len(i["placements"]) == 2]
                self.assertEqual(buyer["decision"], "protect")
                self.assertEqual(buyer["conversions"], 3)
                self.assertEqual(
                    sum(i["cost"] for i in items if i["decision"] == "review"),
                    32 * scale,
                )

    def test_grouped_decimals_and_totals(self):
        data = "Search terms report\nSearch term;Clicks;Cost;Conversions\n"
        data += "Studio;5;1.000,10;0\nstudio;2;2,80;0,5\nTotal: Campaign;7;1.002,90;0,5"
        (item,) = review(io.StringIO(data), "de", "EUR", Decimal(5))
        self.assertEqual(item["cost"], Decimal("1002.90"))
        self.assertEqual(item["decision"], "protect")

    def test_reject_bad_data(self):
        for row in ("a,1,5,,USD", "a,2,3,0,CAD", "a,1.2,5,0,USD", "a,1,-2,0,USD"):
            with self.subTest(row=row), self.assertRaises(ValueError):
                review(
                    io.StringIO("Search term,Clicks,Cost,Conversions,Currency\n" + row),
                    "en",
                    "USD",
                    Decimal(1),
                )

    def test_first_column_summary_label(self):
        header = "Status,Search term,Clicks,Cost,Conversions\n"
        rows = "Added,delivery,3,12,1\nTotal: Search terms,,3,12,1\n合計：検索語句\n"
        (query,) = review(io.StringIO(header + rows), "en", "USD", Decimal(10))
        self.assertEqual(query["term"], "delivery")
        self.assertEqual(query["cost"], 12)
        with self.assertRaises(ValueError):
            review(io.StringIO(header + "Added,,3,12,1"), "en", "USD", Decimal(10))

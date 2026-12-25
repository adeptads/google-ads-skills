import csv
import io
import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "google-ads-search-terms"
SCRIPT = SKILL / "scripts" / "review.py"
tool = runpy.run_path(str(SCRIPT))
review = tool["review"]
SAMPLES = {
    "en": ("USD", "10", "152.00", "flower delivery today", "Delivery"),
    "de": ("EUR", "10", "152,00", "Blumen heute liefern lassen", "Lieferung"),
    "es": ("EUR", "10", "152,00", "flores a domicilio hoy", "Envíos"),
    "fr": ("EUR", "10", "152,00", "livraison de fleurs aujourd’hui", "Livraison"),
    "tr": ("TRY", "100", "1.520,00", "bugün çiçek gönder", "Teslimat"),
    "ja": ("JPY", "1000", "15,200", "花 当日配達", "配達"),
    "zh-Hans": ("CNY", "50", "760.00", "今天送花上门", "配送"),
}


def run(path, locale, currency, threshold, *extra):
    options = ["--locale", locale, "--currency", currency, "--threshold", threshold]
    command = [sys.executable, "-X", "utf8", str(SCRIPT), str(path), *options, *extra]
    return subprocess.run(
        command, check=True, capture_output=True, encoding="utf-8"
    ).stdout


def rows(text, locale="en", **options):
    header = "Search term,Clicks,Cost,Conversions,Ad group,Added/Excluded\n"
    return review(io.StringIO(header + text), locale, "USD", Decimal(10), **options)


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


class KeywordStatusTests(unittest.TestCase):
    def test_every_sample_has_one_candidate(self):
        for locale, (currency, threshold, _, term, group) in SAMPLES.items():
            with self.subTest(locale=locale):
                path = SKILL / "examples" / f"florist-{locale}.csv"
                data = json.loads(run(path, locale, currency, threshold, "--json"))
                (idea,) = [q for q in data["queries"] if q["expansion"]]
                self.assertEqual((idea["term"], idea["decision"]), (term, "protect"))
                self.assertEqual((idea["clicks"], idea["conversions"]), (24, "4"))
                self.assertEqual([p["group"] for p in idea["placements"]], [group])
                self.assertEqual(data["totals"]["clicks"], 54)
                self.assertEqual(data["totals"]["conversions"], "7")

    def test_candidate_rules(self):
        for text, status, expansion in [
            ("a,2,3,1,X,None", "NONE", True),
            ("a,2,3,1,X,Added", "ADDED", False),
            ("a,2,3,1,X,Excluded", "EXCLUDED", False),
            ("a,2,3,1,X,Added/Excluded", "ADDED_EXCLUDED", False),
            ("a,2,3,0,X,None", "NONE", False),
            ("a,2,3,1,X,", "UNKNOWN", None),
            ("a,2,3,1,X,--", "UNKNOWN", None),
            ("a,2,3,0,X,", "UNKNOWN", False),
            ("a,2,3,1,X,None\nA,2,3,0,Y,Added", "ADDED", False),
            ("a,2,3,1,X,None\na,2,3,0,Y,Excluded", "EXCLUDED", True),
            ("a,2,3,0,X,None\na,2,3,1,Y,Excluded", "EXCLUDED", False),
            ("a,2,3,1,X,None\na,2,3,0,Y,", "UNKNOWN", None),
        ]:
            with self.subTest(rows=text):
                (item,) = rows(text)
                self.assertEqual((item["status"], item["expansion"]), (status, expansion))
                converted = item["conversions"] > 0
                self.assertEqual(item["decision"], "protect" if converted else "wait")

    def test_localized_added(self):
        for header, word in [
            ("Added/Excluded", "Added"),
            ("Hinzugefügt/Ausgeschlossen", "Hinzugefügt"),
            ("Añadido/Excluido", "Añadida"),
            ("Agregado/Excluido", "Agregada"),
            ("Ajoutée/Exclue", "Ajouté"),
            ("Eklendi / Hariç tutuldu", "Eklendi"),
            ("追加済み／除外済み", "追加済み"),
            ("已添加/已排除", "已添加"),
        ]:
            with self.subTest(header=header):
                text = f"Search term,{header},Clicks,Cost,Conversions\n"
                text += f"a,{word},2,3,1\nb,-?-,2,3,1"
                known, other = review(io.StringIO(text), "en", "USD", Decimal(10))
                self.assertEqual((known["status"], known["expansion"]), ("ADDED", False))
                self.assertEqual((other["status"], other["expansion"]), ("UNKNOWN", None))

    def test_none_label_comes_from_the_user(self):
        text = "a,2,3,1,X,Keine Angabe"
        self.assertIsNone(rows(text)[0]["expansion"])
        self.assertTrue(rows(text, none_label="keine angabe")[0]["expansion"])


class OutputTests(unittest.TestCase):
    def test_table_in_every_locale(self):
        for locale, (currency, threshold, total, term, _) in SAMPLES.items():
            with self.subTest(locale=locale):
                path = SKILL / "examples" / f"florist-{locale}.csv"
                lines = run(path, locale, currency, threshold).splitlines()
                header, rule, body = lines[0], lines[1], lines[2:10]
                with path.open(encoding="utf-8-sig", newline="") as stream:
                    names = [tool["normalize"](n) for n in next(csv.reader(stream))]
                for name in names[:4] + names[5:6] + names[7:]:
                    self.assertIn(name, header)
                self.assertEqual(lines[8], rule)
                self.assertEqual(body[-1].split(), ["Total", "54", total, "7"])
                (idea,) = [n for n in body if n.endswith("protect + expand")]
                self.assertTrue(idea.startswith(tool["normalize"](term) + " "))
                edge = tool["width"](header) - len("Decision")
                for line in body:
                    if line.endswith(("protect", "review", "expand")):
                        start = max(line.rfind(w) for w in ("protect", "review"))
                        self.assertEqual(tool["width"](line[:start]), edge)

    def test_without_the_status_column(self):
        path = SKILL / "examples" / "florist-en.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            old = [row[:-1] for row in csv.reader(stream)]
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "old.csv"
            with copy.open("w", encoding="utf-8", newline="") as stream:
                csv.writer(stream).writerows(old)
            text = run(copy, "en", "USD", "10")
            data = json.loads(run(copy, "en", "USD", "10", "--json"))
        self.assertNotIn("Added/Excluded", text.splitlines()[0])
        self.assertNotIn("expand", text)
        self.assertIn("2 converting searches may already be keywords", text)
        self.assertIn("this file has no Added/Excluded column", text)
        self.assertEqual({q["status"] for q in data["queries"]}, {"UNKNOWN"})
        self.assertEqual([q["expansion"] for q in data["queries"]], [None, None, False, False])

    def test_json_keeps_its_first_fields(self):
        path = SKILL / "examples" / "florist-en.csv"
        data = json.loads(run(path, "en", "USD", "10", "--json"))
        self.assertEqual(data["currency"], "USD")
        self.assertEqual(
            [q["decision"] for q in data["queries"]],
            ["protect", "protect", "review", "review"],
        )
        first = {k: data["queries"][0][k] for k in ("term", "clicks", "cost", "conversions")}
        self.assertEqual(
            first,
            {"term": "wedding florist", "clicks": 20, "cost": "60.00", "conversions": "3"},
        )
        place = data["queries"][0]["placements"][1]
        self.assertEqual(place.pop("status"), "ADDED")
        self.assertEqual(
            place,
            {
                "campaign": "Florist",
                "group": "Weddings",
                "clicks": 12,
                "cost": "34.50",
                "conversions": "3",
            },
        )

    def test_campaign_names_and_control_characters(self):
        header = "Search term,Clicks,Cost,Conversions,Campaign,Ad group\n"
        text = header + "a\x1b[31m,2,3,0.5,North,Main\na\x1b[31m,2,1000,0,South,Main\n"
        labels, body = tool["open_report"](io.StringIO(text))
        items = tool["decide"](body, "en", "USD", Decimal(10))
        table = tool["table"](items, labels, "en", "USD")
        self.assertNotIn("\x1b", table)
        for part in ("Campaign / Ad group", "- North / Main", "- South / Main", "1,003", "0.5"):
            self.assertIn(part, table)


if __name__ == "__main__":
    unittest.main()

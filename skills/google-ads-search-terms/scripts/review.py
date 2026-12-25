"""Group exported Google Ads queries locally and show the underlying placements."""

import argparse
import csv
import json
import re
import unicodedata
from decimal import Decimal
from pathlib import Path

HEADERS = {
    "term": "Search term|Search terms|Search query|Suchbegriff|Término de búsqueda|Terme de recherche|Termes de recherche|Arama terimi|検索語句|搜索字词|搜索词",
    "clicks": "Clicks|Klicks|Clics|Tıklamalar|Tıklama|クリック数|点击次数",
    "cost": "Cost|Spend|Kosten|Coste|Costo|Coût|Maliyet|費用|费用",
    "conversions": "Conversions|Conversiones|Dönüşümler|Dönüşüm|コンバージョン|コンバージョン数|转化次数",
    "campaign": "Campaign|Kampagne|Campaña|Campagne|Kampanya|キャンペーン|广告系列",
    "group": "Ad group|Anzeigengruppe|Grupo de anuncios|Groupe d'annonces|Reklam grubu|広告グループ|广告组",
    "currency": "Currency|Currency code|Währung|Währungscode|Moneda|Código de moneda|Devise|Code de la devise|Para birimi|Para birimi kodu|通貨|通貨コード|币种|货币代码",
}
LOCALES = ("en", "de", "es", "fr", "tr", "ja", "zh-Hans")
TOTAL = re.compile(
    r"^(total|gesamt|gesamtsumme|toplam|总计|合计|总和|総計|合計)\s*:", re.I
)


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).split())


def key(text, locale):
    text = normalize(text)
    if locale == "tr":
        text = text.replace("İ", "i").replace("I", "ı")
    return text.lower()


def number(text, locale):
    decimal = "," if locale in {"de", "es", "fr", "tr"} else "."
    group = " " if locale == "fr" else ("." if decimal == "," else ",")
    raw = normalize(text)
    if not re.fullmatch(
        rf"(?:[0-9]+|[0-9]{{1,3}}(?:{re.escape(group)}[0-9]{{3}})+)(?:{re.escape(decimal)}[0-9]+)?",
        raw,
    ):
        raise ValueError(f"missing or invalid number {text!r} for {locale}")
    return Decimal(raw.replace(group, "").replace(decimal, "."))


def records(stream):
    names = {
        alias.casefold(): k
        for k, aliases in HEADERS.items()
        for alias in aliases.split("|")
    }
    for offset, line in enumerate(stream, start=1):
        for delimiter in (",", ";", "\t"):
            fields = next(csv.reader([line], delimiter=delimiter))
            columns = [
                names.get(normalize(f).replace("’", "'").casefold()) for f in fields
            ]
            if not {"term", "clicks", "cost", "conversions"}.issubset(columns):
                continue
            if any(columns.count(k) > 1 for k in set(columns) if k):
                raise ValueError("duplicate metric or dimension column")
            term_column = columns.index("term")
            reader = csv.reader(stream, delimiter=delimiter, strict=True)
            for row in reader:
                if not any(v.strip() for v in row):
                    continue
                term = normalize(row[term_column]) if term_column < len(row) else ""
                if TOTAL.match(term or normalize(row[0])):
                    continue
                if len(row) != len(columns):
                    raise ValueError(
                        f"line {offset + reader.line_num}: wrong number of fields"
                    )
                yield offset + reader.line_num, dict(zip(columns, row))
            return
    raise ValueError("expected search term, clicks, cost and conversions headers")


def review(stream, locale, currency, threshold):
    if locale not in LOCALES or not re.fullmatch("[A-Z]{3}", currency):
        raise ValueError("choose a supported locale and three-letter currency")
    if not threshold.is_finite() or threshold <= 0:
        raise ValueError("choose a positive threshold")
    queries = {}
    for line, row in records(stream):
        term = normalize(row["term"])
        if not term or term == "--":
            raise ValueError(f"line {line}: missing search term")
        if row.get("currency", currency).strip().upper() != currency:
            raise ValueError(f"line {line}: check the currency")
        try:
            clicks, cost, conv = (
                number(row[k], locale) for k in ("clicks", "cost", "conversions")
            )
        except ValueError as exc:
            raise ValueError(f"line {line}: {exc}") from exc
        if clicks != int(clicks):
            raise ValueError(f"line {line}: fractional clicks")
        query = queries.setdefault(
            key(term, locale),
            {
                "term": term,
                "clicks": 0,
                "cost": Decimal(0),
                "conversions": Decimal(0),
                "placements": [],
            },
        )
        query["placements"].append(
            {
                "campaign": row.get("campaign"),
                "group": row.get("group"),
                "clicks": int(clicks),
                "cost": cost,
                "conversions": conv,
            }
        )
        query["clicks"] += int(clicks)
        query["cost"] += cost
        query["conversions"] += conv
    if not queries:
        raise ValueError("no search terms found")
    for item in queries.values():
        item["decision"] = (
            "protect"
            if item["conversions"]
            else ("review" if item["cost"] >= threshold else "wait")
        )
    return sorted(queries.values(), key=lambda q: -q["cost"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--locale", choices=LOCALES, required=True)
    parser.add_argument("--currency", required=True)
    parser.add_argument("--threshold", required=True)
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            items = review(
                source, args.locale, args.currency, number(args.threshold, "en")
            )
        print(
            json.dumps(
                {"currency": args.currency, "queries": items},
                default=str,
                ensure_ascii=False,
                indent=2,
            )
        )
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))

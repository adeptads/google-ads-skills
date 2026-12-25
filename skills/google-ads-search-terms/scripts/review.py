"""Review a Google Ads search terms export on this computer. Nothing is sent or changed."""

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
# "Added" as shown in the report: https://support.google.com/google-ads/answer/1722035
ADDED = "Added|Hinzugefügt|Añadida|Añadido|Agregada|Agregado|Ajouté|Ajoutée|Eklendi|追加済み|已添加"
ADDED_WORDS = {word.casefold() for word in ADDED.split("|")}
STATUSES = ("ADDED", "ADDED_EXCLUDED", "EXCLUDED", "NONE", "UNKNOWN")
MEANINGS = {
    "protect": "converted at least once; do not exclude it everywhere",
    "expand": "not a keyword yet; weigh the counts, then use google-ads-campaign-expansion",
    "review": "no conversions and cost {limit} or more; check intent before excluding",
    "wait": "no conversions and cost under {limit}; leave it for now",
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


def split_status(text):
    return [part.strip() for part in normalize(text).casefold().split("/")]


def status(text, none_label=None):
    words = split_status(text)
    if none_label and words == split_status(none_label):
        return "NONE"
    if len(words) == 2 and words[0] in ADDED_WORDS:
        return "ADDED_EXCLUDED"
    if words[0] in ADDED_WORDS:
        return "ADDED"
    word = words[0].upper()
    return word if word in STATUSES else "UNKNOWN"


def field(header, names):
    words = split_status(header)
    if len(words) == 2 and words[0] in ADDED_WORDS:
        return "status"
    return names.get(normalize(header).replace("’", "'").casefold())


def open_report(stream):
    """Return the header labels by field, then the data rows."""
    names = {
        alias.casefold(): k
        for k, aliases in HEADERS.items()
        for alias in aliases.split("|")
    }
    for offset, line in enumerate(stream, start=1):
        for delimiter in (",", ";", "\t"):
            fields = next(csv.reader([line], delimiter=delimiter))
            columns = [field(f, names) for f in fields]
            if not {"term", "clicks", "cost", "conversions"}.issubset(columns):
                continue
            if any(columns.count(k) > 1 for k in set(columns) if k):
                raise ValueError("duplicate metric or dimension column")
            labels = {k: normalize(f) for k, f in zip(columns, fields) if k}
            return labels, read_rows(stream, delimiter, columns, offset)
    raise ValueError("expected search term, clicks, cost and conversions headers")


def read_rows(stream, delimiter, columns, offset):
    term_column = columns.index("term")
    reader = csv.reader(stream, delimiter=delimiter, strict=True)
    for row in reader:
        if not any(v.strip() for v in row):
            continue
        term = normalize(row[term_column]) if term_column < len(row) else ""
        if TOTAL.match(term or normalize(row[0])):
            continue
        if len(row) != len(columns):
            raise ValueError(f"line {offset + reader.line_num}: wrong number of fields")
        yield offset + reader.line_num, dict(zip(columns, row))


def keyword_status(placements):
    found = {p["status"] for p in placements}
    if found & {"ADDED", "ADDED_EXCLUDED"}:
        return "ADDED_EXCLUDED" if found & {"EXCLUDED", "ADDED_EXCLUDED"} else "ADDED"
    return next(s for s in ("UNKNOWN", "EXCLUDED", "NONE") if s in found)


def is_candidate(item):
    """None means the export cannot tell whether the search is already a keyword."""
    if not item["conversions"] or item["status"].startswith("ADDED"):
        return False
    if item["status"] == "UNKNOWN":
        return None
    return any(p["conversions"] and p["status"] == "NONE" for p in item["placements"])


def review(stream, locale, currency, threshold, none_label=None):
    return decide(open_report(stream)[1], locale, currency, threshold, none_label)


def decide(rows, locale, currency, threshold, none_label=None):
    if locale not in LOCALES or not re.fullmatch("[A-Z]{3}", currency):
        raise ValueError("choose a supported locale and three-letter currency")
    if not threshold.is_finite() or threshold <= 0:
        raise ValueError("choose a positive threshold")
    queries = {}
    for line, row in rows:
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
                "status": status(row.get("status") or "", none_label),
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
        item["status"] = keyword_status(item["placements"])
        item["expansion"] = is_candidate(item)
    return sorted(queries.values(), key=lambda q: -q["cost"])


def totals(items):
    return {k: sum(i[k] for i in items) for k in ("clicks", "cost", "conversions")}


def show(value, locale, places=None):
    text = f"{value:,.{places}f}" if places is not None else f"{value:,f}"
    if places is None and "." in text:
        text = text.rstrip("0").rstrip(".")
    marks = {"de": ",.", "es": ",.", "tr": ",.", "fr": ", "}.get(locale)
    return text.translate({ord("."): marks[0], ord(","): marks[1]}) if marks else text


def printable(text):
    return "".join(c for c in text if not unicodedata.category(c).startswith("C"))


def width(text):
    marks = sum(unicodedata.category(c) in ("Mn", "Me") for c in text)
    return len(text) - marks + sum(unicodedata.east_asian_width(c) in "WF" for c in text)


def align(lines, right):
    keys = [k for k, header in lines[0].items() if header]
    lines = [{k: printable(line[k]) for k in keys} for line in lines]
    widths = {k: max(width(line[k]) for line in lines) for k in keys}
    text = []
    for line in lines:
        pads = {k: " " * (widths[k] - width(line[k])) for k in keys}
        cells = [pads[k] + line[k] if k in right else line[k] + pads[k] for k in keys]
        text.append("  ".join(cells).rstrip())
    rule = "-" * (sum(widths.values()) + 2 * (len(keys) - 1))
    return "\n".join([text[0], rule, *text[1:-1], rule, text[-1]])


def table(items, labels, locale, currency):
    exponents = [-p["cost"].as_tuple().exponent for i in items for p in i["placements"]]
    places = max(2, *exponents) if any(e > 0 for e in exponents) else 0
    campaigns = {p["campaign"] for i in items for p in i["placements"]}
    where = [k for k in ("campaign", "group") if k in labels]
    if len(campaigns) == 1 and "group" in where:
        where = ["group"]

    def line(row, term="", group="", decision=""):
        return {
            "term": term,
            "group": group,
            "clicks": show(row["clicks"], locale),
            "cost": show(row["cost"], locale, places),
            "conversions": show(row["conversions"], locale),
            "status": row.get("status", "").replace("_", "/").title(),
            "decision": decision,
        }

    def group(row):
        return " / ".join(normalize(row[k] or "") or "(blank)" for k in where)

    lines = [
        {
            "term": labels["term"],
            "group": " / ".join(labels[k] for k in where),
            "clicks": labels["clicks"],
            "cost": f"{labels['cost']} ({currency})",
            "conversions": labels["conversions"],
            "status": labels.get("status", ""),
            "decision": "Decision",
        }
    ]
    for item in items:
        rows = item["placements"]
        decision = item["decision"] + (" + expand" if item["expansion"] else "")
        place = group(rows[0]) if len(rows) == 1 else f"{len(rows)} rows"
        lines.append(line(item, item["term"], place, decision))
        if len(rows) > 1:
            lines += [line(row, group="- " + group(row)) for row in rows]
    lines.append(line(totals(items), "Total"))
    return align(lines, {"clicks", "cost", "conversions"})


def notes(items, labels, locale, currency, threshold):
    limit = f"{show(threshold, locale)} {currency}"
    used = {i["decision"] for i in items} | {"expand" for i in items if i["expansion"]}
    lines = [
        f"{name:<8} {meaning.format(limit=limit)}"
        for name, meaning in MEANINGS.items()
        if name in used
    ]
    unknown = sum(i["expansion"] is None for i in items)
    if unknown:
        subject = (
            "1 converting search may already be a keyword"
            if unknown == 1
            else f"{unknown} converting searches may already be keywords"
        )
        reason = (
            f"empty or unfamiliar {printable(labels['status'])} value, see --none-label"
            if "status" in labels
            else "this file has no Added/Excluded column"
        )
        lines.append(f"unknown  {subject}; {reason}")
    return "\n".join([*lines, "", "Read only. No keywords or exclusions were added."])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--locale", choices=LOCALES, required=True)
    parser.add_argument("--currency", required=True)
    parser.add_argument(
        "--threshold", required=True, help="cost that triggers a review, such as 12.50"
    )
    parser.add_argument(
        "--none-label",
        help="word your export uses for a search that is neither added nor excluded",
    )
    parser.add_argument("--json", action="store_true", help="print JSON, not the table")
    args = parser.parse_args()
    try:
        threshold = number(args.threshold, "en")
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            labels, rows = open_report(source)
            items = decide(rows, args.locale, args.currency, threshold, args.none_label)
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))
    if args.json:
        report = {"currency": args.currency, "totals": totals(items), "queries": items}
        print(json.dumps(report, default=str, ensure_ascii=False, indent=2))
    else:
        print(table(items, labels, args.locale, args.currency))
        print()
        print(notes(items, labels, args.locale, args.currency, threshold))

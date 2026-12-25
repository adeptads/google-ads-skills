"""Compare two periods of Google Ads totals. Read locally and print Markdown."""

import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

FIELDS = (
    "start",
    "end",
    "currency",
    "goal",
    "spend",
    "impressions",
    "clicks",
    "conversions",
)


def number(value, key):
    if key == "conversions" and not value:
        return None
    try:
        result = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"Expected a decimal for {key}") from exc
    if not result.is_finite() or result < 0:
        raise ValueError(f"Expected a finite, nonnegative {key}")
    if key in ("clicks", "impressions") and result != int(result):
        raise ValueError(f"Expected a whole number for {key}")
    return result


def parse(stream):
    reader = csv.DictReader(stream, strict=True)
    if sorted(reader.fieldnames or []) != sorted(FIELDS):
        raise ValueError("Use the eight column names in examples/florist.csv")
    rows = list(reader)
    if len(rows) != 2:
        raise ValueError("Use exactly two rows of totals, previous period first")
    for row in rows:
        if None in row or None in row.values():
            raise ValueError("Each row must have eight fields")
        for key, value in row.items():
            row[key] = value.strip()
        if not row["goal"] or not row["currency"]:
            raise ValueError("Specify the conversion goal and currency")
        for key in ("start", "end"):
            row[key] = date.fromisoformat(row[key])
        if row["end"] < row["start"]:
            raise ValueError("End date precedes start date")
        for key in FIELDS[4:]:
            row[key] = number(row[key], key)
    old, new = rows
    for key in ("goal", "currency"):
        if new[key] != old[key]:
            raise ValueError(f"Use the same {key} in both periods")
    if old["end"] >= new["start"]:
        raise ValueError("The earlier period must end before the later one starts")
    if old["end"] - old["start"] != new["end"] - new["start"]:
        raise ValueError("Choose periods of equal duration")
    return old, new


def metrics(row):
    spend, views, clicks, conversions = (row[key] for key in FIELDS[4:])
    return {
        "Spend": spend,
        "Impressions": views,
        "Clicks": clicks,
        "Conversions": conversions,
        "CTR (%)": clicks * 100 / views if views else None,
        "Cost per click": spend / clicks if clicks else None,
        "Conversions per click (%)": conversions * 100 / clicks
        if clicks and conversions is not None
        else None,
        "Cost per conversion": spend / conversions if conversions else None,
    }


def format_value(value):
    if value is None:
        return "—"
    return f"{value:,.2f}".removesuffix(".00")


def change(label, before, after):
    if before is None or after is None:
        return "—"
    if label.endswith("(%)"):
        return f"{after - before:+.2f} pp"
    if not before:
        return f"{after - before:+.2f} absolute"
    return f"{(after - before) * 100 / before:+.2f}%"


def compare(stream):
    old, new = parse(stream)
    before, after = metrics(old), metrics(new)
    previous = f"{old['start']} to {old['end']}"
    current = f"{new['start']} to {new['end']}"
    lines = [
        f"{new['goal']} ({new['currency']})",
        "",
        f"| Metric | {previous} | {current} | Change |",
        "| --- | ---: | ---: | ---: |",
    ]
    for label, value in before.items():
        current_value = after[label]
        diff = change(label, value, current_value)
        lines.append(
            f"| {label} | {format_value(value)} | {format_value(current_value)} | {diff} |"
        )
    lines.extend(
        ["", "pp = percentage points. A dash means missing data or an undefined ratio."]
    )
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            print(compare(source))
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))

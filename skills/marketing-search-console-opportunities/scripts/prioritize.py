"""Sort single-period Search Console exports into explainable review tasks."""

import argparse
import csv
import json
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

HEADERS = {
    "query": ("query", "top queries"),
    "page": ("page", "url", "landing page"),
    "clicks": ("clicks",),
    "impressions": ("impressions",),
    "position": ("position", "average position"),
}
ORDER = (
    "investigate-loss",
    "review-snippet",
    "improve-match",
    "check-fit",
    "monitor",
    "thin-sample",
    "absent-current",
)


def read_rows(stream):
    rows = csv.reader(stream, strict=True)
    fields = [h.strip().casefold() for h in next(rows, [])]
    index = {}
    for key, names in HEADERS.items():
        matches = [i for i, column in enumerate(fields) if column in names]
        if not matches and key == "page":
            continue
        if len(matches) != 1:
            raise ValueError(f"Expected one {key} column")
        index[key] = matches[0]
    extra = set(fields) - {"ctr", "average ctr"} - {fields[i] for i in index.values()}
    if extra:
        raise ValueError(
            "Use one row per query or query and page. Remove other dimensions first."
        )
    data = {}
    for row in rows:
        if not any(value.strip() for value in row):
            continue
        line = f"line {rows.line_num}"
        if len(row) != len(fields):
            raise ValueError(f"{line}: inconsistent column count")
        item = {key: row[i].strip() for key, i in index.items()}
        if not item["query"] or ("page" in item and not item["page"]):
            raise ValueError(f"{line}: missing query or page")
        key = (item["query"].casefold(), item.get("page"))
        if key in data:
            raise ValueError(
                f"{line}: duplicate query and page. Export a single period."
            )
        for field in ("clicks", "impressions"):
            if not re.fullmatch(r"[0-9]+", item[field]):
                raise ValueError(f"{line}: expected whole {field} without separators")
            item[field] = int(item[field])
        if item["impressions"] == 0 or item["clicks"] > item["impressions"]:
            raise ValueError(f"{line}: inconsistent clicks or impressions")
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", item["position"]):
            raise ValueError(
                f"{line}: expected a numeric position with a decimal point"
            )
        item["position"] = Decimal(item["position"])
        if item["position"] < 1:
            raise ValueError(f"{line}: average position must be at least 1")
        item["ctr_pct"] = round(100 * Decimal(item["clicks"]) / item["impressions"], 2)
        data[key] = item
    if not data:
        raise ValueError("No query data")
    return data


def decision(current, previous, minimum, drop):
    if current is None:
        return "absent-current"
    if (
        previous
        and previous["impressions"] >= minimum
        and previous["clicks"] > current["clicks"]
        and current["position"] - previous["position"] >= drop
    ):
        return "investigate-loss"
    if current["impressions"] < minimum:
        return "thin-sample"
    if current["position"] > 20:
        return "check-fit"
    if current["position"] > 10:
        return "improve-match"
    return "monitor" if current["clicks"] else "review-snippet"


def prioritize(current, previous=None, minimum=30, drop=3):
    if minimum < 1:
        raise ValueError("Use a positive impression threshold")
    if drop <= 0:
        raise ValueError("Use a positive position drop")
    if previous and (
        ("page" in next(iter(previous.values())))
        != ("page" in next(iter(current.values())))
    ):
        raise ValueError("Compare exports with the same dimensions")
    previous = previous or {}
    page_count = Counter(query for query, page in current if page)
    result = []
    for key in sorted(current.keys() | previous.keys()):
        row, old = current.get(key), previous.get(key)
        result.append(
            {
                "action": decision(row, old, minimum, drop),
                "query": (row or old)["query"],
                "page": key[1],
                "multiple_current_pages": page_count[key[0]] > 1 if key[1] else None,
                "current": row,
                "previous": old,
                "click_delta": row["clicks"] - old["clicks"] if row and old else None,
                "position_delta": row["position"] - old["position"]
                if row and old
                else None,
            }
        )
    return sorted(
        result,
        key=lambda x: (
            ORDER.index(x["action"]),
            -(x["current"] or x["previous"])["impressions"],
        ),
    )


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return read_rows(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--min-impressions", type=int, default=30)
    parser.add_argument("--min-drop", type=int, default=3)
    args = parser.parse_args()
    try:
        current = load(args.current)
        previous = load(args.previous) if args.previous else None
        print(
            json.dumps(
                prioritize(
                    current, previous, args.min_impressions, args.min_drop
                ),
                default=str,
                ensure_ascii=False,
                indent=2,
            )
        )
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))

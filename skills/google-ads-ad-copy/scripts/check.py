"""Check static responsive Search ad drafts in a local UTF-8 CSV."""

import argparse
import csv
import json
import unicodedata
from pathlib import Path


# Minimum assets, maximum assets and length per field.
LIMITS = {"headline": (3, 15, 30), "description": (2, 4, 90), "path": (0, 2, 15)}


def units(text):
    normalized = unicodedata.normalize("NFC", text)
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in normalized)


def check(stream):
    reader = csv.DictReader(stream, strict=True)
    if sorted(reader.fieldnames or []) != ["ad_id", "asset", "text"]:
        raise ValueError("Provide exactly three columns: ad_id,asset,text")
    ads = {}
    seen = set()
    issues = []
    fields = []
    for row in reader:
        line = reader.line_num
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError(f"Row {line}: expected three non-empty fields")
        ad = row["ad_id"].strip()
        kind = row["asset"].strip().lower()
        text = row["text"]
        if kind not in LIMITS:
            raise ValueError(f"Row {line}: asset must be headline, description or path")
        counts = ads.setdefault(ad, dict.fromkeys(LIMITS, 0))
        counts[kind] += 1
        width = units(text)
        limit = LIMITS[kind][2]
        fields.append(dict(line=line, ad_id=ad, asset=kind, units=width, limit=limit))
        if width > limit:
            issues.append(f"Row {line}: exceeds {kind} limit by {width - limit}")
        if text.strip() != text or any(c in text for c in "\r\n\t"):
            issues.append(f"Row {line}: check surrounding whitespace or control characters")
        if "{" in text or "}" in text:
            issues.append(f"Row {line}: validate dynamic or unresolved text separately")
        key = (ad, kind, " ".join(unicodedata.normalize("NFKC", text).casefold().split()))
        if key in seen:
            issues.append(f"Row {line}: duplicate {kind} in this ad")
        seen.add(key)
    if not ads:
        raise ValueError("The file has no ad assets")
    for ad, counts in ads.items():
        for kind, (minimum, maximum, _) in LIMITS.items():
            if not minimum <= counts[kind] <= maximum:
                issues.append(f"{ad}: expected {minimum}–{maximum} {kind} assets, got {counts[kind]}")
    return dict(ads=ads, fields=fields, issues=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            report = check(stream)
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())

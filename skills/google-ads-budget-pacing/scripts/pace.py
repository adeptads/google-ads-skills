"""Compare a closed daily Google Ads export with one fixed period budget."""

import argparse
import csv
import re
from datetime import date
from decimal import Decimal
from pathlib import Path

COLUMNS = ["date", "currency", "spend"]


def amount(text, name):
    if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,6})?", text):
        raise ValueError(f"Use a nonnegative plain decimal for {name}")
    return Decimal(text)


def calendar_day(text):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        raise ValueError("Dates must be YYYY-MM-DD")
    return date.fromisoformat(text)


def pace(stream, *, start, through, end, budget, currency, tolerance):
    start, through, end = map(calendar_day, (start, through, end))
    if not start <= through <= end:
        raise ValueError("The last closed day must fall inside the budget period")
    if not re.fullmatch("[A-Z]{3}", currency):
        raise ValueError("Use an uppercase three-letter currency")
    budget = amount(budget, "budget")
    tolerance = amount(tolerance, "tolerance")
    if not budget or tolerance > 100:
        raise ValueError("Budget must be positive and tolerance between 0 and 100")

    reader = csv.reader(stream, strict=True)
    if next(reader, None) != COLUMNS:
        raise ValueError("Use the header date,currency,spend")
    daily = {}
    for row in reader:
        if not row:
            continue
        if len(row) != 3:
            raise ValueError(f"Expected three columns on line {reader.line_num}")
        raw_day, code, raw_spend = (cell.strip() for cell in row)
        day = calendar_day(raw_day)
        if code != currency:
            raise ValueError(f"Currency mismatch on {day}")
        if day in daily:
            raise ValueError(f"Duplicate day {day}")
        if not start <= day <= through:
            raise ValueError(f"Day {day} outside closed window")
        daily[day] = amount(raw_spend, f"spend on {day}")

    elapsed = (through - start).days + 1
    if len(daily) != elapsed:
        raise ValueError("Missing daily rows. Include explicit zeros for idle days")
    total = (end - start).days + 1
    left = total - elapsed
    actual = sum(daily.values(), Decimal(0))
    planned = budget * elapsed / total
    remaining = budget - actual
    projected = actual * total / elapsed
    if not left:
        status = "Closed"
    elif remaining <= 0:
        status = "Budget exhausted"
    elif abs(projected - budget) <= budget * tolerance / 100:
        status = "Within tolerance"
    else:
        status = "Above plan" if projected > budget else "Below plan"

    return {
        "Through": through.isoformat(),
        "Actual": actual,
        "Planned to date": planned,
        "Gap": actual - planned,
        "Projected final": projected,
        "Remaining funds": max(Decimal(0), remaining),
        "Daily allowance": max(Decimal(0), remaining) / left if left else None,
        "Review": status,
    }


def display(value):
    if value is None:
        return "—"
    if isinstance(value, Decimal):
        return f"{value:,.2f}"
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    for key in ("start", "through", "end", "budget", "currency", "tolerance"):
        parser.add_argument("--" + key, required=True)
    options = vars(parser.parse_args())
    source = options.pop("file")
    try:
        with source.open(encoding="utf-8-sig", newline="") as stream:
            result = pace(stream, **options)
    except (OSError, csv.Error, ValueError) as error:
        parser.error(str(error))
    print(f"Budget pacing ({options['currency']})\n")
    print("| " + " | ".join(result) + " |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
    print("| " + " | ".join(map(display, result.values())) + " |")


if __name__ == "__main__":
    main()

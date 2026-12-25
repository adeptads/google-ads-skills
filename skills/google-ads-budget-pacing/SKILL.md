---
name: google-ads-budget-pacing
description: Check spend to date against a fixed budget. Use when asked "are we on pace" or "will we overspend this month".
---

# Check whether spend is on course

Work offline. Ask for the owner's authorized period budget, currency, start and end dates, account time zone, latest fully closed date and tolerance for a deviation. The budget here is a planning limit over the full period. A Google Ads average daily budget is a different input. Google can spend [up to twice that amount in a day and up to 30.4 times it in a month](https://support.google.com/google-ads/answer/2375423?hl=en).

## Reconcile daily costs

1. Use one row per calendar day with date, currency and actual spend for one budget pool. For a shared budget, combine mutually exclusive campaign rows once. Compare the sum against the matching period-to-date report and resolve a mismatch before advising. Do not mix invoice totals and ad spend.
2. Require every day through the cutoff, including explicit zero-spend days. Exclude partial days. Confirm changes to the plan or a scheduled promotion. A linear comparison may be misleading if spending deliberately varies by weekday or flight.
3. From this folder, run the included [Python 3.9+ calculator](scripts/pace.py) on the [synthetic daily file](examples/budget.csv). For a real analysis replace the sample path with a private local CSV outside the repository. Use ISO dates, plain nonnegative decimals and a three-letter currency. The tolerance is a percentage of the period budget.

```sh
python3 scripts/pace.py examples/budget.csv --start 2026-06-01 --through 2026-06-05 --end 2026-06-10 --budget 1000 --currency EUR --tolerance 5
```

## Interpret the result

Expected spend equals budget times elapsed days over total days, counting both endpoints. Divide actual spend by elapsed days and extend the rate through the end. Compare the projection with the budget using the owner's tolerance. Once spend reaches the budget, highlight exposure immediately. Separate remaining money from a projected overrun. The remaining daily allowance is an average, never an instruction to change a platform setting.

For a nonuniform plan compare actuals against cumulative planned weights and state how remaining traffic could differ. For an active overrun, ask the budget owner to review commitments and scheduled changes. Once closed, report the actual difference and leave the remaining rate unavailable.

## Return

| Through | Actual | Planned to date | Gap | Projected final | Remaining funds | Daily allowance | Review |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |

## Try it

> Use $google-ads-budget-pacing on the bundled ten-day plan. The €1,000 pool can vary by 5%. Are the first five closed days on pace?

The five rows total €600 against €500 planned. The run rate projects €1,200, exceeding the €50 tolerance. €400 remains for five days, or €80 per day on average. Check whether an early promotion explains the front-loaded spend before proposing a change.

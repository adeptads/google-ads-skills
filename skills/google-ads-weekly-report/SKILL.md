---
name: google-ads-weekly-report
description: Compare two equal periods of one Google Ads account from a CSV. Use when asked for a "weekly report" or "week over week". Not for several channels (use marketing-client-report).
---

# Explain the change a client will notice

Start with the client's actual goal. Confirm that both periods cover the same campaigns, currency, time zone and conversion actions. Check conversion delay, attribution changes and incomplete days. Flag uneven weekday mixes. If the comparison is misleading, show each period separately and state what is missing.

## Reconcile the totals

- Use campaign rows or the corresponding total once. Do not add total rows to detail, mix segmented and unsegmented reports, or average campaign percentages.
- Sum spend, impressions, clicks and conversions for each period. Preserve fractional conversions. Treat a blank conversion count as unknown. If any constituent is missing, do not silently substitute zero.
- When Python 3.9+ is available, use [the two-row example](examples/florist.csv) as the input format for [compare.py](scripts/compare.py). From this skill directory run the sample with the command below. For private data keep the input local and outside version control. Use ISO dates and plain numbers with a decimal point.

```sh
python3 scripts/compare.py examples/florist.csv
```

Calculate CTR as clicks divided by impressions, CPC as spend divided by clicks and CPA as spend divided by conversions. Describe conversions per click accurately if other interactions can convert. Leave ratios unavailable for zero denominators. Report changes in rates in percentage points. Show absolute changes when a baseline is zero.

## Write the client update

Lead with the business outcome, explain its arithmetic, then give one check that could change the next decision. Separate observed facts from hypotheses. Campaign totals alone cannot identify which queries caused a change. Keep recommendations reversible and leave the account untouched.

> Compare the two weeks in the florist CSV. Show me the cost per inquiry and one check to run before lowering the budget.

For the sample, €600 brought in 15 wedding inquiries, down from 20. Cost per inquiry rose from €30 to €40. The florist paid €0.10 more per click and got four inquiries per 100 clicks instead of five. Check the form submissions against tracked conversions before changing targeting.

The [free performance report](https://www.adeptads.ai/tools/google-ads-performance-report-generator?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=weekly-report) can turn the totals and client note into a PDF.

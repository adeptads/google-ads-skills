---
name: google-ads-wasted-spend
description: Estimate Google Ads spend worth investigating from a mature keyword, campaign, placement or query export. Use for a defensible amount with coverage limits. Route proposed exclusions and match conflicts to negative keyword review.
---

# Estimate spend at risk without promising savings

Use a local table and a stated economic target. Ask which conversions count, how long they take to settle and which rows genuinely cannot serve customers. No account connection is required.

## Partition once

- Choose one grain for the analysis. For keywords, use campaign ID, ad group ID and keyword ID. For search terms, preserve placements and aggregate identical searches within the same objective before classifying. Require spend and conversions, with an independent total for the same dates, network, account and currency. Separate delayed cohorts before calculating.
- Ignore labeled summary rows. Do not append keyword spend to query spend. Show the gap between the independent total and visible detail. Keep undisclosed spend unclassified. If detail exceeds the reference beyond rounding, reconcile filters before estimating exposure.
- Give each eligible row one bucket. First hold missing or suspect conversion data. Protect converting rows from blanket cuts. Separately flag rows that the advertiser confirms are irrelevant, even when cheaper than the review threshold. If a supposedly irrelevant row converted, investigate the discrepancy before counting it.
- For remaining zero-conversion rows use the advertiser's minimum review amount. If only a target CPA is supplied, offer twice that CPA as a **review heuristic** and show the result at one and three times CPA. Below the chosen threshold, wait for more evidence. With neither input, list amounts without an arbitrary cutoff.
- Sum marked rows once. Report the confirmed irrelevant subset and the unproven high-cost subset separately. Alert the user to converting searches in other groups. Do not apply exclusions.

## Return

| Row or search | Mature cost | Conversions | Bucket | Reason | Next evidence |
| --- | ---: | ---: | --- | --- | --- |

Show visible coverage, flagged share of total spend and the range across thresholds. Neither potential recovery nor future conversions can be inferred from this export.

## Try it

> Use $google-ads-wasted-spend. Our mature repair leads cost at most $40 each. Account spend was $500. Training courses are outside our offer and spent $25 for zero leads. Tool repair spent $90 for zero, mobile repair $60 for zero, and booked repairs $225 for six. Which spend needs review?

Visible detail covers $400 of $500. Set aside $100 unexplained. At an $80 review threshold, flag $25 confirmed irrelevant and $90 unproven, or 23% of account spend together. At $40 and $120 the flagged totals are $175 and $25. Inspect the $90 row before changing anything.

---
name: google-ads-wasted-spend
description: Add up how much Google Ads spend brought no conversions, as a range. Use when asked "how much am I wasting". Not for deciding which searches to exclude (use google-ads-search-terms).
---

# Estimate spend at risk without promising savings

Use a local table and a stated economic target. Ask which conversions count, how long they take to settle and which rows genuinely cannot serve customers. No account connection is required.

## Partition once

- Choose one grain for the analysis. For keywords, use campaign ID, ad group ID and keyword ID. For search terms, preserve placements and aggregate identical searches within the same objective before classifying. Require spend and conversions, with an independent total for the same dates, network, account and currency. Separate delayed cohorts before calculating.
- Ignore labeled summary rows. Do not append keyword spend to query spend. Show the gap between the independent total and visible detail. Keep undisclosed spend unclassified. If detail exceeds the reference beyond rounding, reconcile filters before estimating exposure.
- Give each eligible row one bucket. First hold missing or suspect conversion data. Protect converting rows from blanket cuts. Separately flag rows that the advertiser confirms are irrelevant, even when cheaper than the review threshold. If a supposedly irrelevant row converted, investigate the discrepancy before counting it.
- For remaining zero-conversion rows use the advertiser's minimum review amount. If only a target CPA is supplied, show the result at one, two and three times that CPA and let the user choose. Below the chosen threshold, wait for more evidence. With neither input, list amounts without an arbitrary cutoff.
- Explain the choice with the odds. A term that truly converts at target CPA still shows zero conversions about 37%, 14% and 5% of the time after spending one, two and three times CPA. The formula is `e^-(spend ÷ CPA)`, a Poisson model on mature data. This is the chance of seeing zero if the term is fine. It is not the chance that the term is bad. In a long list, expect some good terms to show zero.
- Sum marked rows once. Report the confirmed irrelevant subset and the unproven high-cost subset separately. Alert the user to converting searches in other groups. Do not apply exclusions.

## Return

| Row or search | Mature cost | Conversions | Bucket | Reason | Next evidence |
| --- | ---: | ---: | --- | --- | --- |

Show visible coverage, flagged share of total spend and the range across thresholds. Neither potential recovery nor future conversions can be inferred from this export.

## Try it

> Use $google-ads-wasted-spend. Our mature repair leads cost at most $40 each. Account spend was $500. Training courses are outside our offer and spent $25 for zero leads. Tool repair spent $90 for zero, mobile repair $60 for zero, and booked repairs $225 for six. Which spend needs review?

Visible detail covers $400 of $500. Set aside $100 unexplained. No review amount was given, so show one, two and three times CPA. At $40, $80 and $120 the flagged totals are $175, $115 and $25, or 35%, 23% and 5% of account spend. Each includes the $25 confirmed irrelevant. Tool repair spent 2.25 times CPA. A term converting at target would show zero there about 11% of the time, so inspect the $90 row before changing anything.

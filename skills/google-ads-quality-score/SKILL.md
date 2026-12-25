---
name: google-ads-quality-score
description: Diagnose Google Search keyword Quality Score components from exported keyword rows. Use to prioritize ad relevance, expected CTR or landing page work. A low conversion rate alone belongs in CPA diagnostics.
---

# Pair a weak component with a specific test

Request one local keyword snapshot. No live account is needed. Use [Google’s Quality Score guidance](https://support.google.com/google-ads/answer/6167118) to distinguish the diagnostic from the auction. Avoid projecting CPC savings from score changes.

## Inspect the right evidence

1. Obtain campaign, group, keyword IDs, text, match type, impressions, cost, the 1–10 score and the three component statuses. Include landing URL and a representative ad or query where available. Keep historical columns tied to their dates. A current score beside last month's cost is a current diagnostic with historical exposure.
2. Deduplicate by IDs within the snapshot. Reconcile impressions and cost to the same keyword view, excluding its totals. Preserve rows with no score as unscored and report their share of spend. If scores fall outside 1–10 or component labels are ambiguous, request the original columns.
3. Rank keywords with at least one **below average** component by spend. If no workload limit is supplied, begin with the three largest and report how much eligible spend that covers. Count a keyword with multiple weak components only once. Do not average scores into an account KPI.
4. For low ad relevance, compare query intent with the actual headline and group theme. For weak expected CTR, test a verified differentiator in the headline and compare clicks at similar positions and search mix. For a weak landing page, check the exact service, local offer, mobile booking path and final destination. If the page was not supplied, mark the inspection pending.
5. Propose a single change per test. Protect qualified conversions as the business guardrail and record the original variant for comparison.

## Return

| Keyword and group | Cost | Score | Weak component | Evidence to inspect | Proposed test | Guardrail |
| --- | ---: | ---: | --- | --- | --- | --- |

## Try it

> Use $google-ads-quality-score. Of €800 in Search keyword cost, €420 is “same day bike repair” at 4/10 with below-average landing page experience. It lands on a general catalogue. €280 has average components and €100 has no score. Where should we start?

Coverage is €700 of €800, or 87.5%. Check that same-day repair is really offered. Test a repair booking page against the catalogue for the €420 keyword, which accounts for 52.5% of spend. Track confirmed bookings per click and booking cost. No score improvement is guaranteed.

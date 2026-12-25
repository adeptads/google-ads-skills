---
name: marketing-retargeting-window
description: "Plan retargeting intervals from matured aggregate cohorts. Use this for timing and suppression design, not an audit of current ad frequency."
---

# Choose a retargeting window from conversion lag

Request cohorts by first qualifying visit, completed follow-up days, first conversions by delay bucket, eligible visitors and exclusions. Include bucket spend and a holdout if available. Confirm permission to use each audience, platform eligibility, repeat purchase policy and maximum acceptable acquisition cost. Never ask for a list of visitors.

## Work through the decision

1. Restrict comparisons to cohorts observed for the whole candidate window. Use first conversions only. Reconcile bucket sums to the cohort total. Convert cumulative counts to disjoint increments by subtraction and reject a decreasing cumulative series.
2. Calculate cumulative share of mature conversions at each boundary and new conversions per bucket. Use the buyer’s coverage goal to pick the shortest qualifying candidate. Model longer windows separately for different buying cycles.
3. When spend is supplied, report observed bucket cost per attributed conversion, never incremental return without a valid control. If the marginal bucket is over the buyer’s cost limit, present the coverage tradeoff. Mark missing spend as unknown.
4. Specify exclusive day boundaries, conversion suppression and frequency review. If consent, size or policy is unresolved, stop at a proposed test.

## Deliverable

Deliver days since event | eligible cohort | new conversions | cumulative share | observed cost | keep / test / defer. Include a no-exposure comparison and the date the last cohort matures.

## Try it

> After 30 complete days, 60 of 100 buyers purchased by day 3, 85 by day 7 and 100 by day 30. We want to cover at least 80%.

Test through day 7. Days 4–7 add 25 buyers and days 8–30 add 15. Those 15 purchases alone do not establish that extra ad exposure helped.

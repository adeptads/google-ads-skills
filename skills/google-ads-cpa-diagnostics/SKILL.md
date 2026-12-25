---
name: google-ads-cpa-diagnostics
description: Explain a change in Google Ads cost per acquisition across two periods. Separate click price, conversion yield and mix effects. Use after a CPA movement is known, before selecting a bid strategy.
---

# Locate the source of a CPA change

Ask for two mature exports covering equivalent weekdays, conversion actions, attribution settings and currency. Use spend, clicks and primary conversions at campaign level, plus one optional breakdown. No account access is needed.

## Reconstruct the change

1. Check conversion delay, recent tracking changes and whether conversions are attributed to the same date basis. Reconcile detail to campaign totals in each period. Keep a changed conversion definition as a measurement break. When conversions are zero, show counts and spend rather than a fictitious CPA.
2. For comparable click-driven campaigns, calculate click price `P = spend / clicks`, yield `Y = conversions / clicks` and `CPA = P / Y`. Only decompose when both periods have positive clicks and yield. Treat yield as conversions per click, which can exceed one when several events are counted.
3. Use a fixed price-first decomposition. Price contribution is `(P1 − P0) / Y0`. Yield contribution is `P1 × (1 / Y1 − 1 / Y0)`. They must sum to the CPA difference before rounding. The ordering assigns the interaction to yield. Rank absolute contributions and name offsets. This shows how the numbers changed. It cannot establish causation.
4. Check one segmentation at a time. For common segments, multiply each old yield by its new click share and sum. Compare this hypothetical yield with the old aggregate and new aggregate. If rows entered or exited, isolate unmatched traffic first and recompute shares on the common set. Never add this mix check to the price and yield contributions again.
5. Compare the change against the client's tolerable CPA or historical spread. If the conclusion changes with one more conversion, call it fragile. Choose the next check from tracking, query mix, landing-page changes or auction shifts according to the dominant component.

## Return

| Driver | Before | After | CPA contribution | Confidence limit | Next check |
| --- | ---: | ---: | ---: | --- | --- |

## Try it

> Use $google-ads-cpa-diagnostics. Before, 1,000 clicks cost $1,000 for 50 booked visits. After, 1,000 clicks cost $1,200 for 40 bookings. Both windows are mature. Our limit is $25 per visit.

CPA rose from $20 to $30. The $0.20 increase in CPC contributes $4, and the drop from five to four bookings per 100 clicks contributes $6. A 41st booking still gives $29.27. Check whether recorded bookings match the appointment system before changing bids.

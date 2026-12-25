---
name: google-ads-geo-performance
description: Evaluate Google Ads spend and qualified outcomes by location against a service area. Use to investigate geographic leakage and candidate expansion regions. Use campaign localization for language choices and the campaign builder for new plans.
---

# Check whether a location can produce a customer

Use anonymized regional aggregates. Do not request street addresses, contact details or access to the advertiser's account. Ask where orders can be fulfilled, which regions have capacity, and what a qualified inquiry is worth.

## Reconcile geography

- Identify whether rows represent targeted locations, matched locations or physical user locations. A [matched location](https://support.google.com/google-ads/answer/2453994?hl=en) may reflect interest in a place. Do not infer an out-of-area customer from that alone.
- Request campaign ID, location ID, location level, currency, clicks, cost and mature conversions. Use a single non-overlapping geographic level. Exclude parent rollups when using child regions. Reconcile to campaign cost and carry unknown or suppressed amounts separately. If coverage exceeds the total, resolve overlapping regions first.
- Map each region to served, excluded by the business, or uncertain. Match aggregated service-address outcomes to the same cohort where possible. Keep unclassified leads separate from confirmed out-of-area leads. Calculate cost per qualified inquiry only where qualification coverage is known.
- Compare qualified cost against the advertiser's ceiling. For any region above target, show how many qualified inquiries the same spend would require at target. Use the shortfall to decide whether incomplete qualification could explain the result.
- Before proposing a restriction, inspect targeting options and evidence that customers were genuinely outside service coverage. Before expansion, verify margins, capacity and local offer availability. Give one small test with a rollback condition. Leave settings unchanged.

## Return

| Region and basis | Service status | Spend | Leads | Qualified | Unresolved | Qualified CPA | Evidence or action |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |

## Try it

> Use $google-ads-geo-performance. A repair company spent £1,000. Matched regions show North £600 with 20 inquiries and 15 qualified, South £300 with ten inquiries and three qualified. The rest of those inquiries are confirmed unsuitable. Target qualified CPA is £50. Can we cut South?

£100 has no regional assignment. North costs £40 per qualified lead and South £100. At £300 South needs six qualified inquiries, three more than observed. Check service addresses and reasons for rejection. A matched region alone cannot establish that location targeting caused the gap.

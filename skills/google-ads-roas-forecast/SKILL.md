---
name: google-ads-roas-forecast
description: Model future Google Ads purchase value, return on ad spend and contribution under explicit price, conversion and margin assumptions. Use for ecommerce sensitivity and break-even questions. Lead-count allocations and pacing are separate tasks.
---

# Put a margin behind the ROAS target

Ask for aggregate purchase data in one currency and a defined planning period. The work is a conditional model using local inputs. Never claim a guaranteed return, infer profit from attributed revenue alone or change a campaign.

## Set the basis

- Collect one row per campaign or product segment with ad spend, clicks, attributed purchases and purchase value. Confirm transaction deduplication, conversion lag, returns, tax, delivery and the basis of margin. Reconcile the selected rows to totals. Keep value assigned to lead forms separate from purchase revenue.
- If the supplied value already excludes refunds, leave it alone. Otherwise use an explicit refund assumption once. Ask for contribution margin **before** ad cost after variable costs. If unavailable, report revenue ROAS only. State exclusions such as fixed costs.
- Derive baseline CPC, purchases per click and net order value from sums. Use a click-driven cohort for the click model. Where views or other interactions are material, request a comparable basis. Leave any missing denominator unresolved.

## Model the decision

1. For each agreed scenario, compute clicks = spend ÷ CPC, purchases = clicks × purchase rate, net revenue = purchases × net order value, ROAS = net revenue ÷ spend and contribution after ads = net revenue × margin − spend. Preserve fractional expected orders. Aggregate segment revenue and spend before computing a portfolio ROAS.
2. With a positive margin, break-even ROAS = 1 ÷ margin. Required purchase rate = CPC ÷ (net order value × margin). Use the same net-value basis throughout. Express ROAS as a multiple and a percentage.
3. Keep one baseline and a defensible downside. State which assumption crosses break-even. If spend changes, ask how marginal CPC and purchase rate may change. Distinguish ad-attributed results from incremental sales.

## Return

| Scenario | Spend | CPC | Purchase rate | Orders | Net revenue | ROAS | Contribution after ads | Break-even test |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |

## Try it

> Use $google-ads-roas-forecast. Model €1,200 at €1.50 per click, €120 net per order and 40% contribution margin before ads. Test 4% and 3% purchase rates.

At 800 clicks, 32 orders yield €3,840, 3.2× ROAS (320%) and €336 after ads. With 24 orders, €2,880 yields 2.4× (240%) and a €48 loss after ads. Break-even is 2.5× at a 3.125% purchase rate. Check whether recent mature purchase rates can sustain that threshold.

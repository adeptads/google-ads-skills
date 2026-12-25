---
name: google-ads-bid-strategy
description: Choose a Google Ads bid strategy or check a CPA or ROAS target. Use when asked "target CPA or maximize conversions" or "what target should I set".
---

# Decide what the bidder should optimize

Use an offline campaign summary, the business constraint and the measurement setup. Recommend a test only. Do not connect to an account or apply bids.

## Establish the baseline

- Request campaign type, present strategy and targets, shared portfolio membership, budget, conversion cycle, primary actions and changes during the window. Get one row per campaign or one portfolio total with mature spend, conversions and conversion value in a single currency. Separate different objectives and exclude incomplete days.
- Reconcile spend and outcomes to the unsegmented total. Compute actual CPA from total cost divided by primary conversions and actual ROAS from value divided by cost. Preserve fractional attribution. Mark undefined ratios unavailable. Compare two closed windows for stability. Count conversions and list concentration in unusually large orders.
- Ask for the maximum payable cost of a qualified outcome or a minimum return. For a lead, multiply its verified close probability by allowable acquisition cost per customer. Confirm the input already allows for margin and overhead. Never infer a lead's value from its bid.

## Choose one next step

Use a conversion-count objective when outcomes are comparably valuable and measured reliably. Consider value-based bidding when transaction values or calibrated lead values differ and are consistently reported. For a reach or traffic objective, specify the desired exposure or qualified clicks directly. Hold a conversion-based change when the primary signal is broken.

Compare the requested target to realized performance. Quantify the required efficiency improvement and potential volume tradeoff. Do not assume a tighter target produces the same volume. Keep one variable under test, review after conversions mature and name the owner's volume floor and stop rule. Check [Google’s bidding guidance](https://support.google.com/google-ads/faq/10286469?hl=en) before assuming a strategy is available for a campaign type.

## Use Google's figures as context

These are Google's published figures, checked in December 2026. Show the ones that apply next to the user's own counts. The owner still decides.

| Question | What Google says |
| --- | --- |
| Enough data for target CPA? | It can start with [no conversion history](https://support.google.com/google-ads/answer/6268632?hl=en). Too low a target can mean fewer conversions. |
| Enough data for target ROAS? | Search and Shopping need [at least 15 conversions in the past 30 days](https://support.google.com/google-ads/answer/6268637?hl=en), counted "at the conversion tracking level". Other campaign types have their own minimums on that page. Values need [two or more different amounts](https://support.google.com/google-ads/answer/15099424?hl=en). |
| Enough data to judge it? | Use a period with [at least 30 conversions, or 50 for target ROAS](https://support.google.com/google-ads/answer/7065882?hl=en). |
| When to read a change? | After it settles, which takes one to two conversion cycles, read [two conversion cycles or two weeks, whichever is longer](https://support.google.com/google-ads/answer/13020501?hl=en). The Learning label lasts at most seven days, and its end doesn't prove there is enough data. |
| Limited by budget? | Since 17 August 2026 these campaigns [deliver closer to the target](https://support.google.com/google-ads/answer/17061251?hl=en). If actual CPA is below target, it can rise toward it. |

**Contested.** Some advertisers start a new campaign on Maximize Clicks and switch later. Others use conversion bidding from day one. Google says Maximize Clicks [can suit new campaigns without enough conversion data](https://support.google.com/google-ads/answer/2472725?hl=en) and also lets target CPA start with none. Give both options.

## Return

| Objective | Signal quality | Actual | Proposed constraint | Required change | Test | Stop or hold condition |
| --- | --- | ---: | ---: | ---: | --- | --- |

## Try it

> Use $google-ads-bid-strategy. Two mature months each spent £2,400 for 60 comparable leads. One in four becomes a customer and we can spend £160 per customer. The owner asks for £30 per lead with no volume loss.

Realized and allowable CPA are both £40. Sixty leads a month passes the 30-conversion reading above. A £30 target requires a 25% reduction. Test a smaller adjustment against the current strategy if the owner accepts a trial. A strict floor of 60 leads at £30 permits only £1,800 for those 60 leads. Explain why the current data cannot guarantee both constraints.

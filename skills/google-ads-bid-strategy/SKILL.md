---
name: google-ads-bid-strategy
description: Choose a Google Ads bidding strategy or evaluate a proposed CPA or ROAS target against observed economics. Use CPA diagnostics for historical changes and budget pacing for a month-end projection.
---

# Decide what the bidder should optimize

Use an offline campaign summary, the business constraint and the measurement setup. Recommend a test only. Do not connect to an account or apply bids.

## Establish the baseline

- Request campaign type, present strategy and targets, shared portfolio membership, budget, conversion cycle, primary actions and changes during the window. Get one row per campaign or one portfolio total with mature spend, conversions and conversion value in a single currency. Separate different objectives and exclude incomplete days.
- Reconcile spend and outcomes to the unsegmented total. Compute actual CPA from total cost divided by primary conversions and actual ROAS from value divided by cost. Preserve fractional attribution. Mark undefined ratios unavailable. Compare two closed windows for stability. Count conversions and list concentration in unusually large orders.
- Ask for the maximum payable cost of a qualified outcome or a minimum return. For a lead, multiply its verified close probability by allowable acquisition cost per customer. Confirm the input already allows for margin and overhead. Never infer a lead's value from its bid.

## Choose one next step

Use a conversion-count objective when outcomes are comparably valuable and measured reliably. Consider value-based bidding when transaction values or calibrated lead values differ and are consistently reported. For a reach or traffic objective, specify the desired exposure or qualified clicks directly. Hold a conversion-based change when the primary signal is broken.

Compare the requested target to realized performance. Quantify the required efficiency improvement and potential volume tradeoff. Do not impose a universal minimum count or assume a tighter target produces the same volume. Keep one variable under test, review after conversions mature and name the owner's volume floor and stop rule. Check [Google’s bidding guidance](https://support.google.com/google-ads/faq/10286469?hl=en) before assuming a strategy is available for a campaign type.

## Return

| Objective | Signal quality | Actual | Proposed constraint | Required change | Test | Stop or hold condition |
| --- | --- | ---: | ---: | ---: | --- | --- |

## Try it

> Use $google-ads-bid-strategy. Two mature months each spent £2,400 for 60 comparable leads. One in four becomes a customer and we can spend £160 per customer. The owner asks for £30 per lead with no volume loss.

Realized and allowable CPA are both £40. A £30 target requires a 25% reduction. Test a smaller adjustment against the current strategy if the owner accepts a trial. A strict floor of 60 leads at £30 permits only £1,800 for those 60 leads. Explain why the current data cannot guarantee both constraints.

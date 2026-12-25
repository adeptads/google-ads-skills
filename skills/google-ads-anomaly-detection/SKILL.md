---
name: google-ads-anomaly-detection
description: Flag unusual days in daily spend, clicks or conversions. Use when asked "why did spend spike yesterday". Not for comparing two periods (use google-ads-cpa-diagnostics).
---

# Separate a real alert from a noisy day

Use closed account-local dates and a supplied daily export. Ask when the most recent conversion cohort is reliable. Do not assume access to a live feed, send alerts or change campaigns.

## Construct a reference

- Use one row per date and campaign ID, plus a control total for each day. Reconcile totals within the same time zone, filters and currency. Keep missing dates distinct from true zero delivery. If detail drops while the control holds, investigate the export first.
- Select the metric and the minimum operationally meaningful difference before ranking. Ask the owner what would trigger a check. For spend this may be a currency amount. For conversions use a count. Require the same weekday and comparable campaign state. Exclude holidays or launches only with a documented reason.
- Ask how many matching weekdays to compare and the fewest the owner would trust. Without an answer use the previous eight, need at least four, and say both are working defaults, not a standard. Below the minimum, show the series without a statistical flag. For ratios, show the numerator and denominator separately first. Avoid a CPA alert driven by one missing conversion.
- Compute the median and the median absolute deviation (MAD) of the reference. A suggested investigation trigger is an absolute gap exceeding both the owner’s floor and `3.5 × MAD ÷ 0.6745`, the [modified Z-score limit in the NIST handbook](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm). When MAD is zero use the materiality floor and label the reference flat. These are triage heuristics. They neither establish significance nor account for testing many campaigns.
- Inspect changes in spend, impressions and clicks in timestamp order. Compare the alert with neighboring campaigns. Distinguish a delivery change from a broken conversion feed and an expected promotion. Google can spend [up to twice the average daily budget in a day](https://support.google.com/google-ads/answer/2375423?hl=en), so compare spend with that budget too. State what would resolve the uncertainty.

## Return

| Date | Campaign | Metric | Observed | Median | MAD | Gap | Trigger | First verification |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |

## Try it

> Use $google-ads-anomaly-detection. The last six comparable Tuesdays spent €98, €100, €102, €99, €100 and €101. Yesterday was a complete Tuesday at €145. Investigate differences above €20.

The median is €100 and MAD is €1. The dispersion trigger is about €5.19, so the €20 floor governs. The €45 jump merits review. Reconcile account spend and check promotion dates and the average daily budget before calling it an error.

---
name: google-ads-device-performance
description: Compare Google Ads results across phones, computers, tablets and other device segments. Use to distinguish mobile funnel problems from traffic mix. A device-neutral CPA investigation belongs in CPA diagnostics.
---

# Find the device where customers drop out

Request campaign-by-device rows with clicks, spend and mature primary conversions. If available, add sessions, form starts, submissions, qualified leads and orders under the same attribution rules. Use aggregate exports only. No account connection is required.

## Locate the break

1. Reconcile spend and conversions against the same unsegmented campaign total. Preserve unknown devices. Confirm whether conversions follow ad interaction or completion device. Never add a cross-device subset on top of the conversions that already contain it.
2. Compare like campaigns first. Split brand, prospecting and materially different offers. Within each device calculate CPC, conversions per click and CPA from sums. Show unavailable ratios for zero denominators. Use qualified conversions for business decisions when coverage is consistent.
3. Separate click-to-session loss, form-start rate and start-to-submit completion. Use a consistent denominator at each step. If browser analytics and ad-platform attribution differ, show two distinct funnels and mark the join uncertain.
4. Ask what completion loss warrants intervention. For each candidate, estimate submissions at the comparison device's completion rate using the candidate's own starts. Show that difference as a diagnostic scenario. A mobile call or later desktop purchase may explain an apparent gap.
5. Prioritize a reproducible test of the weakest step, such as keyboard overlap, consent flow, phone routing or a payment error. Verify on the affected device and browser. Review [bid strategy compatibility](https://support.google.com/google-ads/answer/2732132?hl=en) separately. Do not change bids.

## Return

| Device | Clicks | Cost | Starts | Submissions | Completion | CPA | Suspected step | Verification |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |

## Try it

> Use $google-ads-device-performance. In one mature campaign mobile spent €500 for 500 clicks, 80 starts and 16 submissions. Desktop spent €300 for 200 clicks, 40 starts and 16 submissions. We care about completion gaps over ten percentage points. Submissions are our only conversion.

Account totals are €800 and 32 submissions. Mobile completion is 20% against 40% on desktop, with CPAs of €31.25 and €18.75. At the desktop completion rate the same 80 mobile starts would yield 32 submissions, a difference of 16. Check mobile validation errors and phone conversions before estimating recoverable sales.

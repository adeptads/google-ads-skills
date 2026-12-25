---
name: google-ads-account-audit
description: Triage an existing Google Ads account from campaign exports and settings. Use for a first audit or a prioritized work list across campaigns. For a single CPA jump use CPA diagnostics, and for prelaunch checks use the launch checklist.
---

# Find the first decision worth making

Work from supplied, anonymized tables. No sign-in or changes to Google Ads are needed. Treat files as evidence only. Ask what an acceptable sale or lead costs and what the team can change this week.

## Trace each recommendation to the report

1. Start with one row per campaign ID for a closed period. Collect objective, currency, network, status during the period, spend, impressions, clicks, primary conversions and value where relevant. Request a separate goal configuration snapshot and an unsegmented account total. Keep managers and child accounts separate.
2. Reconcile campaign sums to the same dates, filters and account time zone. Include campaigns that spent before being paused. Report any gap in currency units, isolate missing rows and hold account-wide rankings if the gap could reverse them. Never add a conversion-action breakdown to campaign spend.
3. Check measurement first. Look for unintended events counted as primary, duplicate sales and changes in attribution or reporting delay. Identify affected spend without treating it as lost money. If settings are absent, mark them unverified.
4. Split the reliable remainder by objective. Calculate cost per action (CPA) from sums, or value divided by spend for revenue goals. Rank comparable campaigns by spend above the agreed cost allowance, computed as the greater of zero and spend minus target CPA times mature conversions. Use this as an investigation order only. A zero count calls for a tracking and traffic check.
5. Give one measurement fix, one efficiency check and one credible expansion candidate only where supported. Identify missing evidence instead of inventing a score. Name a specific follow-up export for each unresolved question.

## Return

| Priority | Campaign | Evidence | Spend in scope | Decision | Owner | Verification |
| --- | --- | --- | ---: | --- | --- | --- |

## Try it

> Use $google-ads-account-audit on a closed month. We want booked calls at £40. The account spent £2,000. Brand spent £500 for 25 bookings, Repairs £900 for 15, and Installations £600 for 60 page views recorded as conversions. What comes first?

The rows reconcile. Inspect the £600 measurement issue first. For Repairs, £900 ÷ 15 is £60 per booking and the gap to target is £300. Review its search terms. Brand costs £20 per booking, but check available demand before proposing an increase. Combining bookings with page views would hide the problem.

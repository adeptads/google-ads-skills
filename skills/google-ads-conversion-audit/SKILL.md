---
name: google-ads-conversion-audit
description: Diagnose discrepancies between real business outcomes, Google Ads conversions and analytics events. Use for signup tracking, duplicate tag or import paths, missing attribution and validation plans. This is a read-only audit.
---

# Follow a conversion from intent to confirmation

Ask which business event should count, what identifies it uniquely, and which source proves it happened. For a signup, agree whether that means a newly committed account or later verification. A trial button click, successful login to an existing account and a checkout page view are different events.

## Reconcile the evidence

1. Gather a sanitized event timeline, backend outcome counts, tag or import configuration, conversion action names, primary status, counting settings and report dates. Record each time zone, attribution model, conversion window and expected reporting delay. Use aliases or opaque event IDs. Keep customer data and raw advertising identifiers out of the report.
2. Trace eligible visits through consent, any cross-domain redirect, registration success, analytics event, ad conversion send, acceptance and reporting. Distinguish a request sent from one accepted or credited. Use missing, ineligible and unknown as separate states. Do not infer an ad click from a campaign label or invent a missing click ID.
3. Compare unique confirmed outcomes to unique event IDs by action. Inspect refreshes, retries and parallel browser or server sends. The same incident may reach both a direct Google Ads tag and an imported analytics action. A shared ID cannot be assumed to deduplicate across actions. Check [Google's transaction ID guidance](https://support.google.com/google-ads/answer/6386790?hl=en) and the actual delivery method.
4. Reconcile like periods. Distinguish interaction-date reporting from conversion-date reporting, first-touch acquisition from credited conversions, and fresh cohorts from mature ones. Where attribution is modeled or fractional, keep aggregate credit separate from event counts. Leave any residual unexplained until there is evidence.

## Design a controlled test

Prefer an isolated test environment and a capture sink with live conversion delivery disabled. Never create production signups, fabricate ad interactions or replay conversions to diagnose a mismatch. If only historical data is supplied, return the following as an unexecuted test plan.

| Synthetic path | Expected business outcomes | Expected tracking evidence |
| --- | ---: | --- |
| Click trial and abandon | 0 | Intent event only |
| Submit invalid registration | 0 | No signup success |
| Confirm one new account with an eligible test attribution fixture | 1 | One distinct success ID and one eligible simulated send |
| Reload or retry that confirmation | 0 additional | Same outcome ID, no additional credited result |
| Confirm an organic signup | 1 | Signup retained, no invented paid attribution |

Check the documented consent behavior separately. Do not bypass restrictions to make totals agree.

## Return the audit

Use **Cohort | Confirmed outcomes | Distinct tracked IDs | Send attempts | Accepted | Credited | Known reason | Unexplained** and **Failure stage | Evidence | Proposed fix | Control | Retest**. Mark unobserved stages unknown. Prioritize the first point where counts diverge.

> We observed 12 trial clicks, five new accounts and six signup events. Four accounts had eligible Google Ads visits. Why doesn't Ads show five?

Suppose one account produced two identical success IDs after refresh, and the fifth account came from an organic visit. Six events reconcile to five distinct accounts. Only four have observed ad eligibility. If three were accepted and the fourth has no delivery receipt, investigate that missing receipt first. The duplicate event does not establish a duplicate credit. Keep the credited count unknown until the mature Ads report is available.

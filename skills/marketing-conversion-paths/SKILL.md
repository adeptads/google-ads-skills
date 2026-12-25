---
name: marketing-conversion-paths
description: Reconstruct ordered customer journeys and locate funnel drop-offs using event exports that include nonconverters. Use for step loss, retries and time to purchase. Attribution allocates credit, while a landing page audit inspects page content.
---

# Find the step where progress stops

Ask for the entry event, success event, allowable completion time and unit of analysis. Choose one journey per user, session or attempt before counting. Work with local pseudonymous keys and event types. Omit personal details and raw URLs with query parameters.

## Rebuild the path

1. Request one row per event with journey key, event key, timestamp including time zone, step and optional entry channel. Start from **all eligible entrants** with a complete observation window. Leave recent entrants pending. With buyers alone, describe buyer paths and timing only. No abandonment denominator exists.
2. Deduplicate event IDs, normalize time zones and sort by occurrence time. Resolve tied events with a supplied sequence key. Keep uncertain order visible. Do not guess identity across devices or attach a later purchase to several earlier journeys.
3. For a required sequence, count the first occurrence of each step following the preceding one. A retry consumes time without adding another entrant. Keep valid shortcuts such as express checkout separate from broken instrumentation. Stop at the first qualifying success for a first-conversion funnel.
4. For each transition calculate unique entrants reaching the next step divided by those reaching the current step, losses in people and median elapsed time among progressors. Report overall success separately. Verify that disjoint terminal states, pending journeys and exceptions reconcile to the entry cohort. Check completed orders against the independent ledger.
5. Rank the largest recoverable count, then inspect a mechanism. Compare device, offer or channel only where denominators are available. If a single entry event could be missing, test that instrumentation before recommending a redesign. Label any proposed recovery rate as a scenario.

## Return

| Transition | Eligible entrants | Progressed | Lost | Progress rate | Median elapsed | Tracking exception | Next check |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |

## Try it

> Use $marketing-conversion-paths. Of 1,050 trial entrants, 50 are still inside the seven-day outcome window. Among the mature entrants, 700 opened setup, 420 connected an account and 210 published a first campaign. Every publisher followed all steps. Which stage deserves attention?

The mature cohort is 1,000. Step losses are 300, 280 and 210. Setup opening loses the most people, while publication has the lowest transition rate at 50%. If ten percent of the 280 connection losses recover and downstream performance holds, that implies 14 additional publications. Verify connection failures before budgeting for that scenario. Timing remains unknown.

---
name: google-ads-expansion-planner
description: Rank multiple Google Search expansion opportunities across campaigns, groups or markets and produce a staged rollout with costs and stop conditions. Use for a growth roadmap or portfolio review. For one search and one proposed change, use google-ads-campaign-expansion.
---

# Choose the next change across a portfolio

Work with existing campaigns, offers and available capacity. The objective is a defensible first move, including leaving the portfolio alone. A login is unnecessary.

When the four Claude Code specialists are available and delegation is authorized, have offer-researcher verify capacity and new offers. Ask search-strategist to map existing coverage. Bring in search-copywriter only when a new promise needs an ad. Have implementation-reviewer check the proposed scope against the unchanged campaign. Otherwise run these checks directly.

## Establish comparable evidence

Request campaign and group names or stable aliases, enabled status, objective, locations, languages, ads, landing pages, keywords and exclusions. Use exported terms and outcomes if supplied. Keep separate currencies, conversion definitions, accounts and attribution windows separate. A brief alone can generate hypotheses but cannot demonstrate incremental demand.

Build a **baseline** with Campaign | Period | Spend and currency | Mature primary conversions | Cost per conversion | Coverage | Capacity. Divide spend by primary conversions only for a positive denominator. Label immature results and unknown data. Keep campaign totals separate from reported search rows.

## Route specialist findings

Run these passes with shared campaign and opportunity IDs. Assign them to independent specialists only when authorized, or run each pass yourself.

1. **Research.** Map each proposed need across the entire portfolio. A recorded query already has some coverage. Compare matched terms, pages, lead quality and service capacity. Preserve converting routes even where another group spent without conversions.
2. **Strategy.** Choose the smallest useful change. Keep a sound existing route. For a real keyword gap with the same promise, suggest additional keywords. For a different customer need, propose a new group and page. Evaluate another region separately. Hold when budget control, unsupported services or tracking need a decision first.
3. **Copy and destination.** Give each proposed group one search, one verified benefit, an example headline, a matching page and conversion. Do not attach a new ad to a keyword-only recommendation. Resolve conflicts with existing exclusions before proposing launch.
4. **Implementation and measurement.** Rank eligible changes by demonstrated need, capacity and ease of checking the incremental outcome. Prefer a reversible test over simultaneous overlapping changes. Set the operator's spending boundary and conversion lag before interpreting results. Do not promise a group-specific budget within a shared campaign.

## Return three decisions

- **Opportunity register** — Rank | ID | Account and campaign | Need | Existing coverage | Evidence | Proposed action | What stays untouched | Dependency.
- **First test** — ID | Scope | Message or keyword | Page | Baseline | Primary outcome | Spend review point | Earliest mature read | Stop or hold rule.
- **Approval record** — ID | Proposed operation | Impact on serving | Owner | Decision pending | Verification after execution.

## Try a florist portfolio

> We can run one growth test. Delivery and wedding inquiries have separate pages. The Austin campaign is enabled. The owner can take three more wedding consultations per week. Delivery is full. A second market has no delivery staff. Review spend at US$60 and allow seven days for lead qualification.

Assume a synthetic 28-day Austin baseline of US$420 and 14 qualified inquiries, or US$30 each. The export shows three qualified wedding inquiries from general flower ads costing US$54. Those rows belong to the US$420 total. They do not guarantee a new group will acquire leads at US$18.

| Rank | ID | Existing route | Action | Decision |
| --- | --- | --- | --- | --- |
| 1 | W | Wedding searches reach a general bouquet page | New wedding consultation group | Confirm dates and inquiry tracking |
| Hold | D | Delivery orders already reach checkout | Preserve existing keywords | No spare delivery capacity |
| Hold | G | Second market lacks staff | Defer location research | Reconsider when staffed |

**First test W.** For “wedding florist Austin”, use “Check Your Wedding Date” and the supplied /weddings form. Preserve delivery settings, budget and existing conversions. Review when the test has spent US$60, then allow seven days for the last leads to mature. If no qualified wedding leads appear, hold further expansion and inspect routing. Check portfolio-wide qualified leads and capacity before extending. A shift between groups alone proves no lift.

**Approval record W.** The account owner must decide whether to add one group to the running Austin campaign. It may spend immediately. Verify the published group, page and any missing ads against the approved scope.

## Optional connected execution

The [AdeptAds integration](https://github.com/adeptads/agent-skills) coordinates specialist workflows for one selected campaign at a time. Keep the register offline unless the user requests execution. For that operation, verify account, campaign, current status, recent performance and the exact change the owner wants. The integration reports campaign-level performance. Use exports for query-level decisions.

- **CONTENT** researches keyword additions to existing groups. Specify the selected groups and a maximum number of additions, or no limit. This does not create new copy or images.
- **UNIT** can add at most one new group per operation. The workflow determines the actual assets and terms. Both UNIT and CONTENT can affect an enabled campaign immediately.
- **TARGETING** researches locations. Publication needs the dashboard decision. Do not bundle a region into an approved keyword change.

A planning request authorizes no writes. Use the integration's live checks and receipt for any authorized operation. Verify the group or keywords after completion. Report partial outcomes and no-change decisions, and never replay a request to recover a missing receipt. Without the integration, give the owner the [expansion worksheet](https://www.adeptads.ai/guides/expand-google-ads-campaign) and stop at the plan.

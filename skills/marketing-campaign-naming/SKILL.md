---
name: marketing-campaign-naming
description: Design a consistent campaign naming convention and a reversible, ID-based rename crosswalk for advertising accounts. Use for taxonomy migrations, customer handoffs and reporting cleanup. Produces a plan without renaming live assets.
---

# Make campaign names readable without breaking identity

Ask for a dated export with platform, account ID, entity type, entity ID, parent ID where relevant, exact current name and the dimensions needed for reporting. Preserve leading zeros and the original spelling. Get the existing naming rules, valid values, length limits, required downstream labels and active naming dependencies. Use aliases for work shared outside the team.

## Design the smallest useful taxonomy

1. Start from the reporting questions. Choose stable dimensions in a fixed order. A Search team might use market-language, channel, offer, outcome and audience. Keep daily spend, current bid, owner and delivery state in separate fields when they change frequently.
2. Make an explicit dictionary of accepted codes and source fields. Choose a delimiter that cannot occur inside a token, define case and escaping, and record a version. Keep language and country distinct. Treat unknown dimensions as open questions. Never infer a market from account currency alone.
3. Build the identity key from platform, account ID, entity type and entity ID. Include parent IDs where the platform scopes identifiers to parents. Resolve missing or duplicate keys before deciding any rename. The same visible name can belong to multiple entities.
4. Generate proposed names, check valid characters and length for the destination, then test collisions within the chosen reporting scope after case folding. Preserve meaningful differences. For otherwise valid collisions use a stable discriminator from the dictionary or an approved ID suffix. Never truncate away the distinguishing token.

## Deliver an auditable migration

Return **Dimension | Source | Allowed codes | Unknown rule** and **Version | Snapshot time | Platform | Account ID | Type | Parent ID | Entity ID | Original name | Proposed name | Decision | Dependency**. Decisions are keep, rename or hold. Reconcile every source row and compare before/after spend aggregated by identity. Report unmatched joins and prevent many-to-many inflation. Test filters, scheduled reports, URL parameters, rules and dashboards that parse campaign names.

Produce an inverse table with **Identity key | Expected current name | Restore name | Batch**. Reverse only confirmed changes by the same key, using the exact original value. If the current name differs from the expected value, stop that row for review. Keep the snapshot. An approved mapping is not permission to mutate accounts.

## Try it

> Two Google Ads campaigns in account 0042 are both called “Spring”. Campaign 007 sells US English bike repairs. Campaign 008 sells Canadian French bike repairs. Both seek leads. Propose a reversible naming scheme.

Use market, language, channel, offer and goal. Keep IDs as text.

| Account | Campaign ID | Original | Proposed | Decision |
| --- | --- | --- | --- | --- |
| 0042 | 007 | Spring | US_EN_SEARCH_BIKES_LEADS | Rename |
| 0042 | 008 | Spring | CA_FR_SEARCH_BIKES_LEADS | Rename |

Join historical reports by ID, never by “Spring”. If a legacy dashboard selects exactly “Spring”, hold rollout until its replacement filter includes both IDs. For campaign 007, restore “Spring” only if the confirmed current name is still US_EN_SEARCH_BIKES_LEADS. A concurrent change to “Summer” needs separate review.

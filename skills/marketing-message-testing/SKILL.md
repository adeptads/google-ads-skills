---
name: marketing-message-testing
description: Design a controlled test of two marketing messages or assess completed variants against a predefined outcome and quality threshold. Use marketing-customer-research for discovering angles and marketing-landing-page-audit for diagnosing a single untested path.
---

# Choose a message using qualified outcomes

Ask for one buyer segment, two supported claims, the channel, assignment unit, traffic split, baseline, smallest useful lift, primary outcome, delay to qualification and guardrails. For results, require dates and unique eligible units, conversions and qualified outcomes per variant. If only totals for unrelated campaigns exist, describe the difference without declaring a winner.

1. State the hypothesis and change one promise. Hold offer, placement, audience, budget rules, destination and measurement fixed. Use mutually exclusive randomized groups where feasible. Keep translated versions within their own language cohorts.
2. Before launch, define the denominator, minimum business effect, guardrail boundaries, sample target and stopping rule. Establish the statistical method and uncertainty threshold up front. If baseline or power inputs are missing, request them. Avoid daily winner selection.
3. Check assignment imbalance, duplicated units, tracking changes and incomplete qualification windows. Reconcile funnel counts within each group. Use eligible assigned units for the primary rate. Report absolute percentage points and relative change only when the baseline is nonzero.
4. Hold invalid or immature comparisons. Reject a variant that breaches an agreed guardrail. Promote only when the planned test clears the decision threshold and guardrails. Otherwise record uncertainty and design one follow-up. Never change a live ad.

| Variant | Eligible | Signups | Qualified | Qualified rate | Difference vs A | Guardrail | Decision |
|---|---|---|---|---|---|---|---|
| A, faster setup | 1,000 | 80 | 40 | 4% | Baseline | 50% of signups qualify | Keep |
| B, less manual grouping | 1,000 | 110 | 33 | 3.3% | −0.7 pp | 30% qualify | Reject |

**Try it** — “Should we switch to message B after the full qualification window?” With a pre-agreed 40% minimum signup quality, B fails despite 30 more signups. The observed primary rate fell 17.5% relative to A. The guardrail alone resolves this example without a significance claim.

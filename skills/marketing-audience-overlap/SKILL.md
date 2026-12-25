---
name: marketing-audience-overlap
description: "Estimate pairwise audience duplication from aggregate reach for two ad sets and their union. Use for overlap, not conversion deduplication or frequency trends."
---

# Quantify duplicated reach without identifying people

Ask for platform-reported unique reach A, B and combined A∪B with exactly those two sets, dates, region, identity definition and filters. Ask for objective, exclusions and buying stage. Work only with aggregate counts. If the combined number is missing, give bounds instead of inventing overlap.

## Work through the decision

1. Check max(A,B) ≤ union ≤ A+B. For rounded or modeled counts, report uncertainty and request consistent reporting precision if the inequality fails. Do not silently clip.
2. Intersection = A+B−union. Report intersection / A, intersection / B and intersection / union. When the union is missing the feasible intersection is zero through min(A,B), unless a known universe tightens the lower bound.
3. Compare the share of the smaller set reached elsewhere to the buyer’s overlap tolerance. Separate prospecting from intentional nurture. A shared audience alone cannot establish auction pressure or wasted spend.
4. For unintended overlap, propose a controlled split with a shared primary KPI and a combined-reach check. For a customer acquisition campaign, ask how existing customers are currently handled. Never upload or construct audience lists.

## Deliverable

Return one pair table with A, B, union, shared reach, both directional shares, purpose, verdict (intentional / investigate / unknown) and one measurement to request. Do not extrapolate a union of three sets from pairwise estimates.

## Try it

> Set A reached 8,000, B reached 3,000 and together they reached 9,500. Our tolerance for two prospecting sets is 40% of the smaller one.

Shared reach is 1,500, or 18.75% of A and 50% of B. Investigate the pair. Do not tell the buyer that half of B’s budget was wasted.

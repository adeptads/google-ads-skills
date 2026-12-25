---
name: google-ads-experiment-plan
description: Design a Google Search campaign experiment for a proposed ad, page or targeting change. Use before testing to select a comparison, primary outcome, guardrails and decision rule. For reporting completed periods use a performance report.
---

# Plan a test that can change a decision

Identify the question, intended audience, active control, proposed change, acceptable spend, conversion delay and definition of a qualified outcome. Request the baseline numerator, denominator and time span. A rate without its exposure count cannot establish the available evidence.

## Define the comparison before reading results

- Choose one change, its mechanism and the decision a result would alter. Specify a primary metric and unit of analysis. Define a practical improvement in business terms, including whether it is absolute or relative.
- Use a concurrent randomized split where the account and campaign support it. Specify which traffic is eligible, the assignment unit, split and shared settings. Avoid overlapping changes to bids, budget, geography or tracking. If using a historical comparison, list confounders and label it observational.
- Set a minimum duration spanning relevant business cycles, exposure requirement, conversion maturity window and safety limits with the owner. For a statistical claim, require a defensible sample calculation using the actual design, baseline, minimum detectable change and error targets. Do not infer significance from a percentage difference or stop early at a favorable result.
- Predefine **adopt**, **keep control**, **inconclusive** and **stop for safety**. Treat broken tracking or spend beyond authority as separate from evidence of performance. Never start the test or apply a winner here.

Return **Hypothesis | Control | Variant | Assignment | Frozen settings | Primary metric and denominator | Minimum worthwhile effect | Guardrails | Read date | Decision rule**. Add missing feasibility inputs. See [Google's experiment guidance](https://support.google.com/google-ads/answer/7281575/test-with-confidence-in-google-ads-google-best-practices).

## Try it

> A repair shop saw 20 qualified leads from 400 clicks. Test a shorter booking form. An extra qualified lead per 100 clicks matters. Qualification takes seven days.

The baseline is 5%. The target is 6%, a gain of one percentage point or 20% relative. Keep the same traffic source and offer. Randomly assign eligible visitors consistently across repeat visits and account for repeated observations in analysis. Preserve the existing lead definition and monitor missed appointments. Wait at least seven days after the final exposure before reading the cohort. If a variant delivers 23 leads from 400 clicks its 5.75% misses the practical threshold. Keep the control pending a properly sized read. Do not claim the shorter form failed.

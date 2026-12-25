---
name: marketing-ab-test-analysis
description: Analyze a completed randomized marketing A/B test from assignment counts and outcomes. Use to estimate lift, uncertainty and a decision against a predefined rule. Google Ads experiment planning designs future tests, and nonrandom before-and-after comparisons require descriptive reporting.
---

# Read the result against the original decision rule

Use the original plan and local aggregate counts, without launching a test or applying a winner. Request the assignment unit, expected split, eligibility, test dates, planned sample or stopping rule, primary metric, confidence level, minimum worthwhile effect and harm limits. Mark any rule selected after seeing results as exploratory.

## Validate the experiment

1. Reconcile eligible units to assigned groups, exclusions and the source system. Check the observed assignment split against the planned ratio using a suitable goodness-of-fit or exact test. Investigate an unexplained [sample ratio mismatch](https://learn.microsoft.com/en-gb/xbox/playfab/live-service-management/game-configuration/experiments/experimentation-keys) or selective missing outcomes before interpreting lift.
2. Check that units remain in their assigned arm and have equal time for outcomes to mature. Keep assigned nonbuyers in the denominator. Repeated sessions by one randomized person are not independent assignments. Separate tracking failures, contamination and safety stops from ordinary statistical uncertainty.
3. Confirm that repeated interim looks, multiple variants, clustered assignments or co-primary metrics received the planned adjustment. If the required data or method is unavailable, give descriptive results and explain which inference is blocked.

## Estimate and decide

For two independent arms with one binary outcome per unit and a fixed read, divide converted units by all eligible assigned units. Report variant minus control in percentage points and relative lift against a nonzero control. Use a [two-proportion difference interval](https://www.statsmodels.org/v0.12.2/generated/statsmodels.stats.proportion.confint_proportions_2indep.html), such as Newcombe’s Wilson-based method with the variant first. Do not use separate intervals’ overlap as the test.

For revenue per person request unit-level variance or suitable resampling inputs. Counts alone cannot establish revenue uncertainty. Apply the prespecified practical rule and guardrails independently. A minimum detectable effect used to plan sample size is not automatically the adoption threshold. Avoid extending the test solely to chase significance.

## Return

| Arm | Assigned | Converted | Rate | Absolute difference | Relative lift | Interval and method | Guardrails | Decision |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |

## Try it

> Use $marketing-ab-test-analysis. A completed fixed-horizon 50/50 test assigned 10,000 unique people per arm. A converted 500 and B converted 600 once each. All outcomes are mature and guardrails passed. Adopt B only if the lower bound of the two-sided 95% interval exceeds +0.5 percentage points.

A converted 5% and B 6%. The observed gain is one percentage point, or 20% relative. The Newcombe 95% interval for B minus A is approximately +0.37 to +1.63 percentage points. The lower bound exceeds zero but falls short of the agreed +0.5 threshold. Retain A for now. The minimum business benefit remains uncertain.

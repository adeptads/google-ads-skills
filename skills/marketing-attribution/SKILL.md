---
name: marketing-attribution
description: Reconcile competing conversion counts and compare how marketing channels receive credit for the same orders. Use when ad platforms disagree with analytics or CRM totals. Conversion path analysis follows event sequences, while channel mix addresses future spend.
---

# Account for every sale before dividing credit

Use a local anonymized order ledger and touchpoint export. Do not request emails, raw click identifiers or personal profiles. Ask which completed event matters, how refunds and repeat orders count, which time zone defines a reporting day and which attribution rule the business uses.

## Reconcile the ledgers

1. Anchor the cohort on completed conversion dates. Deduplicate by stable order key and account. For acquisition reporting distinguish the first eligible customer order from subsequent purchases. Use a consistent net revenue and currency basis. List excluded, refunded and unresolved records.
2. Request a local order key, ordered eligible touch times, channel, touch type and conversion time. Identify whether each comparison system uses interaction date or conversion date. Align the [credit lookback window](https://support.google.com/analytics/answer/16291704?hl=en), treatment of direct visits, views, modeled conversions and consent gaps. Preserve modeled aggregates separately from deterministic matches.
3. Join eligible touches occurring at or before each conversion within the declared window. Count orders claimed by more than one platform and those claimed by none. With aggregate-only counts, report the difference and the missing linkage. A difference alone cannot reveal overlap.
4. Assign one unit of credit per order under each model. Compare first eligible touch with last eligible touch using identical eligibility rules. For linear credit explicitly decide whether repeated touches receive multiple shares. Preserve an unknown bucket when no eligible touch exists. Apply identical weights to each order's own net revenue.
5. Check that totals of credits and credited revenue return to the ledger under every model before rounding. Name the channels whose credit changes most. Explain that a shift in credit does not measure incremental lift.

## Return

| Channel or unknown | Platform claims | First-touch orders | Last-touch orders | Credit shift | Net revenue by model | Caveat |
| --- | ---: | ---: | ---: | ---: | --- | --- |

## Try it

> Use $marketing-attribution for four €100 orders. A went from Social to Search, B used Search alone, C used Social alone and D has no eligible touch. Each platform claims every order it touched. All touches were eligible clicks.

Search and Social each claim two. Four total claims happen to equal four actual orders, yet A is claimed twice and D is unmatched. First touch gives Social two orders, Search one and unknown one. Last touch gives Search two, Social one and unknown one. Both reconcile to €400. The €100 shift reflects the credit rule.

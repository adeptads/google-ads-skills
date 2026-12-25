---
name: google-ads-negative-keywords
description: Check a list of negative keywords against searches you want to keep. Use when asked "will this negative block good traffic". Not for finding bad searches in a report (use google-ads-search-terms).
---

# Check who an exclusion could block

Ask for the proposed negatives, the intended scope, irrelevant examples and buyer searches that must remain eligible. Include converting queries, valuable services and relevant brand terms in the protected set. A high-cost row without a conversion is a reason to review the search. Check the same search across groups, whether recent leads have had time to register and whether hiring, support or training is a goal.

> We sell bouquets, not recruiting services. Compare excluding “florist” and “florist jobs” against “wedding florist”, “florist jobs near me” and “weekend florist jobs”.

## Test the actual match type

Use [Google’s Search negative keyword rules](https://support.google.com/google-ads/answer/2453972?hl=en) to compare each candidate with every supplied search in scope.

- Negative exact `[florist jobs]` covers those words in order without additional words.
- Negative phrase `"florist jobs"` also covers “weekend florist jobs” and “florist jobs near me”.
- Negative broad `florist jobs` can cover both words in a different order or with intervening words.

Do not assume automatic expansion to synonyms or plural forms. Flag punctuation, unusually long queries and ambiguous word boundaries for platform review. Different campaign types can use different exclusion rules.

## Return the smallest defensible proposal

Show a row for each candidate with match type, scope, unwanted matches, protected matches and the decision. Quote at least one actual search for each conflict. With no protected examples, say the conflict check is incomplete. If calculating spend, deduplicate overlapping matches by source row and label the amount as historical spend under review.

For a delivery florist that does not recruit through the campaign, `florist` would block “wedding florist”. Hold it. Consider `"florist jobs"` for the two job searches above, then check whether another group is actively hiring. If so, narrow the scope. Present a draft and leave changes to the advertiser.

The [negative keyword generator](https://www.adeptads.ai/tools/google-ads-negative-keyword-generator?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=negative-keywords) lets a reviewer compare unwanted searches and protected terms side by side.

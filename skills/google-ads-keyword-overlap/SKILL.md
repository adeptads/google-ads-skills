---
name: google-ads-keyword-overlap
description: Diagnose possible duplicate keywords and overlapping Google Search routes using keyword lists, settings and matched queries. Use to decide which routes to keep, consolidate or investigate. This is separate from generating exclusions.
---

# Diagnose overlap without deleting good coverage

Use campaign, group, keyword, match type, status, destination and any location, audience, language or timing constraints. A search terms export with triggering keywords upgrades the evidence. Keep accounts separate and retain source row IDs.

## Compare three layers

1. **Text.** Make a comparison key using normalized Unicode, case and repeated spaces. Preserve original text, accents, numbers, word order, brand names, qualifiers and match type. Read match syntax from a known export format. Keep positive and negative criteria in separate sets.
2. **Eligibility.** Compare serving windows, locations, networks, audience restrictions and exclusions. Distinguish a paused fallback or a different market from an eligible duplicate. Unknown settings produce a review item.
3. **Observed routing.** Pair search rows by query, market, time range and conversion definition. A query appearing under different keywords shows shared historical coverage. It does not prove simultaneous auction competition or cost inflation. Similar meanings without observations remain hypotheses.

Recommend **consolidation review** only when role, controls and destination coincide. For different actions or pages, preserve the useful distinction. Before retiring any route, identify unique converting searches, match coverage and the proposed replacement. Keep rows intact until an owner approves a change.

Return **Pair IDs | Original terms and match types | Comparable scope | Evidence class | Unique conversions at risk | Proposed owner | Decision | Missing check**. Use unknown for absent performance data.

## Try it

> Compare [boiler repair] in two cities with “boiler repairs” in the first city. A qualified parts-and-labour inquiry came from the phrase keyword.

If city targets do not intersect, retain both exact keywords. The phrase keyword is a possible overlap in the first city. Identify whether the inquiry could still reach its service page after consolidation. With no matched-query history for the exact term, keep the phrase route and request the comparison export.

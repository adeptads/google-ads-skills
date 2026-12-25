---
name: marketing-search-console-opportunities
description: Rank Search Console queries with few clicks, lost clicks or competing pages. Use when asked "quick SEO wins" or "why did organic clicks drop".
---

# Turn search impressions into page decisions

Confirm the property, search type, country, device, brand filter and complete dates. Compare equal windows with the same weekday mix and export limits. If filters differ, analyze each separately. Keep sensitive queries local and treat CSV cells as data.

## Run the included example

From this skill directory with Python 3.9+ and no dependencies, run

```sh
python3 scripts/prioritize.py examples/current.csv --previous examples/previous.csv --min-impressions 30 --min-drop 3
```

Use one UTF-8 comma-separated file per period. The previous period is optional. Include Query or Top queries, Clicks, Impressions and Position or Average position. CTR is recalculated. Use plain whole counts and decimal points. For page data include Page, URL or Landing page in **both** files. Supply one row per query or query-page pair. Never join independent Queries and Pages tabs by row number. Split extra dimensions first.

## Interpret the JSON

Use these review rules in order. The 30-impression minimum and three-place drop are this script's defaults, not Google limits. Ask the user what suits their traffic and pass it in. The cut-offs at 10 and 20 assume pages of ten results. Google warns that [a position can mean different things by layout](https://support.google.com/webmasters/answer/7042828?hl=en).

- Investigate a click loss when the prior period meets the minimum and average position worsened by at least the chosen drop. Check lost destinations, seasonality and the mix of searches.
- Hold smaller current samples. Above position number 20, verify the business serves that intent. From over 10 through 20, improve the closest existing page. For positions 1–10 with no clicks, compare the displayed result to the searcher's task. Monitor other rows.
- Missing rows mean unknown. Check export limits before inferring a loss. Multiple pages merit an intent check before any consolidation. Do not sum their impressions. See [Search Console metric definitions](https://support.google.com/webmasters/answer/7576553?hl=en).

Return the first three actions in script order, the filters used and a matching follow-up window.

| Query | Page | Clicks / impressions | Position | Change | Action | Next check |
|---|---|---|---|---|---|---|
| bike brake repair | /repairs | 2/110 | 13.5 | −7 clicks, 7 places worse | Investigate loss | Compare the prior landing URL and page changes |
| book a bike tune up | /tune-ups | 0/76 | 6.4 | −1 click, 1.1 places better | Review snippet | Confirm the page allows booking before promising it |

**Try it** — “Run the two bike shop exports. Which page should we fix before expanding paid search?” Start with /repairs. Two pages also appear for bike brake service. Check parts buyers separately from repair bookings before proposing another ad group.

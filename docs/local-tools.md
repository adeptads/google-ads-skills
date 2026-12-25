# Six checks you can run on your own computer

Run these commands from the repository root with Python 3.9 or later. No package install, network access or credentials are needed. Use the example files to learn the expected columns. Keep real exports in a private folder outside this repository.

## 1. Check an ad draft

```sh
python3 skills/google-ads-ad-copy/scripts/check.py examples/bike-shop/ads.csv
```

Two ads, ten assets, no count or length issues. Try duplicating one headline in a private copy. Check unsupported claims separately.

## 2. Protect a converting search

```sh
python3 skills/google-ads-search-terms/scripts/review.py skills/google-ads-search-terms/examples/florist-en.csv --locale en --currency USD --threshold 10
```

![Terminal output for the English florist sample: a table of four searches with totals and a decision for each](../assets/search-terms-result.png)

Five export rows become four searches that total $152, 54 clicks and seven conversions.

- **wedding florist** is protected. It converts in Weddings and not in Delivery.
- **flower delivery today** is protected and marked expand. It brought four conversions from 24 clicks and is not a keyword yet. Judge the counts, then take it to [Campaign expansion](../skills/google-ads-campaign-expansion/SKILL.md).
- **Two job searches** cost $32 together without a conversion, so they are marked review.

Add `--json` for the same data as JSON. The expand mark needs the report's Added/Excluded column. Without it the script says the keyword status is unknown and still gives the other decisions. [Google confirms](https://support.google.com/google-ads/answer/1722035) the word Added in all seven languages. We could not confirm the local words for None, so the sample files use the English column. If your export uses another word, pass it with `--none-label`.

[Sample files in seven languages](../skills/google-ads-search-terms/examples/) · [Open a CSV in the browser analyzer](https://www.adeptads.ai/tools/google-ads-search-terms-analyzer?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=local-tools)

## 3. Check a client's weekly numbers

```sh
python3 skills/google-ads-weekly-report/scripts/compare.py skills/google-ads-weekly-report/examples/florist.csv
```

A separate example keeps spend at €600. Inquiries fall from 20 to 15 and cost per inquiry rises from €30 to €40. The report alone cannot explain why.

## 4. Check a budget against elapsed days

```sh
python3 skills/google-ads-budget-pacing/scripts/pace.py skills/google-ads-budget-pacing/examples/budget.csv --start 2026-06-01 --through 2026-06-05 --end 2026-06-10 --budget 1000 --currency EUR --tolerance 5
```

€600 spent in five days implies €1,200 over ten days at the current average. To finish at €1,000, the remaining five days would need to average €80. No budget is changed.

## 5. Find queries worth a closer look

```sh
python3 skills/marketing-search-console-opportunities/scripts/prioritize.py skills/marketing-search-console-opportunities/examples/current.csv --previous skills/marketing-search-console-opportunities/examples/previous.csv --min-impressions 30
```

Seven rows come back as JSON. The first is “bike brake repair”, which fell from nine clicks to two. Check that periods, country and device filters match before interpreting the list. Search Console impressions are evidence of visibility. Paid demand still needs a separate test.

## 6. Build a campaign URL

```sh
python3 skills/marketing-utm-builder/scripts/tag.py 'https://shop.example/brakes?lang=en#book' --source newsletter --medium email --campaign spring-service --content brake-test
```

The language setting stays in place and the booking anchor comes last. Reusing an already tagged link should fail. The tool never visits the page.

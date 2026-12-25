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

Five export rows become four queries. The wedding query converts in one group. Two recruitment queries deserve $32 of review. [Localized sample files](../skills/google-ads-search-terms/examples/)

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

Check that periods, country and device filters match before interpreting the list. Search Console impressions are evidence of visibility. Paid demand still needs a separate test.

## 6. Build a campaign URL

```sh
python3 skills/marketing-utm-builder/scripts/tag.py 'https://shop.example/brakes?lang=en#book' --source newsletter --medium email --campaign spring-service --content brake-test
```

The language setting stays in place and the booking anchor comes last. Reusing an already tagged link should fail. The tool never visits the page.

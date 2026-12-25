# Google Ads skills for Claude Code and Codex

Six free agent skills for planning Google Search campaigns, writing ads, reviewing search terms and explaining changes in performance. Use a brief or a CSV. No ad account, API key or AdeptAds subscription required.

**Would you block “wedding florist”?** An ad group with no conversions spent $25.50 on that search. A second group tells a different story.

| Search | Ad group | Spend | Inquiries |
| --- | --- | ---: | ---: |
| wedding florist | Delivery | $25.50 | 0 |
| wedding florist | Weddings | $34.50 | 3 |

A campaign-wide exclusion would also block the search that brought in three inquiries. Keep the term, check which ad sends couples to the wedding page and review two job searches that cost $32. [Try the sample CSV](skills/google-ads-search-terms/examples/florist-en.csv) or [open the browser analyzer](https://www.adeptads.ai/tools/google-ads-search-terms-analyzer).

## Pick a skill

| I want to… | Skill | What I get |
| --- | --- | --- |
| Turn client notes into a plan | [Campaign brief](skills/google-ads-campaign-brief/SKILL.md) | Searches grouped by offer, landing page and customer action |
| Write responsive Search ads | [Ad copy](skills/google-ads-ad-copy/SKILL.md) | Headlines and descriptions with character counts and claims to verify |
| Find expensive searches without losing buyers | [Search terms](skills/google-ads-search-terms/SKILL.md) | Spend and conversions by query with the original ad groups |
| Test an exclusion | [Negative keywords](skills/google-ads-negative-keywords/SKILL.md) | Unwanted searches covered, valuable searches at risk and a proposed scope |
| Expand an existing campaign | [Campaign expansion](skills/google-ads-campaign-expansion/SKILL.md) | A decision between a keyword, a separate ad group and no change |
| Explain a change in cost per lead | [Weekly report](skills/google-ads-weekly-report/SKILL.md) | A two-period comparison, client update and next check |

## Install

Choose the skills and assistants you want with the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add adeptads/google-ads-skills
```

To start with the search terms skill alone, run `npx skills add adeptads/google-ads-skills --skill google-ads-search-terms`. You can also read any linked SKILL.md and follow it manually. Keep its scripts and examples alongside it when copying a skill.

### Try these prompts

> Use the campaign brief skill to plan calls for an Austin plumber. We repair leaks and water heaters, have a page for each service and can spend US$40 a day. We answer weekdays only.

> Draft a responsive Search ad for Austin leak repairs. Calls are answered weekdays. Flag unsupported claims and count each asset.

> Run the search terms skill on the English florist example with a $10 review threshold. We sell flowers and do not recruit through ads. Which exclusions would cost us customers?

> Compare the two weeks in the weekly report example. Tell my client what changed, what we still need to check and which decision should wait.

## Run the two local tools

The Python tools use the standard library and make no network requests. Run them with Python 3.9 or later from a checkout of this repository.

```sh
git clone https://github.com/adeptads/google-ads-skills.git
cd google-ads-skills
python3 skills/google-ads-search-terms/scripts/review.py skills/google-ads-search-terms/examples/florist-en.csv --locale en --currency USD --threshold 10
python3 skills/google-ads-weekly-report/scripts/compare.py skills/google-ads-weekly-report/examples/florist.csv
```

**Search terms** accepts UTF-8 CSV or TSV with localized headers for search term, clicks, cost and conversions. Include the ad group, campaign and currency columns when available. Pick the locale that matches the number format. The threshold flags searches for review and never creates a negative keyword.

| Example file | Locale | Currency | Example threshold |
| --- | --- | --- | ---: |
| [English](skills/google-ads-search-terms/examples/florist-en.csv) | en | USD | 10 |
| [Deutsch](skills/google-ads-search-terms/examples/florist-de.csv) | de | EUR | 10 |
| [Español](skills/google-ads-search-terms/examples/florist-es.csv) | es | EUR | 10 |
| [Français](skills/google-ads-search-terms/examples/florist-fr.csv) | fr | EUR | 10 |
| [Türkçe](skills/google-ads-search-terms/examples/florist-tr.csv) | tr | TRY | 100 |
| [日本語](skills/google-ads-search-terms/examples/florist-ja.csv) | ja | JPY | 1000 |
| [简体中文](skills/google-ads-search-terms/examples/florist-zh-Hans.csv) | zh-Hans | CNY | 50 |

**Weekly report** reads [two rows of totals](skills/google-ads-weekly-report/examples/florist.csv) with ISO dates and plain decimal numbers. The example shows how €600 in spend produced 20 inquiries one week and 15 the next. Cost per inquiry rose from €30 to €40. The script checks for equal, non-overlapping periods and a consistent currency and goal.

All examples are synthetic. Keep real exports out of source control. If an AI assistant processes your data, its own privacy settings apply. Run the local scripts yourself to keep the files and output on your device.

## Build the campaign

These skills prepare decisions and leave your account unchanged. [AdeptAds](https://www.adeptads.ai/google-ads-campaign-generator) brings specialized AI agents together to research an offer, plan ad groups, write the ads and create a paused campaign for review. To work in a connected account, use the separate [AdeptAds agent integration](https://github.com/adeptads/agent-skills). Account access and plan limits apply there.

[Free Google Ads tools](https://www.adeptads.ai/tools) · [Watch a campaign build](https://www.adeptads.ai/guides/google-ads-campaign-walkthrough) · [MIT license](LICENSE)

Run the tests with `python3 -B -m unittest discover -s tests`.

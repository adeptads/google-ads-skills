![AdeptAds. Your AI team for Google Ads. Build a campaign from a brief and find the next ad group worth adding.](assets/banner.svg)

# Google Ads and marketing skills for Claude Code and Codex

**60 free skills · 4 specialist agents for Claude Code · 6 local tools**

Give your assistant a website, a few notes or an export. Get a campaign plan with ads for each service, see which searches deserve their own group, or turn a performance change into a client decision. Start with sample data. No ad account, API key or AdeptAds subscription required for the skills.

[Browse all 60 skills](CATALOG.md) · [Install](#install) · [Download all](https://github.com/adeptads/google-ads-skills/raw/main/downloads/all-skills.zip) · [Try the free browser tools](https://www.adeptads.ai/tools)

## Start with one job

| Your request | Start here | Take away |
| --- | --- | --- |
| “Build a Search campaign for this bike shop.” | [Campaign builder](skills/google-ads-campaign-builder/SKILL.md) | A shared budget, keyword groups, ads, pages and launch checks. [See the example](examples/bike-shop/) |
| “Where can this account grow?” | [Expansion planner](skills/google-ads-expansion-planner/SKILL.md) | A ranked list of changes, what to preserve and one test worth running |
| “Which searches can I exclude?” | [Search terms](skills/google-ads-search-terms/SKILL.md) | A list of costly searches and the buyers each exclusion could block. [Try a CSV](#try-the-florist-example) |
| “Why are leads getting more expensive?” | [CPA diagnostics](skills/google-ads-cpa-diagnostics/SKILL.md) | A breakdown of click costs, conversion rate and tracking changes |
| “What should I tell my client?” | [Client report](skills/marketing-client-report/SKILL.md) | A short update with the evidence, the uncertainty and the next decision |

## Install

**Start small.** Install the two main workflows with the [Skills CLI](https://github.com/vercel-labs/skills). Pick your assistant when prompted.

```sh
npx skills add adeptads/google-ads-skills --skill google-ads-campaign-builder google-ads-expansion-planner
```

**Claude Code** · Install the full plugin with the four read-only specialists.

```sh
claude plugin marketplace add adeptads/google-ads-skills
claude plugin install google-ads-skills@adeptads-marketing
```

**Codex** · Install the skill library. Run the specialist steps in sequence or ask Codex to divide the work.

```sh
codex plugin marketplace add adeptads/google-ads-skills
codex plugin add google-ads-skills@adeptads-marketing
```

Start a fresh session after installation. Choose one installation route to avoid duplicates. In a client that accepts individual skill ZIPs, [download the individual files](https://github.com/adeptads/google-ads-skills/raw/main/downloads/individual-skills.zip), extract the outer archive and select the ZIP for your task. You can also follow any SKILL.md manually.

## From a brief to two ads

> Use the campaign builder. We service bikes in Austin, take online bookings for brakes and tune-ups, and have $35 a day total. Weekend appointments are available. We do not sell parts. Have the specialists review each other’s work. Give me a draft only.

| Specialist | What they hand to the next person |
| --- | --- |
| [Offer research](agents/offer-researcher.md) | Weekend appointments are confirmed. Same-day repair is unverified. |
| [Search strategy](agents/search-strategist.md) | “Fix bike brakes” goes to `/brakes`. “Bike tune up” goes to `/tune-ups`. Both share one $35 budget. |
| [Copywriting](agents/search-copywriter.md) | “Book a Brake Check” and “Book Your Tune-Up Online” match different booking needs. [See all 10 assets](examples/bike-shop/ads.csv) |
| [Implementation review](agents/implementation-reviewer.md) | Keep “brake pad installation” eligible. Check both pages and confirm a completed booking is counted before launch. |

[Open a sample review PDF](examples/bike-shop/preview.pdf) · [Edit a plan in the browser](https://www.adeptads.ai/google-ads-campaign-generator) · [Watch a campaign build](https://www.adeptads.ai/guides/google-ads-campaign-walkthrough)

## Grow without rebuilding

> Use the expansion planner. Our florist has capacity for three wedding consultations, but delivery is full. Which one change should we review first? Leave the account untouched.

[The worked example](examples/expansion.md) separates four decisions that often get lumped together. Keep searches already served well. Add keywords where an existing ad fits. Plan a new group when the buyer needs a different page. Check a new market separately.

**Ready to build in Google Ads?** The separate [AdeptAds integration](https://github.com/adeptads/agent-skills) connects your assistant to specialized AI agents for research, strategy, ad production and implementation. New campaigns are created paused for review. New groups and keywords on an enabled campaign can serve immediately. Proposed locations require dashboard approval. Confirm the exact scope first. Account access and plan limits apply.

## Pick a collection

| Pack | What you can do | Download |
| --- | --- | --- |
| [Campaign creation](CATALOG.md#create-a-campaign) · 12 | Research offers, structure ad groups, write and check ads, localize a launch | [ZIP](downloads/create.zip) |
| [Expansion](CATALOG.md#expand-an-existing-campaign) · 9 | Review intent, overlap, exclusions, quality, locations and tests | [ZIP](downloads/expand.zip) |
| [Performance](CATALOG.md#audit-and-report) · 14 | Audit tracking, pacing, bidding, forecasts, tests and client reporting | [ZIP](downloads/performance.zip) |
| [SEO and AI visibility](CATALOG.md#seo-and-ai-visibility) · 9 | Find query opportunities, audit answer citations and improve destination pages | [ZIP](downloads/organic.zip) |
| [Creative](CATALOG.md#creative-and-customer-research) · 7 | Evaluate messages, plan a demo, compare creators and follow up with customers | [ZIP](downloads/creative.zip) |
| [Channels](CATALOG.md#compare-channels) · 9 | Review Meta, Microsoft, TikTok and Reddit exports, compare attribution and plan spend | [ZIP](downloads/channels.zip) |

The packs work from briefs and exports. They do not connect to the ad platforms. Pick the [specific skill for your question](CATALOG.md) or see [how the skills are written and tested](SKILL-STANDARD.md).

## Try the florist example

**Would you exclude “wedding florist”?** One ad group spent $25.50 on that search with zero inquiries. Another spent $34.50 and got three. A campaign-wide exclusion would have blocked the buyers too.

```sh
git clone https://github.com/adeptads/google-ads-skills.git
cd google-ads-skills
python3 skills/google-ads-search-terms/scripts/review.py skills/google-ads-search-terms/examples/florist-en.csv --locale en --currency USD --threshold 10
```

The five rows reconcile to $152, 54 clicks and seven conversions. Protect the wedding query. Check two job searches worth $32 if the florist is not recruiting. [Open the analyzer](https://www.adeptads.ai/tools/google-ads-search-terms-analyzer) or [run the other local tools](docs/local-tools.md).

<details>
<summary>Sample exports and browser tools in seven languages</summary>

**Search terms** accepts UTF-8 CSV or TSV with localized headers for search term, clicks, cost and conversions. Include the ad group, campaign and currency columns when available. Pick the locale that matches the number format. The threshold flags searches for review and never creates a negative keyword.

| Example file | Locale | Currency | Example threshold | Try it in your language |
| --- | --- | --- | ---: | --- |
| [English](skills/google-ads-search-terms/examples/florist-en.csv) | en | USD | 10 | [Guide](https://www.adeptads.ai/guides/expand-google-ads-campaign) · [Analyzer](https://www.adeptads.ai/tools/google-ads-search-terms-analyzer) |
| [Deutsch](skills/google-ads-search-terms/examples/florist-de.csv) | de | EUR | 10 | [Leitfaden](https://www.adeptads.ai/de/ratgeber/google-ads-kampagne-erweitern) · [Analyse](https://www.adeptads.ai/de/tools/google-ads-suchbegriffe-analysieren) |
| [Español](skills/google-ads-search-terms/examples/florist-es.csv) | es | EUR | 10 | [Guía](https://www.adeptads.ai/es/guias/ampliar-campana-google-ads) · [Analizador](https://www.adeptads.ai/es/herramientas/analizador-terminos-busqueda-google-ads) |
| [Français](skills/google-ads-search-terms/examples/florist-fr.csv) | fr | EUR | 10 | [Guide](https://www.adeptads.ai/fr/guides/elargir-campagne-google-ads) · [Analyse](https://www.adeptads.ai/fr/outils/analyse-termes-recherche-google-ads) |
| [Türkçe](skills/google-ads-search-terms/examples/florist-tr.csv) | tr | TRY | 100 | [Rehber](https://www.adeptads.ai/tr/rehberler/google-ads-kampanyasi-genisletme) · [Analiz](https://www.adeptads.ai/tr/araclar/google-ads-arama-terimleri-analizi) |
| [日本語](skills/google-ads-search-terms/examples/florist-ja.csv) | ja | JPY | 1000 | [ガイド](https://www.adeptads.ai/ja/ガイド/google広告のキャンペーンを拡張) · [分析ツール](https://www.adeptads.ai/ja/ツール/google広告-検索語句分析) |
| [简体中文](skills/google-ads-search-terms/examples/florist-zh-Hans.csv) | zh-Hans | CNY | 50 | [指南](https://www.adeptads.ai/zh-Hans/指南/扩展-google-ads-广告系列) · [分析工具](https://www.adeptads.ai/zh-Hans/工具/google-ads-搜索字词分析) |

</details>

## Practice with the AdeptAds blog

1. **Plan the bike shop campaign.** Read [what to automate in Google Ads setup](https://www.adeptads.ai/blog/13-google-ads-campaign-setup-automation). Use **Campaign brief** and **Ad copy** to draft a repair ad. Which client answer would change whether you include searches for replacement parts?
2. **Separate shoppers from repair customers.** In [the agency workflow](https://www.adeptads.ai/blog/15-ai-google-ads-campaign-generator-for-agencies), the shop also sells parts. Use **Campaign expansion** and **Negative keywords** to route each search to the right page. Test whether excluding “brake pads” would also block “brake pads installed near me”.
3. **Decide what needs a human check.** Read [where judgment matters in PPC](https://www.adeptads.ai/blog/10-ai-driven-ppc). Use **Weekly report** to explain the florist’s higher cost per inquiry. With **Search terms**, find a query worth investigating. The two samples are separate exercises, so one cannot establish the cause of the other.

All examples are synthetic. Local scripts use the Python standard library and make no network requests. Your AI client has its own data settings. Keep private exports out of source control and use anonymized data when sharing.

[MIT license](LICENSE) · [Contributing](CONTRIBUTING.md) · [AdeptAds for connected accounts](https://github.com/adeptads/agent-skills)

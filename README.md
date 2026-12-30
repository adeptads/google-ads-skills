![AdeptAds. Your AI team for Google Ads. Build a campaign from a brief and find the next ad group worth adding.](assets/banner.svg)

# Google Ads and marketing skills for Claude Code and Codex

Give your assistant a website, a few notes or an export. Get a Search campaign draft, a ranked next step for a running campaign, or a client update. **No ad account needed for the skills.**

When the draft is ready, [run AdeptAds’ proprietary workflows to create or expand your campaign in Google Ads](https://www.adeptads.ai/guides/claude-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_top). In one [recorded test](https://www.adeptads.ai/guides/google-ads-campaign-walkthrough?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=creation), specialist agents built **5 ad groups and 15 Search ads in about 8 minutes**. We estimate 3–5 hours by hand, before final review.

**59 free skills · 4 specialist agents for Claude Code · 6 local tools** · [Browse all](CATALOG.md) · [Download](https://github.com/adeptads/google-ads-skills/releases/latest/download/all-skills.zip) · [Free browser tools](https://www.adeptads.ai/tools?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_top)

## Would you exclude “wedding florist”?

![Search terms review of the florist sample. “Wedding florist” cost $25.50 with no conversions in the Delivery ad group and $34.50 with three in Weddings, so the script marks it protect. Two florist job searches are marked review. “Flower delivery today” is marked protect and expand.](assets/search-terms-result.png)

One ad group spent $25.50 on that search and got nothing. Another spent $34.50 and got three inquiries. A campaign-wide exclusion would have blocked those buyers too. [Run it yourself](#check-your-own-search-terms).

## Install

Choose one route to avoid duplicates. Then start a fresh session and paste the prompt.

**Start small.** The [Skills CLI](https://github.com/vercel-labs/skills) installs the two main skills into the current project.

```sh
npx skills add adeptads/google-ads-skills --skill google-ads-campaign-builder google-ads-expansion-planner
```

> Use the campaign builder. We service bikes in Austin, take online bookings for brakes and tune-ups, and have $35 a day total. Weekend appointments are available. We do not sell parts. Give me a draft first.

Fewer skills keep every description visible on models with a 200K context window. With all 59, Claude Code [drops descriptions that don’t fit](https://code.claude.com/docs/en/skills).

**Claude Code.** All 59 skills and the four read-only specialists.

```sh
claude plugin marketplace add adeptads/google-ads-skills
claude plugin install adeptads-marketing-skills@adeptads-marketing
```

> Use the campaign builder and have the four specialists review each other’s work. We service bikes in Austin, take online bookings for brakes and tune-ups, and have $35 a day total. Weekend appointments are available. We do not sell parts. Give me a draft first.

**Codex.** All 59 skills. One assistant runs the specialist steps in order.

```sh
codex plugin marketplace add adeptads/google-ads-skills
codex plugin add adeptads-marketing-skills@adeptads-marketing
```

> Use the expansion planner. Our florist can take three more wedding consultations a week, but delivery is full. Which one change is worth making? Give me a plan first.

**claude.ai.** Get [create.zip](https://github.com/adeptads/google-ads-skills/releases/latest/download/create.zip) and [upload it as a plugin](https://claude.com/docs/plugins/overview#upload-a-plugin-file). For a single skill, extract [individual-skills.zip](https://github.com/adeptads/google-ads-skills/releases/latest/download/individual-skills.zip) and upload `google-ads-campaign-brief.zip`.

> Use the campaign brief skill. We repair bikes in Austin and want more brake repair bookings from Google Search. We have $35 a day. Give me a draft brief first and list what’s missing.

## Start with one job

| Your request | Start here | Take away |
| --- | --- | --- |
| “Build a Search campaign for this bike shop.” | [Campaign builder](skills/google-ads-campaign-builder/SKILL.md) | A shared budget, keyword groups, ads, pages and launch checks. [See the example](examples/bike-shop/) |
| “Where can this account grow?” | [Expansion planner](skills/google-ads-expansion-planner/SKILL.md) | A ranked list of changes, what to preserve and one test worth running. [See the example](examples/expansion.md) |
| “Which searches can I exclude?” | [Search terms](skills/google-ads-search-terms/SKILL.md) | A list of costly searches and the buyers each exclusion could block. [Try a CSV](#check-your-own-search-terms) |
| “Why are leads getting more expensive?” | [CPA diagnostics](skills/google-ads-cpa-diagnostics/SKILL.md) | A breakdown of click costs, conversion rate and tracking changes |
| “What should I tell my client?” | [Client report](skills/marketing-client-report/SKILL.md) | A short update with the evidence, the uncertainty and the next decision |

## From a brief to two ads

| Specialist | What they hand to the next person |
| --- | --- |
| [Offer research](agents/offer-researcher.md) | Weekend appointments are confirmed. Same-day repair is unverified. |
| [Search strategy](agents/search-strategist.md) | “Fix bike brakes” goes to `/brakes`. “Bike tune up” goes to `/tune-ups`. Both share one $35 budget. |
| [Copywriting](agents/search-copywriter.md) | “Book a Brake Check” and “Book Your Tune-Up Online” match different booking needs. [See all 10 assets](examples/bike-shop/ads.csv) |
| [Implementation review](agents/implementation-reviewer.md) | Keep “brake pad installation” eligible. Check both pages and confirm a completed booking is counted before launch. |

[See a sample review page](examples/bike-shop/preview.png) · [Edit a plan in the browser](https://www.adeptads.ai/google-ads-campaign-generator?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_tools) · [Watch a campaign build](https://www.adeptads.ai/guides/google-ads-campaign-walkthrough?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_tools)

## Build it in Google Ads

The [connected AdeptAds plugin](https://www.adeptads.ai/agents?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=connected_workflows) runs proprietary workflows for **campaign creation and expansion**. Share a brief to have specialist AI agents research your offer, group keywords, write ads and build the campaign in your account. Already advertising repairs? Ask the team to add a separate ad group for parts buyers while keeping your repair ads focused on appointments.

For ongoing improvements, configure **Autopilot** in the AdeptAds dashboard on a paid plan. It reviews results and recommends changes. You approve budget changes and expansion.

[Try the free workflows in your browser](https://www.adeptads.ai/google-ads-skills?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=examples#examples) or install the connected plugin below.

**Claude Code.** One command, from the marketplace you added above. If you installed another way, run its `marketplace add` line first.

```sh
claude plugin install adeptads-google-ads@adeptads-marketing
```

**Codex.** Same marketplace.

```sh
codex plugin add adeptads-google-ads@adeptads-marketing
```

Start a new session, sign in to AdeptAds (`/mcp` in Claude Code) and connect Google Ads.

> Use AdeptAds to list the Google Ads accounts I can access. Wait for me to pick one. Make no changes.

- **New campaigns arrive paused.** You decide when they go live.
- **Additions to a running campaign can go live at once.** Agree the scope first. New locations wait for your approval in the AdeptAds dashboard.
- **The 14-day trial includes two campaign builds and two expansions, no card required.** Google bills ad spend separately.

[Claude guide](https://www.adeptads.ai/guides/claude-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_connected) · [Codex guide](https://www.adeptads.ai/agents/codex?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_connected) · [Plugin source](https://github.com/adeptads/agent-skills)

## Check your own search terms

```sh
git clone https://github.com/adeptads/google-ads-skills.git
cd google-ads-skills
python3 skills/google-ads-search-terms/scripts/review.py skills/google-ads-search-terms/examples/florist-en.csv --locale en --currency USD --threshold 10
```

The sample has $152 of spend, 54 clicks and seven conversions. The script protects “wedding florist”, sends two job searches worth $32 to review, and marks “flower delivery today” as an expansion idea because it converts and isn’t a keyword yet. Swap in your own export, [open the browser analyzer](https://www.adeptads.ai/tools/google-ads-search-terms-analyzer?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_tools) or [run the other local tools](docs/local-tools.md).

<details>
<summary>Sample exports, guides and analyzers in seven languages</summary>

Use a UTF-8 CSV or TSV with search term, clicks, cost and conversions. Include the ad group, campaign, currency and Added/Excluded columns when you have them. Pick the locale that matches the number format. The threshold flags searches for review and never creates a negative keyword.

| Example file | Locale | Currency | Example threshold | Try it in your language |
| --- | --- | --- | ---: | --- |
| [English](skills/google-ads-search-terms/examples/florist-en.csv) | en | USD | 10 | [Guide](https://www.adeptads.ai/guides/expand-google-ads-campaign?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [Analyzer](https://www.adeptads.ai/tools/google-ads-search-terms-analyzer?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |
| [Deutsch](skills/google-ads-search-terms/examples/florist-de.csv) | de | EUR | 10 | [Leitfaden](https://www.adeptads.ai/de/ratgeber/google-ads-kampagne-erweitern?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [Analyse](https://www.adeptads.ai/de/tools/google-ads-suchbegriffe-analysieren?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |
| [Español](skills/google-ads-search-terms/examples/florist-es.csv) | es | EUR | 10 | [Guía](https://www.adeptads.ai/es/guias/ampliar-campana-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [Analizador](https://www.adeptads.ai/es/herramientas/analizador-terminos-busqueda-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |
| [Français](skills/google-ads-search-terms/examples/florist-fr.csv) | fr | EUR | 10 | [Guide](https://www.adeptads.ai/fr/guides/elargir-campagne-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [Analyse](https://www.adeptads.ai/fr/outils/analyse-termes-recherche-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |
| [Türkçe](skills/google-ads-search-terms/examples/florist-tr.csv) | tr | TRY | 100 | [Rehber](https://www.adeptads.ai/tr/rehberler/google-ads-kampanyasi-genisletme?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [Analiz](https://www.adeptads.ai/tr/araclar/google-ads-arama-terimleri-analizi?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |
| [日本語](skills/google-ads-search-terms/examples/florist-ja.csv) | ja | JPY | 1000 | [ガイド](https://www.adeptads.ai/ja/ガイド/google広告のキャンペーンを拡張?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [分析ツール](https://www.adeptads.ai/ja/ツール/google広告-検索語句分析?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |
| [简体中文](skills/google-ads-search-terms/examples/florist-zh-Hans.csv) | zh-Hans | CNY | 50 | [指南](https://www.adeptads.ai/zh-Hans/指南/扩展-google-ads-广告系列?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) · [分析工具](https://www.adeptads.ai/zh-Hans/工具/google-ads-搜索字词分析?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_languages) |

</details>

## Pick a collection

| Pack | What you can do | Download |
| --- | --- | --- |
| [Campaign creation](CATALOG.md#create-a-campaign) · 12 | Research offers, structure ad groups, write and check ads, localize a launch | [ZIP](https://github.com/adeptads/google-ads-skills/releases/latest/download/create.zip) |
| [Expansion](CATALOG.md#expand-an-existing-campaign) · 9 | Review intent, overlap, exclusions, quality, locations and tests | [ZIP](https://github.com/adeptads/google-ads-skills/releases/latest/download/expand.zip) |
| [Performance](CATALOG.md#audit-and-report) · 14 | Audit tracking, pacing, bidding, forecasts, tests and client reporting | [ZIP](https://github.com/adeptads/google-ads-skills/releases/latest/download/performance.zip) |
| [SEO and AI visibility](CATALOG.md#seo-and-ai-visibility) · 9 | Find query opportunities, audit answer citations and improve destination pages | [ZIP](https://github.com/adeptads/google-ads-skills/releases/latest/download/organic.zip) |
| [Creative](CATALOG.md#creative-and-customer-research) · 7 | Evaluate messages, plan a demo, compare creators and follow up with customers | [ZIP](https://github.com/adeptads/google-ads-skills/releases/latest/download/creative.zip) |
| [Channels](CATALOG.md#compare-channels) · 8 | Review Microsoft, TikTok and Reddit exports, compare attribution and plan spend | [ZIP](https://github.com/adeptads/google-ads-skills/releases/latest/download/channels.zip) |

[How the skills are written and tested](SKILL-STANDARD.md)

## Practice with the AdeptAds blog

- **Plan the bike shop campaign.** After [what our setup test covered](https://www.adeptads.ai/blog/13-google-ads-campaign-setup-automation?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_blog), draft a repair ad with **Campaign brief** and **Ad copy**. Which client answer would add searches for replacement parts?
- **Separate shoppers from repair customers.** After [the bike shop example](https://www.adeptads.ai/blog/google-ads-campaign-example-bike-shop?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_blog), use **Negative keywords**. Would excluding “brake pads” block “brake pads installed near me”?
- **Decide what needs a human check.** After [what to check when an inquiry costs more](https://www.adeptads.ai/blog/cost-per-lead-increased-google-ads?utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=readme_blog), explain the florist’s higher cost per inquiry with **Weekly report**. That sample is separate from the search terms one.

## Questions

**What are Google Ads skills?** Folders of instructions, examples and small scripts. Your assistant loads one when a task matches, such as writing a Search ad.

**Do I need a Google Ads account?** Not for the skills. They work from your website, notes and CSV exports.

**Can the skills change my account?** No. They don’t connect to ad platforms, and the local scripts make no network requests.

**Which assistants work?** Claude Code, Codex and claude.ai, by the routes above. The Skills CLI also installs into other coding assistants, and you can follow any SKILL.md by hand.

**How is the AdeptAds plugin different?** The skills plan and review. The [plugin](#build-it-in-google-ads) connects to your Google Ads account and builds, using trial or paid credits.

All examples are synthetic. Local scripts need only Python 3.9 or later. Your AI client has its own data settings. Keep private exports out of source control.

[MIT license](LICENSE) · [Contributing](CONTRIBUTING.md)

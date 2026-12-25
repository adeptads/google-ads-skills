---
name: marketing-seo-audit
description: Diagnose indexability, conflicting canonical URLs, language alternates and internal discovery from site exports or supplied public HTML. Use for technical search visibility problems. Use marketing-search-console-opportunities for query performance and marketing-landing-page-audit for post-click conversion.
---

# Find the first broken step between discovery and indexing

Request a dated inventory of intended public URLs, their purposes and languages, internal links, sitemap entries and available HTTP, rendered HTML or URL inspection evidence. Use supplied files without a site connection. If evidence is incomplete, mark unchecked fields unknown. A declaration in HTML does not establish what Google indexed.

1. Keep each requested URL, redirect path and final destination distinct. Preserve case, query parameters and trailing slashes until the response evidence proves equivalence. Compare the latest inspection date to the last release.
2. For each intended search page, check for a working internal path, crawl access, a successful final response, visible core content and indexing directives. Separate deliberate exclusions such as private dashboards. A blocked fetch leaves the page's indexing directives unverified.
3. Compare declared and observed canonical targets, sitemap membership and incoming links. For translations, check language codes, final destinations and reciprocal alternate links, including self. See Google's [canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [localized page guidance](https://developers.google.com/search/docs/specialty/international/localized-versions).
4. Address broken destinations and unintended exclusions first, then inconsistent signals and isolated missing links. Count affected URLs per template before recommending a template change. Flag broken paid destinations separately.

Return one row per root cause, then the first verifiable repair. Keep deployment and recrawl requests outside this review.

| Template or URL | Affected / checked | Evidence | Risk | Repair | Acceptance check |
|---|---|---|---|---|---|
| German service pages | 7/8 | Translated pages declare English originals as canonical | Locale conflict | Generate canonical from final German URL | Recheck all eight declarations and reciprocal links, then inspect selected URLs after recrawl |

**Try it** — “Review our seven language folders using this crawl and sitemap. Which issue belongs in the shared template?” In the example, compare the eighth page's working template before changing language routing sitewide.

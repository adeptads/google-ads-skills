---
name: marketing-landing-page-audit
description: Find why a live page gets clicks but few conversions, from message to form to speed. Use when asked "why isn't my page converting". Not for picking a URL before launch (use google-ads-landing-page-match).
---

# Follow one search through to completion

Request the query or audience, actual ad or result text, final URL, locale, device, page captures, required completion event and any anonymized funnel totals. Use supplied materials. If only a screenshot exists, mark later steps unobserved. Do not submit forms or trigger real conversions.

1. Write the buyer's expected action in one sentence. Compare the ad's service, geography, price, eligibility, urgency and access conditions with the first visible page and eventual action. Track language and redirects separately for every route.
2. Follow the primary button to the evidence of success. Record account requirements, required fields, errors, proof and backtracking. Verify that the success event reflects a completed action. A button click alone does not prove signup.
3. Reconcile funnel dates, traffic source, unique users versus sessions, device and conversion delay. Compute step completion only for nested cohorts using the same unit. If the next stage has more people, investigate instrumentation before interpreting abandonment.
4. If speed is a suspect, ask for field data by device, such as the Core Web Vitals report in Search Console. Google calls a page good when, at the 75th percentile of page loads, [LCP is 2.5 seconds or less, INP is 200 milliseconds or less and CLS is 0.1 or less](https://web.dev/articles/vitals). Without field data mark speed unknown. A miss is a reason to investigate. It doesn't prove that speed cost conversions.
5. Prioritize a broken destination or misleading promise first, then unnecessary effort, then copy polish. For incompatible intents, propose a different relevant destination or ad group. Keep observed facts separate from hypotheses about lost sales.

Return one row per route and the highest-priority replacement heading, button and acceptance test.

| Query / device | Promise | Observed path | Evidence | Severity | Repair | Success check |
|---|---|---|---|---|---|---|
| free campaign preview, mobile | See a preview without signup | Main button opens registration | Captures A–B | Blocking | Link directly to existing preview | Signed-out visitor sees a sample before registration |

**Try it** — “Audit our preview ads using these mobile screenshots and event counts.” If 80 of 400 visitors click and 12 of those visitors register, report 20% clicks and 3% registrations per visitor. Test “Preview your campaign” with “Open sample” before attributing the gap to copy.

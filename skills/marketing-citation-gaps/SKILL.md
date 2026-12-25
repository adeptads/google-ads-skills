---
name: marketing-citation-gaps
description: Trace which sources support specific claims in saved AI answers or comparison articles and find missing evidence a brand can supply. Use marketing-ai-visibility to measure mention frequency and marketing-answer-optimization to rewrite one answer.
---

# Find the evidence behind a recurring recommendation

Request answer or article IDs, dates, buyer questions, cited URLs and the relevant excerpts from cited sources. Include the brand's own candidate pages and dated evidence. When only URL lists are available, return a source inspection queue. A link alone cannot establish the claim it supports.

1. Split each answer into checkable claims. Preserve qualifications such as plan, geography and supported file type. Pair the claim with its adjacent citation. Flag ambiguous placements.
2. Remove tracking parameters only when they leave content unchanged. Consolidate verified redirects and syndicated copies while retaining distinct revisions, languages and examples. Count each claim once per independent answer, even if a link repeats.
3. Label support **direct**, **partial**, **contradicted** or **unverified** using the actual passage. A general feature listing cannot substantiate a benchmark. Treat publisher independence separately from accuracy.
4. Compare with the closest owned source. If direct proof exists, improve how readers reach it. If proof is missing but reproducible, design a dated example with inputs and expected output. If the offer lacks the capability, hold the claim. Rank factual corrections first, then repeated purchase blockers. Avoid promises of citation or requests to manipulate editorial coverage.

Return the source map and one evidence brief with owner, validation step and retest question.

| Buyer question | Claim | Source / passage | Support | Independent answers | Owned gap | Action |
|---|---|---|---|---|---|---|
| Can I compare campaigns locally? | Two CSVs work offline | Guide A §2 shows a single file | Partial | 3/5 | No tested two-file example | Run both files offline and document limits before claiming support |

**Try it** — “These five assistant replies cite Guide A four times. Is there a useful example we could publish?” If two links occur in one reply, count three independent answers. Even four links supply no direct proof of a two-file workflow.

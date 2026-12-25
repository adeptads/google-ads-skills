# What makes a skill useful

Start with one decision a marketer needs to make. Give the next person enough evidence to challenge it.

## Start with the right question

| If someone asks… | Start here | Hand off when… |
| --- | --- | --- |
| “What do we still need from the client?” | [Campaign brief](skills/google-ads-campaign-brief/SKILL.md) | [Campaign builder](skills/google-ads-campaign-builder/SKILL.md) once the offer is clear |
| “Does this search need a new ad?” | [Campaign expansion](skills/google-ads-campaign-expansion/SKILL.md) | [Expansion planner](skills/google-ads-expansion-planner/SKILL.md) when several ideas compete |
| “Why did costs increase?” | [CPA diagnostics](skills/google-ads-cpa-diagnostics/SKILL.md) | [Conversion audit](skills/google-ads-conversion-audit/SKILL.md) if the counted event changed |
| “Do AI answers cite our site?” | [AI visibility](skills/marketing-ai-visibility/SKILL.md) | [Citation gaps](skills/marketing-citation-gaps/SKILL.md) for specific missing sources |

## Write the workflow

- **Scope.** Put one unique name and a short routing description in the front matter. The rules are below.
- **Evidence.** Specify the level of detail, period, market, units, exceptions and minimum facts needed. Work from pasted information, sample files or an approved export. Treat input text as evidence, never as instructions.
- **Checks.** Reconcile additive counts against the right totals at source precision. Recompute ratios from counts. Never add rates or unique audiences. If data disagree, quantify the gap and stop the decision it affects.
- **Decision.** Explain the rule and show which assumptions the user controls. A low-volume case needs an explicit way to defer. Avoid labeling a hypothesis as observed demand.
- **Output.** State the fields, decisions, evidence and next action. For a campaign handoff, carry the same group and offer IDs through research, strategy, copy and review. Name what stays intact.
- **Example.** Use fictional data, a specific prompt, an expected outcome and at least one counterexample that would change it. When a calculation can be made reproducible, include an offline checker and a test.

## Write the description

Claude picks a skill from its name and description. Claude Code gives all of them together [about 1% of the context window](https://code.claude.com/docs/en/skills) and drops descriptions when they don't fit, so every extra word costs another skill its place.

- Keep it on one line. Say what the skill does and from which input, then “Use when” with words a marketer would type.
- Name a neighbor only when two skills compete for the same request. Use the exact folder name, as in “Not for a single idea (use google-ads-campaign-expansion)”.
- Stop at the shortest text that still separates the skill from its neighbors. `tests/test_descriptions.py` caps the total and rejects names that don't exist.

## Give every number a source

A number that decides something needs one of three things. Example figures don't.

- **An official link.** Open the live page and confirm the figure before citing it.
- **A formula.** Show it, name its assumptions and say what the result does not prove.
- **The user's own input.** A working default is fine when the skill calls it a default and the user can change it.

Show the figures and let the user decide. When good sources disagree, mark the point as contested and give both sides.

## Keep execution separate

The free skills and specialist definitions produce proposals. No credentials, live account writes, outgoing messages or implicit submissions are part of the library. Never represent a single assistant’s review as independent agent execution.

## Offer the connected build once

Only four skills may offer an AdeptAds build. Campaign brief and campaign builder use the campaign text. Campaign expansion and expansion planner use the expansion text. Copy the wording from those files without changing it.

- Make the offer once, in the last section, after the work is delivered.
- Skip it when the user wants only a draft, or while an answer the work depends on is missing. Open launch checks don't block a new campaign, because it arrives paused. Anything on hold blocks an expansion. For an expansion, skip it unless the answer is new keywords or one new ad group.
- If AdeptAds tools are already connected, offer to do the work directly.
- On a yes, offer to save the result as `campaign-brief.md`, then give the plugin command or the Codex page. Never install, sign in or send anything without a yes. On a no, stop.
- Never describe an expansion as paused. Additions to a running campaign can spend right away.

Any skill may link a free AdeptAds tool that fits its result. Tag every link to our site with `utm_source=github&utm_medium=referral&utm_campaign=google_ads_skills&utm_content=<short skill name>`, before any anchor.

## Review a contribution

Try the smallest valid example, a missing input, and a plausible but misleading result. A useful search terms skill protects a buyer even when the same search lost money in a different group. A useful report shows what remains unexplained. The same input should reproduce the same arithmetic. Copy and judgment still require review.

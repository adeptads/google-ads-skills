---
name: marketing-utm-builder
description: Build UTM-tagged links from approved public URLs, campaign codes and placements. Use for a tracking link or a launch sheet. For the naming dictionary use marketing-campaign-naming, and for event verification use google-ads-conversion-audit.
---

# Make campaign links the analyst can recognize

Ask for a public HTTPS destination and approved source, medium and campaign codes for each placement. Confirm how the team uses auto-tagging and manual tags. Keep signed links, customer identifiers, actual search queries and credentials out of reusable URLs. Never change account-level tagging.

## Work through the link

1. Match the campaign code to the reporting dictionary. Keep the same offer under one stable code. Use content for a creative difference and term only for an approved keyword code. When auto-tagging alone is intended, retain the original destination and give the validation plan.
2. From this skill folder run the local helper with approved, lowercase, URL-safe codes. Pass arguments as literal strings. The helper preserves the destination, current query and fragment. If the URL includes tracking keys, hold it for review rather than replacing the existing values.
3. Compare the original path, query and anchor to the output. Confirm every chosen tracking parameter occurs exactly once before the fragment. Keep dynamic platform macros separate from these static links.
4. With permission to test, verify that the redirect preserves tags and the expected landing action is usable. Analytics receipt needs separate evidence. Never infer it from a correct URL.

## Return a launch sheet

Use placement | destination | tagged URL | expected source, medium and campaign | verification needed. For a rejected link, record the reason without exposing sensitive values. Leave publication to the user.

## Try it

> Tag our spring brake newsletter link. Keep the language selector and booking anchor. Name the creative brake-test.

```sh
python3 scripts/tag.py 'https://shop.example/brakes?lang=en#book' --source newsletter --medium email --campaign spring-service --content brake-test
```

Expected link is `https://shop.example/brakes?lang=en&utm_source=newsletter&utm_medium=email&utm_campaign=spring-service&utm_content=brake-test#book`. The booking anchor stays at the end. Check that the destination still scrolls to booking after any redirects.

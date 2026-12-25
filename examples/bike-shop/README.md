# One brief, two booking paths

A fictional Austin workshop wants completed bookings for repairs and tune-ups. Its one daily Search budget is US$35. The booking calendar has weekend appointments. The owner does not sell parts or promise same-day work.

## Give this to your assistant

> Use google-ads-campaign-builder for the workshop above. Where supported, delegate research to offer-researcher, send verified facts to search-strategist, then send the group map to search-copywriter. Give implementation-reviewer both the original brief and the proposed campaign. Return one revised draft with blockers. Do not make account changes.

Use the same steps in sequence when working with one assistant. For a focused test, add “same-day service” to a draft headline. The reviewer should remove it and identify the missing evidence.

## Check the handoffs

| Step | Brake service · B | Tune-up · T |
| --- | --- | --- |
| Research | Repair appointments, no spare-parts sales | Tune-up appointments, weekend slots available |
| Strategy | “fix bike brakes” → /brakes | “bike tune up” → /tune-ups |
| Copy | Book a Brake Check | Book Your Tune-Up Online |
| Protect | “brake pad installation” | “bike tune up appointment” |
| Measure | Confirmed booking on the calendar | Confirmed booking on the calendar |

The final URLs, conversion setup and advertiser account still need verification. Opening the booking page is not a completed booking. Test one confirmed booking, one abandoned attempt and one refresh of the confirmation page. Only the first should add a booking.

## Check the ten ad assets

From the repository root, run the checker on the [draft CSV](ads.csv).

```sh
python3 skills/google-ads-ad-copy/scripts/check.py examples/bike-shop/ads.csv
```

Expected headline lengths are 27, 18 and 20 for B and 20, 24 and 20 for T. Both groups have two descriptions. No length or duplicate issue should appear. A passing text check cannot verify the offer.

[Full campaign worksheet](../../skills/google-ads-campaign-builder/SKILL.md)

## See a draft laid out for review

This image is a separate draft of the same brief from the AdeptAds free campaign preview, so its ad wording, keywords and page paths differ from `ads.csv` and the table above.

![Review page for a fictional Austin bike shop with two ad groups, their keywords, ad previews, landing pages, negative keywords and open checks](preview.png)

## When the offer changes

Suppose the shop now sells parts online. “Buy brake pads” needs a product page and a purchase event. Keep installation searches on the booking path. Use the [expansion planner](../../skills/google-ads-expansion-planner/SKILL.md) to decide whether this new objective needs its own campaign. Never double the budget by copying it into each group.

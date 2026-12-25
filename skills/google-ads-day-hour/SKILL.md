---
name: google-ads-day-hour
description: Evaluate Google Ads schedules by weekday and hour using account-local reporting. Use for staffing, unanswered calls and possible schedule tests. For an unexpected daily spike use anomaly detection.
---

# Compare the hours your team can actually serve

Ask for a local export by campaign, date and hour with clicks, cost and mature outcomes. Request the reporting time zone, historical schedule, service hours, holidays, and call or booking coverage. No connection or account edits are needed.

## Build comparable time blocks

1. Confirm the [account reporting time zone](https://support.google.com/google-ads/answer/9842104). If locations differ, split them before comparing local business hours. Track daylight-saving transitions using actual dates. With weekday-only aggregates, hold local-time conclusions across a clock change.
2. Reconcile hourly spend, clicks and outcomes with the same campaigns' daily totals. Distinguish hours excluded by the schedule from hours that were eligible but recorded zero traffic. Flag missing data. Keep call-arrival timestamps separate from the time of ad interaction.
3. Define blocks from operational differences such as staffed, overflow and closed. Avoid testing each of 168 cells simply to find a poor one. Compare similar weekdays and weight rates by clicks. Keep scheduled online bookings separate from calls if their response windows differ.
4. Use an agreed CPA ceiling and minimum acceptable lead volume. With no historical baseline, request a repeat across two independent mature windows before suggesting a schedule experiment. Show the effect of one additional outcome in sparse blocks. Include qualified calls or booked revenue when available.
5. Estimate what restricting a block could put at risk using observed spend **and** outcomes. Budget can redistribute. Suggest a reversible coverage test first, such as routing calls or offering an online booking form. Check [strategy compatibility](https://support.google.com/google-ads/answer/2732132?hl=en) before discussing bid modifiers.

## Return

| Local block | Eligible days | Spend | Clicks | Bookings | CPA | Coverage issue | Proposed test | Stop rule |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |

## Try it

> Use $google-ads-day-hour. Across 20 weekdays, staffed hours cost $900 for 300 clicks and 30 bookings. After hours cost $300 for 100 clicks and four bookings. All dates are mature. We can pay $50 per booking.

Totals are $1,200 and 34 bookings. Staffed CPA is $30 and after-hours CPA is $75. One more late booking gives $60. Four observed bookings would be exposed by closing the block. Inspect missed calls and test booking coverage before restricting hours.

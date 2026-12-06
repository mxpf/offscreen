# Offscreen listening report

[Open the public report](https://offscreen-trackinghaus.maxpfennighaus.workers.dev/).

This report shows how much Offscreen is being used. It follows the aggregate-counting approach of [Trackinghaus](https://github.com/mxpf/trackinghaus), with listening measures in place of reading measures. It runs separately from the Thinkinghaus report and does not share its totals.

## Reading the numbers

- **Visits** counts a tab's first visit each day when the browser can remember it. This is not a count of individual people. If that memory is unavailable, each opening counts.
- **Play starts** counts audio beginning after the radio is switched on or a station changes. Resuming after buffering and fading between films do not add starts.
- **Listening hours** counts audio advancing, excluding pauses, buffering and jumps along the recording. A crossfade counts once. Muted playback still counts: the browser cannot tell whether anyone can hear the speakers.
- **Mac download clicks** counts clicks on the download link, rather than completed downloads or installations.
- **Sources** groups visits as direct, search, social or referral. The referring address is not submitted.

The report compares seven calendar days, including today, with the previous seven. Days follow New York time. Today's figures are incomplete.

These are estimates. Blockers, interrupted connections, background limits and closing the player can lose updates. The public collection address can also receive fabricated events. Use the report to understand broad patterns; it cannot establish an exact audience or support billing.

## What is collected

The player sends small totals about once a minute and when it is hidden or closed. Accepted totals go straight into daily counters; there is no record of individual listening events.

The stored data has no visitor IDs, cookies, IP addresses, browser details, film titles, page addresses, location coordinates or full referring addresses. Global Privacy Control and Do Not Track prevent collection. Cloudflare, which hosts the report, still receives the network requests; application request logging is disabled.

The report covers the website and Mac app. Local previews and the Android prototype are excluded. Reporting failures do not interrupt the radio.

## Maintaining the report

The [technical reference](TECHNICAL.md) explains the daily counters, hosting, setup and checks. Its commands are for someone maintaining their own installation.

The report uses licensed Untitled Sans fonts. Those fonts have separate restrictions in the [license notes](../NOTICE.md) and are not covered by the application's GPL license.

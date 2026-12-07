
This section is informative; the entry below is an illustration, not a template the guideline requires.

A risk entry kept as a tracker issue:

```markdown
Title: R-014 Payment provider API deprecation may break checkout

Description: Because the payment provider is retiring its v2 API (cause),
checkout calls may start failing after the cut-off (event), stopping all
online sales until we migrate (effect).
Concerns: checkout service
Raised by: Priya (2026-11-03)
Owner: Sam
Actionee: Lee
Proximity: within the stage
Probability: 3  Impact: 5  Score: 15
Response: reduce: migrate to the v3 API this sprint
Status: active; response ongoing
Status history: 2026-11-03 active, response pending; 2026-11-10 active, response ongoing
Next review: sprint review, 2026-11-28
```

An opportunity the team has accepted, in the same register:

```markdown
Title: R-021 New CDN pricing tier may cut hosting cost

Description: Because our CDN is launching a cheaper tier for static assets
(cause), we may move our assets to it next quarter (event), lowering hosting
cost by about a tenth (effect).
Concerns: web hosting
Raised by: Lee (2026-11-12)
Owner: Sam
Actionee: Sam
Proximity: within the project
Probability: 2  Impact: 2  Score: 4
Response: accept: the saving is below the effort of migrating now; revisit at the next stage end
Status: active; response complete
Status history: 2026-11-12 active, response complete
Next review: stage end, 2027-01-15
```


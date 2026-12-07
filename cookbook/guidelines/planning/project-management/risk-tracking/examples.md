
This section is informative; the entries below are illustrations, not a template the guideline requires.

A risk entry kept as a tracker issue, in a team whose response vocabulary is PRINCE2's and whose tolerance threshold is a score above 16:

```markdown
Title: R-014 Payment provider API deprecation may break checkout

Description: Because the payment provider is retiring its v2 API (cause),
checkout calls may start failing after the cut-off (event), stopping all
online sales until we migrate (effect).
Kind: threat
Concerns: checkout service
Raised by: Priya (2026-11-03)
Owner: Sam
Actionee: Lee
Proximity: within the stage
Action: now
Probability: 3  Impact: 5  Score: 15
Response: reduce: migrate to the v3 API this sprint
Status: active; response ongoing
Status history: 2026-11-03 active, response pending; 2026-11-10 active, response ongoing
Next review: sprint review, 2026-11-28, run by Sam
```

An accepted threat in the same register:

```markdown
Title: R-021 Office move may cost one sprint's velocity

Description: Because the team moves office in March (cause), a sprint
may lose two working days (event), slipping one minor feature by a week
(effect).
Kind: threat
Concerns: release plan
Raised by: Omar (2026-11-12)
Owner: Ana
Actionee: Ana
Proximity: within the project
Action: watch (trigger: move date confirmed inside a sprint)
Probability: 4  Impact: 1  Score: 4
Response: accept
Reason accepted: the slip is inside the plan's slack; any mitigation costs more than the delay
Status: active; response complete
Status history: 2026-11-12 active, response pending; 2026-11-14 active, response complete
Next review: sprint review, 2026-11-28, run by Sam
```

An opportunity in the same register, recorded the same way:

```markdown
Title: R-022 Vendor volume discount may cut hosting cost

Description: Because our usage will pass the vendor's next tier (cause),
we may qualify for its volume discount (event), lowering hosting cost by
about a tenth (effect).
Kind: opportunity
Concerns: hosting budget
Raised by: Omar (2026-11-12)
Owner: Ana
Actionee: Ana
Proximity: within the project
Action: now
Response: exploit: move the staging environment to the same account this sprint
Status: active; response ongoing
Status history: 2026-11-12 active, response pending; 2026-11-14 active, response ongoing
Next review: sprint review, 2026-11-28, run by Sam
```



- `triage-time-limit`: how long a new issue may wait, from the day it was filed, before it is triaged or under active investigation; it takes a duration, such as a number of days or weeks.
- `issue-severity-scale`: the ordered severity levels the team grades issues on, each with its description of impact, such as user impact, data loss and whether a workaround exists; it takes a named, ordered set of levels, such as S1 to S4, 1 to 5 or minor to critical, with each level's description.
- `stale-issue-age`: how long an issue may go without activity before it is flagged as stale; it takes a duration, such as a number of days or months.
- `critical-issue-assignment-time`: how long an issue at the most severe level may go without an owner before it is escalated; it takes a duration, such as a number of hours or business days.
- `info-request-wait`: how long a reporter who was asked for missing information may go without answering before the issue may be closed as incomplete; it takes a duration, such as a number of days or months.
- `severe-issue-review-point`: the point past which a severe issue still open is reviewed by management or its staying open justified; it takes a point in the release cycle, such as its end, or a duration from filing, such as a time limit set by the issue's priority or severity.


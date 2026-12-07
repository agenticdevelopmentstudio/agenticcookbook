
This section is informative: it shows one way to keep the rules, not a required method.

1. In planning, work through what the plan waits on with the people who plan and engineer the work and with the other teams involved, and capture the outward dependencies other projects raise on the team as well. SAFe's PI Planning does this across a release train, and its planning board shows feature delivery dates against their dependencies.
2. Write each dependency as a statement, in the APM form: "We are dependent on X to deliver Y on date Z in order for us to deliver AA". Agree the date with X, including whether X has the resources to meet it, and have X sign off the commitments.
3. Record the dependency in the one place the team already reads, such as its tracker's blocked-by and blocking links or a dependency log, with its type from the team's `dependency-type-vocabulary`, its source, specification, owner and need-by date.
4. Set its status from the team's `dependency-status-vocabulary`, and monitor each dependency from agreement to fulfilment, reviewing it at the points the team's `dependency-review-cadence` names. A team that chooses to can also mark a missed status update as overdue.
5. When one is blocked, flag it where the team sees it, link it to the work it holds up, note why, and count the days it stays blocked, such as with a tick mark at each daily stand-up. Keep the note once the block clears.
6. When a block cannot be cleared locally, take it to the forum the method names once it reaches the team's `blocked-dependency-escalation-threshold`; the team may also go straight to the other team at any point. When a plan shows a dependency forecast to miss its need-by date, escalate it then, without waiting for the date.
7. Until a delivery is in a form the team can evaluate, plan the work as if it may arrive late, broken or incomplete.
8. Close the dependency once its delivery has been received and accepted.

How the tools compare:

- **GitHub** links issues as blocked by and blocking, and shows a Blocked icon on project boards and the Issues page. Its project status updates carry a status such as On track or At risk, with start and target dates.
- **Linear** shows a blocking issue with an orange flag and a blocked issue with a red flag in the issue sidebar, and keeps the relation under Related once the blocker is resolved. Its project updates carry a health of On track, At risk or Off track, mark an overdue update with a dashed outline on the project's icon, and turn that icon grey when the project stays overdue for an extended period. Its project dependencies draw blocking relationships on the timeline, a violated one in red.
- **Jira** marks a blocked item with the Flagged field, whose one value is Impediment, colours its card yellow, and takes an optional comment giving the reason. Its plans draw a dependency arrow in red when the dependency is off track.
- **Azure Boards** Delivery Plans link work across teams by predecessor and successor, and mark a successor scheduled before its predecessor with red conflict indicators.
- Linear's and GitHub's health values (On track, At risk, and Linear's Off track) apply to projects, not to single dependencies.
- No two of these share a status set, which is why the status vocabulary is a slot.


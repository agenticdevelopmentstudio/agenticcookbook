
1. Take the issue from the untriaged queue (a `needs-triage` label, an issue with no priority yet, or a triage inbox such as Linear's).
2. Decide what kind of issue it is and which area owns it. A production incident goes to the incident process, and a security vulnerability to vulnerability triage.
3. If it repeats an existing issue, close it as a duplicate with a link to the original and tell its reporter.
4. If it is a defect, assess its severity from its impact on the team's `issue-severity-scale`, giving it the higher level when it falls between two, and mark it if it is a regression. Set its priority in its own field.
5. If it is a defect, assign it to one owner; a task waiting in the backlog is assigned when work on it starts, as [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a) has it. A critical issue gets an owner within the team's `critical-issue-assignment-time`, or is escalated by the documented path to the level its severity names.
6. If the team will not do the work, close it as not planned and explain why.
7. If a defect report lacks what triage needs, such as steps to reproduce, ask its reporter, and close it as incomplete if no answer comes within the team's `info-request-wait`.

Do all of this within the team's `triage-time-limit` of the issue being filed.


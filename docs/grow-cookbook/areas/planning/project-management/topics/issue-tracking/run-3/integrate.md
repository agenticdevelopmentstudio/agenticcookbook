# Integrate: issue-tracking

integrated: 2026-12-07

## From task-breakdown's review

R1.2 (task-breakdown review round 1; ruled `routed` in round 2, after issue-tracking's review round 2 passed):

- Sibling `issue-tracking` (routed there, criteria 7): its rule **every-issue-has-one-owner** ("Each issue SHOULD be assigned to exactly one person at all times until it is closed", claim `issue-has-one-owner`, a Spolsky quote about bugs) contradicts this guideline's **defer-assignment-until-work-starts** and its how-to step 6 ("A task still waiting in the backlog has no assignee yet") for any task tracked as an issue, as this guideline's own GitHub sub-issue and Linear examples are; task-breakdown's research contradicted the very practice of assigning every todo up front. Cookbook-compliance `must-not-contradict-applicable-guidelines` / `must-satisfy-all-applicable-guidelines-together`. Fix (in issue-tracking): narrow **every-issue-has-one-owner** to what its claim supports, a defect or bug report, or carve out a backlog task not yet started, linking to [adc.guideline.planning.project-management.task-breakdown](cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a); task-breakdown's text needs no change for this one.

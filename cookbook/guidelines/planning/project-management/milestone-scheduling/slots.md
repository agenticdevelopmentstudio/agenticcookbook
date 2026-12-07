
- `cycle-check-method`: how the team checks its milestone dependency chains for cycles, named by `check-chains-for-cycles`; no source fixes it. It takes a topological sort of the dependency links exported from the tracker, a sort that completes only when the links hold no cycle (the team's earlier setting); the tracker's own check as a link is made, as Microsoft Project refuses a circular link; an after-the-fact scan of the exported links that prints each cycle found, as Atlassian advises for Jira; or the team's own method.


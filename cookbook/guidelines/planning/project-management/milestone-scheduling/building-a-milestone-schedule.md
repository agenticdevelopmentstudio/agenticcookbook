
*This section is informative.*

1. List the key events the project has to reach: its start, its finish, and the events between them, such as a decision, a release or a hand-over. Each one is a point in time, not a stretch of work, with clear conditions for its completion. Where the team keeps a standard set, each entry carries its description, completion criteria, place in the work breakdown and deciding authority.
2. Put the work in as activities that lead to the milestones, each with a most-likely duration and no padding. The near-term work can be planned in more detail than the work further out.
3. Link the activities and milestones by logic: GitHub's "blocked by" dependencies, Linear's end-to-start project dependencies, or Jira plan dependencies. Every activity has a predecessor and a successor; any that lacks one is explained in the schedule's notes.
4. Leave the dates to the logic. Working copies take a hard constraint when the team is testing float or resources; the baseline and the official updates carry none, except one tied to an outside event that is named in the basis document.
5. Run the team's `cycle-check-method` over the links; with a topological sort, export the links and run the cycle check below. Fix every cycle it reports, then run it again.
6. Compute the critical path, add the contingency as its own activities, without counting float as contingency, and record the target ship date in one field.
7. Save the result as the baseline. From then on a date moves only through the team's change control, and so does each allocation of contingency.


--- draft-1.md
+++ draft.md
@@ -146,7 +146,7 @@
 4. Leave the dates to the logic. Working copies take a hard constraint when the team is testing float or resources; the baseline and the official updates carry none, except one tied to an outside event that is named in the basis document.
 5. Run the team's `cycle-check-method` over the links; with a topological sort, export the links and run the cycle check below. Fix every cycle it reports, then run it again.
 6. Compute the critical path, add the contingency as its own activities, without counting float as contingency, and record the target ship date in one field.
-7. Save the result as the baseline. From then on a date moves only through the team's change control, and so does each allocation of contingency.
+7. Save the result as the baseline. From then on a date moves through the team's change control, and so does each allocation of contingency.
 
 ## Checking the chains and finding the critical path
 
@@ -160,7 +160,7 @@
 
 *This section is informative.*
 
-1. Pick the status date: the date the update is as of, never simply today or the last save.
+1. Pick the status date: the date the update is as of, rather than today or the last save.
 2. Record actual starts and finishes up to that date, and forecast everything after it. Any incomplete work left before the status date is shown as started, completed or re-forecast to a new date.
 3. Read what the update shows: work complete, in progress or late, overdue open items, off-track dependencies and flagged items, and the current critical path.
 4. Mark each milestone's status, using the tracker's own vocabulary (Linear's On track, At risk or Off track; a GitHub Projects status update; a Jira flag).

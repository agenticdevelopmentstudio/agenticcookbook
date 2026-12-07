--- draft-1.md
+++ draft.md
@@ -242,7 +242,7 @@
 - A schedule left without regular updates, or, where the team chose to track progress more often than it reports it, progress tracked no more often than it is reported.
 - A status update that gives no status for a key milestone, leaves out the target date a milestone has, or leaves a change to one unexplained.
 - No baseline under change control, or forecasts not compared with it, or a significant variance with no root cause or impact found.
-- A changed milestone date, or a salient schedule change, with no explanation or effect stated.
+- A changed milestone date, or a salient schedule change, with no explanation or effect stated; a change made during statusing that is not documented.
 - An at-risk or blocked milestone not identified; a blocked milestone not linked to or flagged with the issue or concern that blocks it, or not raised and acted on; an at-risk milestone whose risk is not named.
 - A forecast given as one firm date with no basis in the team's history or no probability, or a commitment made before the decisions that narrow the estimate.
 
@@ -257,7 +257,7 @@
 - Contingency is explicit, held as separate activities, not made of float, and allocated through change control, and durations carry no padding.
 - Every update is taken against a valid status date, on a regular cadence, and, where the team chose to, progress is tracked more often than it is reported; no incomplete work is left un-progressed before that date.
 - Each status update gives the status of each key milestone and its target date where it has one, the finish date included.
-- A baseline is kept under change control, each forecast is compared with it, each significant variance has its root cause and impact found, and every change to a key milestone date, and every salient schedule change, is explained.
+- A baseline is kept under change control, each forecast is compared with it, each significant variance has its root cause and impact found, every change to a key milestone date is explained, and every change made during statusing is documented and every salient one justified with its effect.
 - Every at-risk or blocked milestone is identified; every blocked one is linked to or flagged with the issue or concern that blocks it and is raised and acted on; every at-risk one names its risk.
 - Forecast dates are drawn from history and carry a probability, and no date is committed before the uncertainty in its estimate has narrowed.
 
@@ -267,12 +267,12 @@
 - `track-milestone-progress`: each milestone's progress is tracked.
 - `milestone-marks-a-key-event`: each milestone marks a key event or stage and has no duration.
 - `milestone-has-completion-criteria`: each milestone has clear conditions for its completion.
-- `schedule-has-start-and-finish-milestones`: the schedule has a start milestone and a finish milestone.
+- `schedule-has-start-and-finish-milestones`: the schedule has a start milestone and a finish milestone, with no work before the start milestone and all of the scope done before the finish milestone.
 - `work-is-not-a-milestone`: no work is represented as a milestone.
 - `keep-milestones-few`: the milestones are few enough that the activity sequences driving them stay easy to identify.
 - `document-standard-milestones`: where a standard set of milestones is used and documented, each entry has a description, completion criteria, a work-breakdown reference and a deciding authority.
-- `one-place-for-the-target-date`: each target ship date is tracked in one place.
-- `link-milestones-by-logic-not-fixed-dates`: every activity and milestone is joined by logic links, each activity with a predecessor and a successor.
+- `one-place-for-the-target-date`: each target ship date is tracked in one place, and every level of schedule reporting is drawn from that one schedule.
+- `link-milestones-by-logic-not-fixed-dates`: every activity and milestone is joined by logic links, each activity with a predecessor and a successor, and each milestone date is calculated through that logic, not placed by a fixed date.
 - `justify-missing-logic`: every activity missing a predecessor or successor, other than the start and finish milestones, is justified in the schedule documentation.
 - `no-hard-constraints-in-the-baseline`: the baseline and the official status updates carry no hard date constraint.
 - `justify-unavoidable-hard-constraints`: every unavoidable hard date constraint names its controlling outside event in the basis document.

--- draft-2.md
+++ draft.md
@@ -306,11 +306,49 @@
 
 Most of the practice comes from the US Government Accountability Office's Schedule Assessment Guide (GAO-16-89G), a primary government standard for schedule quality: milestones as zero-duration events, logic links over fixed dates, the critical path, the status date, explicit contingency, the baseline and the narrative that explains each date change. NASA's Schedule Management Handbook independently states most of the same practice: zero-duration milestones, logic for every activity, explicit margin that float does not count towards, a single status date and baseline comparison. The UK's Association for Project Management states the same logic and critical-path practice independently. GAO is written for large government programmes; the rules carry most of its practice at SHOULD, and its schedule risk analysis is a MAY, since few software teams run one, and NASA lists several other ways to size margin. Where GAO itself says "must", the rules do too: an activity missing logic and an unavoidable hard constraint must each be justified. Both apply only on a departure from the SHOULD rules, so they do not make those rules absolute.
 
-The cycle rule and the two justification rules, `justify-missing-logic` and `justify-unavoidable-hard-constraints`, are the MUSTs. A loop makes an activity its own predecessor, so no date can be computed across it: GAO says so, Microsoft Project cannot calculate dates across one, and a complete topological order exists if and only if the graph has no cycle. The trackers differ on how a cycle is caught. Jira does not stop one being made and Atlassian's advice is to detect it afterwards, while Microsoft Project offers to cancel the action. The earlier text concluded that a topological sort the team runs itself is the dependable check, and required one in the earlier rule named "check-chains-by-topological-sort"; no source fixes the method, so it is now the team's `cycle-check-method`, with that sort as its earlier setting, and the rule is `check-chains-for-cycles`.
+The cycle rule and the two justification rules, `justify-missing-logic` and `justify-unavoidable-hard-constraints`, are the MUSTs. A loop makes an activity its own predecessor, so no date can be computed across it: GAO says so, Microsoft Project cannot calculate dates across one, and a complete topological order exists if and only if the graph has no cycle. The trackers differ on how a cycle is caught. The earlier wording drew a conclusion from that difference:
+
+Jira does not stop one being made and Atlassian's advice is to detect it afterwards, while Microsoft Project offers to cancel the action, so a topological sort the team runs itself is the dependable check.
+
+The slot verdict on the earlier rule named "check-chains-by-topological-sort" replaced that conclusion: the claims jira-cyclic-links-detected-after and ms-project-refuses-circular-dependency keep the tracker facts, but no source fixes the method, so the check is now the team's `cycle-check-method`, with that sort as its earlier setting, and the rule is `check-chains-for-cycles`. The earlier review bar and reviewer list named the sort too; their earlier wording was:
+
+The dependency chains hold no cycle, as shown by a topological sort of the exported links, and any cycle found was reported.
+
+A cycle in the dependency chains; no topological-sort check over the exported links; a failed check that does not name its cycle.
+
+By the same slot verdict, both now name the team's `cycle-check-method` in place of the topological sort; the cycle itself and the unreported cycle stay, as `milestone-chains-have-no-cycles` and `report-the-cycle-found`, both supported.
 
 The trackers supply the moving parts. GitHub milestones carry a due date and a completion percentage, GitHub issue dependencies record what blocks what, and GitHub Projects status updates carry a status, dates and a message. Linear milestones show completion and make a date optional, its project dependencies are end-to-start, and its project updates carry a health indicator and text on challenges. Jira plans mark dependencies at risk, warn of overdue work, and flag blocked items. The Kanban Guide and the Scrum Guide add the forecasting and the handling of impediments: Kanban's service level expectation pairs an elapsed time with a probability drawn from cycle-time history, and the Scrum Guide counts burn charts as useful but no substitute for empiricism. McConnell's cone of uncertainty warns against committing early; SAFe commits one increment and forecasts the next two.
 
-The earlier text described critical chain as centring on keeping resources at a constant utilisation; the research holds only that it is resource based and pools time from task estimates into buffers, so `critical-chain-is-an-option` now says that.
+The earlier wording described critical chain by resource utilisation, in its rule and in its build line, word for word, as follows. **critical-chain-is-an-option**: A team MAY schedule by critical chain, which centres on keeping resources at a constant utilisation, instead of by critical path, which centres on the activities. (claim: critical-path-vs-critical-chain)
+
+`critical-chain-is-an-option`: where the team schedules by critical chain instead of critical path, the schedule is built around keeping resources at a constant utilisation.
+
+The supported verdict on `critical-chain-is-an-option` rests on the claims critical-path-vs-critical-chain and critical-chain-uses-buffers, and neither source says critical chain keeps resources at a constant utilisation: they hold only that it is resource based and pools time taken out of task estimates into buffers, so the rule and its build line now say that.
+
+Four rules keep their earlier meaning, reworded or with more citations. The earlier wording of the first was, word for word, as follows. **link-milestones-by-logic-not-fixed-dates**: Milestones and the activities between them SHOULD be sequenced by logic links, each activity having at least one predecessor and one successor, rather than placed by fixed dates. (claims: sequence-with-logic, missing-logic-justified, hard-constraints-defeat-cpm, github-define-blocked-by-and-one-target-date, linear-project-dependencies, jira-plan-dependencies)
+
+Its supported verdict keeps it as `link-milestones-by-logic-not-fixed-dates`, which adds, by the claim milestone-dates-calculated-from-logic, that milestone dates are calculated through the logic, and cites avoid-hard-date-constraints as well. The earlier wording of the second was, word for word, as follows. **estimate-without-padding**: Activity durations SHOULD be estimated for most likely conditions, with no padding or margin for risk inside them. (claim: risk-margin-not-padding)
+
+Its supported verdict keeps `estimate-without-padding` word for word, still on the claim risk-margin-not-padding. The earlier wording of the third was, word for word, as follows. **commit-after-uncertainty-narrows**: A team SHOULD NOT commit to a milestone date until the decisions that narrow the uncertainty in its estimate have been made. (claim: commit-after-cone-narrows)
+
+Its supported verdict keeps `commit-after-uncertainty-narrows` word for word, now citing the claim early-commitments-sabotage-projects beside commit-after-cone-narrows. The earlier wording of the fourth was, word for word, as follows. **explain-every-milestone-date-change**: Each status update SHOULD give the status of the key milestone dates, the finish date included, and explain any change to them. (claim: schedule-narrative-explains-changes)
+
+The contradicted verdict on the earlier rule named "milestone-has-status-and-target-date" merged that rule into `explain-every-milestone-date-change`, which still asks each status update for the status of the key milestone dates, the finish date included, and an explanation of any change to them, and now also asks for a status such as On track, At risk or Off track, by the claims linear-project-health-updates and github-status-updates, while a milestone's own date stays optional by linear-milestones-optional-date.
+
+The earlier wording of the blocked milestone's build line was a must-hold check:
+
+`blocked-milestone-has-issue-or-concern`: no milestone is blocked without a corresponding issue or concern.
+
+The contradicted verdict on `blocked-milestone-has-issue-or-concern` replaced it: by the claims github-issue-dependencies, jira-flag-impediment and prince2-issue-includes-concern, each blocked milestone is recorded as blocked by a corresponding issue or concern, through a blocked-by link or a flag, at SHOULD.
+
+The earlier review bar and reviewer list required progress to be tracked more often than it is reported; their earlier wording was:
+
+Every update is taken against a valid status date, on a regular cadence, and progress is tracked more often than it is reported.
+
+A schedule left without regular updates, or progress tracked no more often than it is reported.
+
+The contradicted verdict on the earlier rule named "track-more-often-than-reported" replaced that requirement: the claim consider-tracking-finer-than-reporting says only that managers should consider tracking more often than they report, so it is now the MAY `consider-tracking-more-often-than-reported`, and neither bar requires it; the status date and the regular cadence stay, under `status-against-a-status-date` and `update-on-a-regular-cadence`.
 
 An earlier second check found twelve claims supported only in part, and their trust was lowered: logic sequencing (no source says it lets progress be measured), hard constraints and the status date (GAO does not call either a "common error"), Microsoft Project's cancel option (not stated as the default), the critical-chain buffers, the risk-analysis inputs, GitHub's status values, Spolsky's evidence-based scheduling and his remark on halfhearted schedules, the Product Goal as a contrast to dated milestones, Linear cycles as "not a milestone", and the FAA example of standard milestones. No rule citing them carries MUST, and the rules are worded to what the quotes hold. This research's second check found two claims supported only in part: Jira's flag (its quote does not say "impediment") and rolling-wave planning (its quote holds only the near-term detail). Neither carries a MUST, and `plan-near-term-in-detail` says only what the quote holds.
 

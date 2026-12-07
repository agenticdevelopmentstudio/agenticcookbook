--- draft-2.md
+++ draft.md
@@ -73,15 +73,15 @@
 
 ## Rules
 
-### Finding dependencies
+### Finding and recording dependencies
 
 - **identify-dependencies-during-planning**: A team SHOULD identify its dependencies during planning, together with the other teams, stakeholders and partners who know of hidden ones, and including the inbound dependencies other projects raise (claims: identify-dependencies-in-planning-with-others, safe-pi-planning-identifies-dependencies)
 - **map-internal-and-external-dependencies**: A team SHOULD map each dependency it waits on, such as another team completing a component, an approval, a support function, a vendor or a decision from above, and mark whether it is internal, under the team's control, or external, beyond it (claims: internal-and-external-dependency-classes, dependency-examples-team-approval-vendor, support-functions-and-external-entities-main-delay)
 - **test-assumed-dependency**: A delivery the team assumes another party will make SHOULD be given an owner who verifies the assumption and tests it until it is defined as a dependency, stated as what a named source delivers by the date the team needs it, rather than left assumed and taken as known to everyone (claims: test-assumed-dependency, dependency-statement-with-need-by-date, never-assume-everyone-knows)
-
-### Recording each dependency
-
 - **dependency-has-type-and-status**: Each dependency SHOULD be documented with its type, taken from the team's `dependency-type-vocabulary`, its source, its specification, its timeline and its status (claims: document-dependency-type-source-timeline, raid-entry-owner-due-date-status, internal-and-external-dependency-classes, dependency-type-taxonomies-vary)
+
+### Owners and need-by dates
+
 - **dependency-owner-agreed-on-both-sides**: Each dependency SHOULD have agreed ownership of its management actions, with an owner who tracks its progress (claims: dependency-has-agreed-owner, raid-entry-owner-due-date-status, apm-common-difficulties)
 - **dependency-confirmed-by-other-side**: Each dependency SHOULD be communicated to the owner of the other project or team, so that the other side confirms it and tracks it in its own dependency log (claim: other-side-confirms-dependency)
 - **dependency-has-need-by-date**: Each dependency SHOULD carry the date by which it is needed (claims: dependency-statement-with-need-by-date, raid-entry-owner-due-date-status, apm-common-difficulties)
@@ -119,7 +119,7 @@
 
 ### Reducing dependencies
 
-- **reduce-dependencies-before-tracking**: Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams, so that each team can complete its work without waiting on another (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)
+- **reduce-dependencies-before-tracking**: Teams and their technical architecture SHOULD be organised to minimise the dependencies between teams before the dependencies that remain are tracked, so that each can complete its work without waiting on another (claims: reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance)
 - **rescope-to-remove-difficult-dependency**: In extreme circumstances, a project MAY be re-scoped to remove a difficult dependency, for example by bringing its delivery within the project's control (claim: rescope-to-remove-dependencies)
 
 ## Slots
@@ -163,7 +163,7 @@
 
 | Category | Description | Internal or external | Owner | Confirmed by | Need-by | Status | Blocked because | Days blocked |
 |---|---|---|---|---|---|---|---|---|
-| Dependency | Identity team delivers the token-refresh endpoint | External | Priya (mobile) | Sam (identity), in the identity team's log | 2026-12-15 | Blocked | Waiting on security review | 4 |
+| Dependency | Identity team delivers the token-refresh endpoint | External | Priya (mobile) | Sam (identity), in the identity team's log | 2026-12-15 | Blocked | Waiting on security review | 4 days |
 
 The blocked item it holds up, in a tracker: the offline sign-in issue is "blocked by" the token-refresh issue, carries the board's Blocked icon, and is linked to the release milestone it affects.
 
@@ -175,6 +175,7 @@
 
 - No rule is a MUST in this version: `dependency-has-type-and-status`, that every dependency has a type and a status, and `blocked-dependency-linked-to-affected-work`, that every blocked or at-risk dependency is linked to the issues, milestones and deliverables it holds up, are SHOULD rules, each kept or its departure stated.
 - Each SHOULD rule is kept or its departure is stated: `identify-dependencies-during-planning`, `map-internal-and-external-dependencies`, `test-assumed-dependency`, `dependency-has-type-and-status`, `dependency-owner-agreed-on-both-sides`, `dependency-confirmed-by-other-side`, `dependency-has-need-by-date`, `need-by-date-agreed-with-source`, `dependency-status-values`, `track-dependency-availability-and-status`, `review-dependencies-at-regular-points`, `stale-status-is-a-signal`, `include-dependencies-in-status-reports`, `report-dependency-changes`, `flag-at-risk-or-blocked-dependencies`, `blocked-dependency-linked-to-affected-work`, `record-blocker-reason`, `keep-resolved-dependency-blockers`, `at-risk-dependency-logged-as-risk`, `at-risk-dependency-reviewed-against-milestones`, `escalate-unresolved-blocked-dependency`, `escalate-when-forecast-to-miss-need-by-date`, `plan-for-late-dependency-delivery`, `reduce-dependencies-before-tracking`.
+- For `reduce-dependencies-before-tracking`, the team structure was considered for dependencies it could remove; the check asks no more than the rule, so it does not require that any one dependency was removed.
 - Each rule that names a slot was checked against the team's setting of it: `dependency-has-type-and-status` against `dependency-type-vocabulary`, `dependency-status-values` against `dependency-status-vocabulary`, `review-dependencies-at-regular-points` against `dependency-review-cadence`, and `escalate-unresolved-blocked-dependency` against `blocked-dependency-escalation-threshold`.
 - Each MAY rule is noted where it was used: `count-days-dependency-blocked`, `analyse-resolved-blockers`, `coordinate-directly-with-the-other-team`, `rescope-to-remove-difficult-dependency`.
 
@@ -215,7 +216,7 @@
 
 The usual failures with dependencies are that a dependency is never identified, that nobody agrees who owns it, and that what is needed, and by when, cannot be pinned down early. The rules answer each in turn: find dependencies in planning with the people who know of them, agree an owner and have the other side confirm the dependency, and state a need-by date agreed with the source. A dependency is easily confused with an assumption, and one obvious to some people is invisible to others, which is why an assumed delivery is tested until it can be stated as a dependency. A blocked dependency's reason rests on the practitioners and on Jira's flag comment, so it is a recommendation; the count of days blocked is an option, so that it matches task breakdown's `blocker-records-dates`; and keeping resolved blockers is a recommendation, because Leopold and Magennis say it emphatically ("DON'T THROW THE BLOCKER POST-ITS AWAY!"), which matches task breakdown's `keep-resolved-blockers`. A record nobody updates goes stale, which is why the rules ask for regular review, a preset status list and a stale status treated as a warning. The trackers all link a blocked item to its blocker and flag it visibly, which is the basis of the flagging rule.
 
-Most rules are recommendations because the sources are: APM, the University of Essex and Atlassian write "should", "needs" and "consider", and none makes any field mandatory for every dependency. The previous version held two MUST rules, the prior text kept for the owner: the research supports a type and status on each dependency, and a link from a blocked dependency to the work it affects, only at SHOULD, so both are now written afresh from the research at SHOULD rather than kept as must-hold checks for the owner to decide. A second check found several claims only partly supported by their quotes, among them the RAID-log fields, the internal-and-external classes, the Azure Boards and Jira Plans markers and the regular-review points, which is a further reason no rule here is a MUST; review "when a change is proposed" and an intermediate class between projects of one organisation are left out of the rules because their quotes do not hold them.
+Most rules are recommendations because the sources are: APM, the University of Essex and Atlassian write "should", "needs" and "consider", and none makes any field mandatory for every dependency. The earlier text held two MUST rules, each kept with no exception: `dependency-has-type-and-status`: every dependency has a type and a status; `blocked-dependency-linked-to-affected-work`: every blocked or at-risk dependency is linked to the milestones or todos it affects. The two MUST rules were the prior text kept for the owner: the research supports a type and status on each dependency, and a link from a blocked dependency to the work it affects, only at SHOULD, and whether they stay must-hold checks was the owner's decision, which the routing has now settled at SHOULD, so both are written afresh from the research at SHOULD. A second check found several claims only partly supported by their quotes, among them the RAID-log fields, the internal-and-external classes, the Azure Boards and Jira Plans markers and the regular-review points, which is a further reason no rule here is a MUST; review "when a change is proposed" and an intermediate class between projects of one organisation are left out of the rules because their quotes do not hold them.
 
 Several other questions the previous version left open for the owner are now settled by the research: which status vocabulary a dependency uses (the trackers' On track, At risk and Off track for projects, plus Blocked, or another set) is the team's own `dependency-status-vocabulary` setting; what a dependency's type means (internal or external, inward or outward, mandatory or discretionary, or what it is on) is the team's own `dependency-type-vocabulary` setting; when a blocked or at-risk dependency is escalated (at a review cadence, once its need-by date is forecast to be missed, or at a named forum) is answered by `escalate-when-forecast-to-miss-need-by-date` for a forecast miss and by the team's `blocked-dependency-escalation-threshold` for a blocked one; and whether a dependency at risk is also entered in the risk register or stays only in the dependency record is answered by `at-risk-dependency-logged-as-risk`, which registers it on the risk log ([adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63)). No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples. The internal-or-external mark of `map-internal-and-external-dependencies` classifies a dependency by whether it is under the team's control; the type the team's `dependency-type-vocabulary` gives it may use that scheme or another.
 

--- draft-1.md
+++ draft.md
@@ -10,7 +10,7 @@
 author: Mike Fullerton
 copyright: 2026 Mike Fullerton
 license: MIT
-summary: "Keep a risk register: record threats and opportunities as found, one owner and response each, review at a set interval, escalate early, close into issues."
+summary: "Keep a risk register: record threats and opportunities as found, one owner and response each, review at a set interval, escalate in time, close into issues."
 platforms: []
 tags:
   - risk-tracking
@@ -48,7 +48,7 @@
 
 # Risk Tracking
 
-Identify a project's risks early, from anyone, and record each one in a register as soon as it is seen: described as cause, event and effect, with its raiser, its status, the product it concerns and one named owner. Decide for each risk whether it needs action now or is watched, choose its response by weighing cost against benefit, review the register on a planned cadence so no open risk goes stale, escalate what exceeds tolerance, and close a risk that has happened into an issue. Record opportunities as well as threats, keep the register to the significant risks and visible to everyone it concerns, and treat early escalation as good practice, not failure.
+Identify a project's risks early, from anyone, and record each one in a register as soon as it is seen: described as cause, event and effect, with its raiser, its status, the product it concerns and one named owner. Decide for each risk whether it needs action now or is watched, choose its response by weighing cost against benefit, review the register on a planned cadence so no open risk goes stale, escalate what exceeds tolerance, and close a risk that has happened into an issue. Record opportunities as well as threats, keep the register to the significant risks and visible to everyone it concerns, and treat escalation in good time as good practice, not failure.
 
 This guideline covers how a delivery team identifies, records, owns, reviews, responds to and closes project risks and open concerns, in a risk register, a RAID log or the team's tracker. It does not cover issues: a risk that has happened is raised as an issue under [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91), which covers issue severity and triage. A dependency at risk reaches this register from [adc.guideline.planning.project-management.dependency-tracking](cookbook:3f978ba7-c8c1-4b53-8fda-12e5a6966b75). How a risk record links to milestones, tasks and other project records belongs to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660); only what a risk record itself carries is this guideline's. Technical risks of one practice, such as backup and recovery or feature flags, belong to their own guidelines. Three values are the team's to set, and are declared under Slots: how often risks are reviewed, the set of responses a risk is chosen from, and the tolerance above which a risk is escalated. Following it means keeping each SHOULD rule below or stating why a register departs from it; the MAY rules are options.
 
@@ -103,12 +103,12 @@
 
 - **agree-escalation-criteria**: A team SHOULD agree clear criteria for when a risk is escalated. (claims: orange-book-timely-escalation, orange-book-agreed-triggers, nao-escalation-criteria)
 - **escalate-risks-beyond-tolerance**: A risk whose exposure exceeds or threatens the team's `risk-tolerance-threshold` SHOULD be escalated in good time rather than accepted. (claims: prince2-escalate-when-tolerance-threatened, prince2-accept-not-beyond-tolerance, nao-escalation-criteria, nao-monthly-review-example, orange-book-timely-escalation, prince2-probability-impact-grid-example)
-- **escalate-early-without-blame**: A team SHOULD escalate a risk as early as it can, a risk that affects several teams escalated to the level that manages them all, and treat the escalation as good practice rather than failure. (claims: prince2-escalation-not-failure, orange-book-timely-escalation, ptc-escalate-multi-team-risks)
+- **escalate-early-without-blame**: A team SHOULD escalate a risk in good time, a risk that affects several teams escalated to the level that manages them all, and treat the escalation as good practice rather than failure. (claims: prince2-escalation-not-failure, orange-book-timely-escalation, ptc-escalate-multi-team-risks)
 
 ### Tooling
 
 - **keep-risk-scoring-simple**: A team MAY score each risk simply, as its probability multiplied by its impact, rather than with a scoring model that needs excessive interpretation. (claims: atlassian-probability-times-impact, ilx-overly-complex-scoring, pmbok8-quantitative-not-always-needed)
-- **track-risks-in-the-team-tracker**: A team MAY keep its risk register in the tracker it already works in, as a custom issue type with structured fields such as impact or priority, or as part of an integrated log of risks, actions, decisions, assumptions and issues. (claims: prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, jira-work-types-customizable, atlassian-raid-in-jira, iso-record-and-report-outcomes)
+- **track-risks-in-the-team-tracker**: A team MAY keep its risk register in the tracker it already works in, as a custom issue type with structured fields such as impact or priority, or as part of an integrated log of risks, actions, decisions, assumptions and issues. (claims: prince2-register-formats, github-custom-issue-types, github-custom-issue-fields, jira-work-types-customizable, atlassian-raid-in-jira, iso-record-and-report-outcomes, scrum-controls-risk-by-iteration)
 - **flag-project-at-risk**: A team MAY mark a project its risks threaten with a health indicator such as on track, at risk or off track. (claim: linear-health-at-risk)
 
 ## Slots
@@ -179,7 +179,7 @@
 
 Checks that the team looks for risks beyond its own control and keeps surfacing new ones, and that every known risk is in the register, entered as soon as it was seen. Checks that each entry has its own identifier, a cause, event and effect description distinct from every other entry, the product it concerns, its raiser, a status that shows whether it is active or closed and how far its response has got, a kept status history and its proximity. Checks that each risk has one named owner who is the person most capable of managing it, that no one holds too many risks, and that each response names its actionee. Checks that each risk was evaluated to act now or watch, that its response was chosen from the team's options by weighing cost against benefit, that escalation criteria exist, and that no risk beyond tolerance was accepted instead of escalated. Checks that the team has a planned review cadence with a named responsibility, that the register is checked for new or revised risks at each review, that no open risk has gone unreviewed and the register is current, and that a risk whose event happened was closed and raised as an issue. Notes whether the team scores risks simply, keeps the register in its tracker, and flags project health or overdue updates.
 
-Checks too that the register holds opportunities as well as threats and only risks that name a specific event, that it is open to the team and its stakeholders, that every owned risk has a response beyond its owner, that each accepted risk says why, and that risks were escalated early rather than held back. Checks that the team has stated its `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold`, and that its reviews, responses and escalations follow them.
+Checks too that the register holds opportunities as well as threats and only risks that name a specific event, that it is open to the team and its stakeholders, that every owned risk has a response beyond its owner, that each accepted risk says why, and that risks were escalated in good time rather than held back. Checks that the team has stated its `risk-review-interval`, `risk-response-vocabulary` and `risk-tolerance-threshold`, and that its reviews, responses and escalations follow them.
 
 ## A complete review must establish
 
@@ -221,7 +221,7 @@
 - `risk-becomes-issue-when-it-happens`: each risk whose event happened is closed and raised as an issue.
 - `agree-escalation-criteria`: clear escalation criteria are agreed.
 - `escalate-risks-beyond-tolerance`: every risk beyond the team's `risk-tolerance-threshold` was escalated, not accepted.
-- `escalate-early-without-blame`: each escalated risk was escalated when its exposure was first seen, a risk affecting several teams to the level that manages them all.
+- `escalate-early-without-blame`: each escalated risk was escalated in good time, not held back, a risk affecting several teams to the level that manages them all.
 - `keep-risk-scoring-simple`: where used, scores are probability times impact.
 - `track-risks-in-the-team-tracker`: where used, the register is a custom issue type with fields, or part of an integrated log.
 - `flag-project-at-risk`: where used, a threatened project carries a health indicator.
@@ -234,7 +234,7 @@
 
 The rules are recommendations, not requirements, because the sources state them that way: ISO 31000 uses "should", PRINCE2 "recommends" and lists the register's fields under what "should be recorded", and the Orange Book and NAO give guidance rather than mandates. Several rules rest on PRINCE2 alone, such as the raiser and proximity fields, and four claims were only partly supported by their quotes on a second check, so none carries more than SHOULD. Scoring and keeping the register in a tracker are options: the scoring rule rests on a vendor guide and a training provider's view with no study behind it, and the trackers offer custom types and fields rather than a risk record. The Scrum Guide prescribes no register at all and controls risk through short iterations, which is why a team using it may keep a lighter register than PRINCE2 describes.
 
-PRINCE2, ISO 31000 and PMBOK 8 each give opportunities their own responses, and practitioner guidance names a threats-only register as a common failure, so opportunities belong in the register. The NAO, Atlassian and PMBOK 8 commentary agree that a register crowded with tasks and worries hides the risks that matter. Ownership alone is not a response: ROAM's practitioners note that an owned risk has no plan yet, and PMBOK 8 commentary calls an unassigned response a wish. Escalation works only if it is early and carries no stigma, which PRINCE2 and the Orange Book both say.
+PRINCE2, ISO 31000 and PMBOK 8 each give opportunities their own responses, and practitioner guidance names a threats-only register as a common failure, so opportunities belong in the register. The NAO, Atlassian and PMBOK 8 commentary agree that a register crowded with tasks and worries hides the risks that matter. Ownership alone is not a response: ROAM's practitioners note that an owned risk has no plan yet, and PMBOK 8 commentary calls an unassigned response a wish. Escalation works only if it is timely and carries no stigma: the Orange Book asks for escalation in good time, and PRINCE2 says escalating is not a failure.
 
 No source fixes how often risks are reviewed, which response set a team uses, or the score at which a risk is escalated: PRINCE2 leaves timing to each project's approach, the NAO's monthly review and ROAM's weekly or fortnightly cadence are single examples, the four response sets differ, and PRINCE2's tolerance figures are an illustration set by one project board. Each is therefore a slot the team fills.
 

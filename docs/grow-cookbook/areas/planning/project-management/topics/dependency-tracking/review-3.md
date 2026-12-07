# Review: dependency-tracking

## Findings

none

## Checked

- `rules.md`, `flag-at-risk-or-blocked-dependencies`: the added "such as one a plan marks off track", "a blocked-by link with a Blocked icon" and "a Jira Impediment flag" are held by jira-plans-off-track, github-issue-dependencies and jira-flag; the rule stays at SHOULD, as jira-flag is refuted.
- `rules.md`, `at-risk-dependency-logged-as-risk`: "or threatened such as by lateness" is held by the newly cited apm-review-against-milestones ("an interdependency being late or off-spec"), and "such as mitigation or contingency" and the risk register by apm-risk-with-management-plan's quote; SHOULD matches its weakest claim.
- `rules.md`, `escalate-when-forecast-to-miss-need-by-date`: "rather than only once the date has passed" matches prince2-exception-forecast and the off-track, conflict and violated markers it cites.
- `rules.md`, `plan-for-late-dependency-delivery`: "lacking important functionality" and "taking no dependency on that delivery until it is in a form the team can evaluate for utility and quality" are gunnerson-plan-for-late's own words; SHOULD is right for a 48-trust blog matched by projectone-never-assume-on-time.
- `slots.md`, `dependency-status-vocabulary`: "where each dependency is tracked as its own project" matches github-project-status-updates ("of the project itself") and linear-health-values ("Initiative or Project").
- `recording-and-tracking-a-dependency.md`: step 5's "if the team chooses" keeps the day count at the MAY of `count-days-dependency-blocked`. Step 6's forum escalation at the threshold, with going straight to the other team as a permission, matches safe-art-sync-escalation, `escalate-unresolved-blocked-dependency` and the MAY of `coordinate-directly-with-the-other-team`. Step 7 restates `plan-for-late-dependency-delivery`. The Linear, Jira and projects-only health bullets match linear-project-dependency-violated, jira-flag, github-project-status-updates and linear-health-values.
- `intro.md`: the summary now names regular review, flagging where everyone on the affected work sees it, escalation through a named forum or by exception, and removing dependencies, in line with the rules. The scope adds task breakdown, and `cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a` is task breakdown's id.
- `a-build-must-establish.md`: the `close-dependency-when-delivery-accepted`, `plan-for-late-dependency-delivery` and `rescope-to-remove-difficult-dependency` lines ask no more than their rules (apm-rescope-extreme gives a permission, so "where used" is right).
- `a-complete-review-must-establish.md`: the `minimise-dependencies-between-teams` line says it does not require that any one dependency was removed, so it asks no more than the SHOULD. It gives no ordering, so R1.2 stays fixed.
- `what-a-reviewer-looks-for.md`: the rewritten closing sentence matches the rules. That covers the escalation route (forum or exception) of `escalate-unresolved-blocked-dependency`, "not after the date" of `escalate-when-forecast-to-miss-need-by-date`, and the risk "with a plan" of `at-risk-dependency-logged-as-risk`.
- `rationale.md`: the restored passages are each held by the research. They cover the Kanban Guide's active management (kanban-guide-unblock-and-review), Gunnerson's account "from about 2008" (gunnerson-plan-for-late trust basis) and the 17-interview preliminary study (tkalich-support-functions-external-delay). They also cover the Magennis model "reported second-hand" with "no study" (magennis-each-dependency-halves trust basis), the "DON'T THROW THE BLOCKER POST-ITS AWAY!" quote (leopold-keep-resolved-blockers, by Magennis and Leopold), the internal-or-external control mark (apm-prince2-internal-external), and PRINCE2 reached only through APM and prince2.wiki (limitations).
- `rationale.md`: the strength comparisons with task breakdown are right. `count-days-dependency-blocked` (MAY) matches task breakdown's `blocker-records-dates` (MAY), and `keep-resolved-dependency-blockers` (SHOULD) matches its `keep-resolved-blockers` (SHOULD).
- `examples.md`: the entry is labelled a dependency-log entry, not a RAID-log entry, and "4 days" is restored.
- `references.md`: the Kanban Guide reference names its May 2025 edition at the 2025.5 URL, the only Kanban source in research.json.
- No rule is a MUST. No rule cites a `-prior` claim. Every cited claim exists in research.json. The three claims the second check refuted (jira-flag, linear-update-staleness, team-topologies-define-interaction) carry nothing above SHOULD.
- `artifact.json` summary is 152 characters and describes the new text.
- `cookr roles check` compiles the builder, build-verifier, reviewer and review-verifier outputs without error.
- The disputes were each checked against research.json: no claim holds stakeholders, partners, hidden or inbound dependencies, RAID logs, single-select fields, automation advice, status meetings, steering reviews, a Scrum of Scrums, program boards, mandatory or finish-to-start types, reconciling, an owner who verifies, or "visible to everyone". The University of Essex, Atlassian RAID-log, IEEE and kanbanguides.org/english pages are not in research.json's sources. second-check.md refutes only jira-flag, linear-update-staleness and team-topologies-define-interaction.

## Rulings

- L2.1: disputed-accepted — "other teams, stakeholders and partners" and "inbound" are in none of the rule's claims (apm-joint-identification, safe-pi-planning-dependencies and the rest). The build line is written from the rule's sourced wording.
- L2.2: disputed-accepted — "reconciled before it is relied on again" is not in linear-update-staleness, the rule's only claim, which the second check refuted. The build line asks only that the overdue update is visibly marked.
- L2.3: fixed — the build line now reads "does not rely on a delivery before it can be evaluated, and allows for it arriving late, broken or incomplete".
- L2.4: fixed — the `minimise-dependencies-between-teams` review line now considers the team structure for dependencies the team could remove. It says it does not require that any one dependency was removed.
- L2.5: disputed-accepted — no claim names a RAID log, and the limitations say Atlassian's RAID-log articles could not be read. The example is labelled a dependency-log entry.
- L2.6: fixed — the example's days-blocked cell reads "4 days".
- L2.7: fixed — the intro's summary restores regular review, visibility to everyone on the affected work, escalation through a named forum or by exception, and organising teams so the dependency is not there to track.
- L2.8: fixed — the intro's scope again hands the blocked tasks inside a team's own work to task breakdown, with its link (`cookbook:f264cc0b-45d3-4593-a437-7371610c5a8a`).
- L2.9: fixed — the rationale opens with the usual failures: never identified, no agreed owner, and what is needed and by when not pinned down early.
- L2.10: disputed-accepted — "obvious to some people is invisible to others" is in no claim of research.json. The prior claim is gone and the Essex page was unread (limitations). The testing of assumptions stays in `test-assumed-dependency`.
- L2.11: fixed — the rationale restores the reason's strength, the day count as an option matching task breakdown's `blocker-records-dates` (both MAY), and keeping resolved blockers with the Leopold and Magennis quote, matching `keep-resolved-blockers` (both SHOULD).
- L2.12: fixed — the rationale restores that a record nobody updates goes stale, which is why the rules ask for regular review, a preset status list and a stale status treated as a warning sign.
- L2.13: disputed-accepted — the sentence contradicts R1.1, which was fixed and passed in round 2. The University of Essex and Atlassian were not read and no claim cites them, and four cited quotes do say "must".
- L2.14: disputed-accepted — it records the prior text's MUST rules, and old text is never evidence (criterion 4). Both rules now stand at SHOULD from their claims, so repeating the old MUSTs would misstate the rules.
- L2.15: disputed-accepted — it describes the prior text kept for an owner decision. owner-list.md holds no open item, so the sentence describes a process state that no longer holds.
- L2.16: disputed-accepted — it reports an earlier second check. The current second-check.md refutes only jira-flag, linear-update-staleness and team-topologies-define-interaction, and the rationale now names those three.
- L2.17: disputed-accepted — the owner list has no open questions. "Mandatory or discretionary" comes from the unread PMBOK Guide (limitations). Each slot is declared in `## Slots` and named by its rule.
- L2.18: fixed — the rationale restores "No source fixes a type vocabulary, a status vocabulary, a review cadence or an escalation threshold, so each is a slot; PRINCE2 sets its tolerances per project and stage and gives only examples".
- L2.19: fixed — the rationale restores the internal-or-external control mark of `map-internal-and-external-dependencies` beside the team's `dependency-type-vocabulary`.
- L2.20: disputed-accepted — gunnerson-scout-the-component is now a cited claim, so the clause about the second check rejecting the scouting advice is false against the current research. "Most teams assume the opposite" is not in gunnerson-plan-for-late's quote. The sourced part, one engineer's archived account from about 2008, is restored.
- L2.21: fixed — the rationale restores the 17 interviews and calls the result a preliminary qualitative one, per tkalich-support-functions-external-delay.
- L2.22: disputed-accepted — team-topologies-define-interaction is about defining interaction, not removing dependencies, and less-feature-teams-minimise's quote has no Scrum of Scrums. The rationale names GovS 002, LeSS and DORA.
- L2.23: fixed — the rationale restores the practitioner teaching model, "reported second-hand and naming no study", and its use for direction only.
- L2.24: fixed — the rationale names the PMBOK Guide, ISO 21502 and ISO 31000 as unread.
- L2.25: fixed — the rationale restores that PRINCE2 was reached only through secondary sources, APM's quotation and prince2.wiki, used by the internal-and-external and escalation rules.
- L2.26: fixed — the rationale restores that the Kanban Guide has items in the workflow actively managed, unblocking blocked work included.
- L2.27: disputed-accepted — "stakeholders and partners" and "hidden dependencies" are in no claim. Step 1 is written from apm-joint-identification and safe-pi-planning-dependencies.
- L2.28: disputed-accepted — "gets an owner who verifies it" is in none of apm-test-assumption, apm-dependency-statement or projectone-never-assume-on-time.
- L2.29: fixed — the rationale restores that APM documents the dependency's source and specification and has the two sides sign off an agreement of commitments and responsibility.
- L2.30: disputed-accepted — that the dependency appears in the other side's log rests on the University of Essex page, which the limitations record as unread.
- L2.31: disputed-accepted — no claim mentions a single-select field or a date field.
- L2.32: disputed-accepted — no claim holds GitHub recommending automated updates.
- L2.33: disputed-accepted — "status meetings" and "steering reviews" are in no claim. The supported review points are the examples of `dependency-review-cadence`.
- L2.34: fixed — how-to step 6 restores taking a block that cannot be cleared locally to the forum the method names at the team's `blocked-dependency-escalation-threshold`, and going straight to the other team.
- L2.35: fixed — how-to step 7 restores planning as if a delivery may arrive late, broken or incomplete until it can be evaluated.
- L2.36: fixed — the Linear bullet restores that its project dependencies draw blocking relationships on the timeline, a violated one in red.
- L2.37: disputed-accepted — the Flagged field, its one Impediment value and the optional comment are restored. "Visible to everyone in the space" is not in jira-flag's quote, which the second check refuted.
- L2.38: disputed-accepted — jira-plans-off-track's quote holds only the red off-track arrow. Blocks links, the program board, schedule calculation and an off-track filter are in no claim.
- L2.39: disputed-accepted — no claim describes a RAID log, and Atlassian's RAID-log articles were unread (limitations).
- L2.40: disputed-accepted — no claim says trackers give a dependency no owner, need-by date or status. The limitation says only that no primary source fixes the record's fields.
- L2.41: fixed — the tools list restores that Linear's and GitHub's health values apply to projects, not to single dependencies.
- L2.42: disputed-accepted — the University of Essex page failed with a TLS error, is not in research.json's sources, and no claim cites it.
- L2.43: disputed-accepted — Atlassian's RAID-log and project-dependency articles did not render, are not in research.json's sources, and no claim cites them.
- L2.44: disputed-accepted — the IEEE Computer Society article is not in research.json's sources and no claim cites it.
- L2.45: disputed-accepted — the reference names the May 2025 edition. https://kanbanguides.org/english/ is not in research.json's sources.
- L2.46: disputed-accepted — it is the prior rule's wording, citing claims absent from research.json. "Stakeholders and partners" and "inbound dependencies" are in no current claim.
- L2.47: disputed-accepted — it is prior wording citing absent claims. "An owner who verifies" and "taken as known to everyone" are in no current claim.
- L2.48: disputed-accepted — it is prior wording citing a claim absent from research.json. Reconciling is not in linear-update-staleness.
- L2.49: fixed — the rule restores "such as one a plan marks off track", "everyone working on the affected work can see it", the blocked-by link and the Jira Impediment flag.
- L2.50: disputed-accepted — "to find which kinds of blocker recur and cost most" is not in leopold-cluster-blockers, the rule's only claim.
- L2.51: fixed — the rule restores a dependency "threatened such as by lateness" (now citing apm-review-against-milestones), registration on the risk log, and "such as mitigation or contingency".
- L2.52: fixed — the rule reads "rather than only once the date has passed".
- L2.53: fixed — the rule restores "lacking important functionality" and "taking no dependency on that delivery until it is in a form the team can evaluate".
- L2.54: disputed-accepted — restoring "before the dependencies that remain are tracked" would undo R1.2, which found that ordering in none of the rule's claims.
- L2.55: disputed-accepted — "mandatory and discretionary" and the sequencing types come from the unread PMBOK Guide (limitations). No claim holds them.
- L2.56: disputed-accepted — the RAID log's status values are in no claim (Atlassian's RAID-log article unread, limitations).
- L2.57: fixed — the reviewer paragraph restores "issues, milestones and deliverables", "why it is blocked", "a dependency threatening the project … with a plan", "through a named forum or by exception" and "not after the date".

## Lint

lint-artifact on `cookbook/guidelines/planning/project-management/dependency-tracking`: a guideline, compiled with `cookr compile`. `cookr validate` passes. The only `prior-rule-kept` rows it reported were for other guidelines.

- PASS: FM-01 to FM-13 (including FM-06 and FM-11a), GF-02, GF-03, gf-named-rules, gf-rule-cites-research (31 rules), gf-research-folder, gf-roled-parts, conformance-statement, guideline-defines-scope, informative-part-says-so, references-marked-normative-or-informative, gf-change-history
- WARN: GF-01 / summary-complete-in-itself. The intro's first paragraph is now five sentences, and the lint check expects 1 to 3. The rule itself (`summary-complete-in-itself`, SHOULD) asks only that the summary be succinct and complete in itself, and these five short sentences are, so this is not raised as a finding.
- WARN: GF-04. There is no `## Compliance` heading. The review-bar and build-bar parts cover the same ground.
- Summary: Pass 27 | Warn 2 | Fail 0. RESULT: CLEAN

lint: clean

verdict: pass

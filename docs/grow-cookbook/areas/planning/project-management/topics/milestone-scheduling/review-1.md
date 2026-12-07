# Review: milestone-scheduling

## Findings

- Informative how-to text that states a SHOULD rule as absolute (guideline-formatting `informative-text-not-normative-sounding`; cross-consistency with the rules' keywords). Every instance: (1) `taking-a-status-update.md` step 1, "never simply today or the last save", restates `status-date-is-not-view-or-save-date`, a SHOULD NOT, as "never"; (2) `building-a-milestone-schedule.md` step 7, "From then on a date moves only through the team's change control, and so does each allocation of contingency", restates `keep-a-baseline-and-report-variance` and `contingency-under-change-control`, both SHOULD, as "only". The builder skill compiles these parts, so a builder reads a stronger requirement than the rule sets. Fix: reword without the absolutes, e.g. step 1 "the date the update is as of, rather than today or the last save"; step 7 "From then on a date moves through the team's change control, and so does each allocation of contingency."

## Checked

- Every rule in `rules.md` (42) ends with exactly one citation, and every cited id is a claim of research.json named by some verdict; no rule cites a `-prior` claim (scripted check).
- Every non-prior claim in research.json is cited by at least one rule, so no `supported` or `new` verdict is left without a rule; all six `new` verdicts have rules (`milestone-has-completion-criteria`, `float-is-not-contingency`, `contingency-under-change-control`, `find-variance-cause-and-impact`, `reforecast-work-left-before-the-status-date`, `plan-near-term-in-detail`).
- Strength: the three MUSTs follow mandating sources: `justify-missing-logic` and `justify-unavoidable-hard-constraints` rest on GAO's own "must", and `milestone-chains-have-no-cycles` on GAO's "cannot validly exist", Microsoft Project's inability to calculate across a loop and the topological-order theorem; none cites a refuted claim. The two refuted claims, `jira-flag-impediment` and `rolling-wave-near-term-detail`, are cited only by SHOULD/MAY rules (`identify-at-risk-or-blocked-milestones`, `blocked-milestone-has-issue-or-concern`, `plan-near-term-in-detail`).
- No rule is stronger than its cited claims; GAO "should consider" gives `consider-tracking-more-often-than-reported` a MAY, and the option-style claims (critical chain, risk-analysis sizing next to NASA's other methods, standard milestones as FAA's example, SAFe, Shape Up, burn charts) give MAYs.
- Contradicted rules replaced from the routed claims, not in prior words: `track-more-often-than-reported` became `consider-tracking-more-often-than-reported` (MAY); `milestone-has-status-and-target-date` merged into `explain-every-milestone-date-change` at SHOULD with "its target date where it has one" (Linear's optional date); `blocked-milestone-has-issue-or-concern` rewritten at SHOULD from the GitHub, Jira and PRINCE2 claims. Compared against current.md: no prior wording survives.
- Slot: `cycle-check-method` is declared in `## Slots` with its permitted values and default (the old topological-sort value as the team's setting until it names another); `check-chains-for-cycles` names the slot and fixes no value; how-to, review bar and rationale treat the sort as the default only.
- renames.json maps all three renamed/merged rules to their survivors, and artifact.json's `rule_aliases` carry them.
- Overlaps checked and judged distinct practices: `milestone-marks-a-key-event` / `work-is-not-a-milestone` (what a milestone is vs where work goes), `define-and-sequence-milestones` / `link-milestones-by-logic-not-fixed-dates`, `link-milestones-by-logic-not-fixed-dates` / `no-hard-constraints-in-the-baseline`, `explain-every-milestone-date-change` / `document-schedule-changes` (GAO lists them separately), `status-against-a-status-date` / `reforecast-work-left-before-the-status-date`, `milestone-chains-have-no-cycles` / `check-chains-for-cycles` / `report-the-cycle-found`. No real splits or open questions on the owner list; none settled in the text.
- `## A build must establish` has one line per named rule and none extra (`cookr roles check`: ok, 42 rules, no findings, four skills compiled).
- The example code runs as stated: prints `30 ['start', 'api-freeze', 'beta', 'launch']`, and with `start` depending on `launch` prints the quoted cycle message (stable across hash seeds).
- Frontmatter: summary is 153 characters and describes the new text; tags fit; `related` UUIDs (dependency-tracking, task-breakdown, project-record-linking) resolve in index.json and match the intro's scope hand-offs; `references` cover every cited source URL and match references.md.
- Template: roled parts in order (intro, rules, slots, how-tos, examples, review focus, review bar, build bar, rationale, references, history); informative parts say so; references marked informative.

## Lint

/lint-artifact on the guideline (compiled to a scratch doc, plus `cookr validate`): Pass 17 | Warn 2 | Fail 0, RESULT: CLEAN.

- PASS: frontmatter FM-01 to FM-13 (complete meta, UUID, semver, MIT, H1 matches title, Change History present, no placeholders); `cookr validate` reports nothing for this artifact (its only errors are `undeclared-slot` on other guidelines' rules).
- PASS: GF-01/summary statement, GF-02 grouped rules, GF-03 keywords, gf-roled-parts, gf-named-rules, gf-rule-cites-research, gf-research-folder, slot `cycle-check-method` declared and named, references marked informative, conformance statement and scope.
- WARN: keep-rule-lists-short: "Defining milestones" holds 9 rules, above the guidance of seven.
- WARN: GF-04: no `## Compliance` section; the build-bar and review-bar parts fill that role (informational).
- `cookr roles check`: ok, 42 rules, no findings.

lint: clean

verdict: fail

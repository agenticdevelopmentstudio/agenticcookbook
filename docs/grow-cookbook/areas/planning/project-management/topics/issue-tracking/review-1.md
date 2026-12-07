# Review: issue-tracking

## Findings

- `rules.md` (with `slots.md`, `a-build-must-establish.md`, `triaging-a-new-issue.md`): two rules leave a value to the team without declaring it as a slot. This breaks guideline-formatting `declare-values-left-to-implementer`: each value a guideline leaves to the team is declared in `## Slots` and named by the rule that uses it. It also breaks the routing's own pattern, where a practice whose value no source shares becomes a slot. Both instances:
  1. **close-unanswered-info-requests** ("did not answer within a wait the project sets"). research.md says the waits differ by source: none stated, 20 days, three months.
  2. **escalate-unresolved-after-time-limit** ("still open past an agreed point, such as the end of the release cycle or a time limit set by its priority"). The claims give only source-specific points: Mozilla's end of release cycle, GitLab's SLO and Linear's priority SLAs.

  Fix: declare two slots in `slots.md`, one item each, each saying what the value is and the values it takes. Suggested names are `info-request-wait` (a duration) and `severe-issue-review-point` (a point such as a release-cycle end, or a duration from filing). Make each rule require the team's `<slot>` in place of the open wording. Update the matching build-bar lines, how-to step 7 ("the project's wait") and the review-bar and reviewer bullets that mention "the agreed point".
- `rules.md`: two rule names claim a wider scope than their text and claims. The name is what the build-bar line, the reviewer and other guidelines see first.
  1. **every-issue-has-one-owner** now says "Each defect SHOULD be assigned to exactly one person". It was narrowed to defects for task-breakdown's R1.2. Its name still says every issue, which is the very scope task-breakdown's **defer-assignment-until-work-starts** contradicts. Its build-bar line reads "`every-issue-has-one-owner`: every defect stays owned…".
  2. **communicate-resolution-to-stakeholders** says "the person who raised it MAY be told". research.md states that "the sources speak of the reporter, not of wider stakeholders" (`tell-reporter-the-outcome`, `only-opener-closes`).

  Fix: rename them to match their text, for example **every-defect-has-one-owner** and **tell-reporter-the-resolution**. Add each `"old-name": "new-name"` entry to `renames.json` and rename the build-bar lines to match.

## Checked

- Every rule cites only claims that exist in research.json and that some verdict names. No rule cites a `-prior` claim. Every rule ends with exactly one `(claim: …)`/`(claims: …)` citation and nothing after it.
- Coverage: each of the 29 `supported` and 5 `new` verdict rules is present. The exceptions are the two renamed ones, which appear under their survivors. The 33 rules match the 34 verdicts less the replaced `issue-has-severity-and-status` and the renamed `link-issues-to-findings`. Every non-prior claim any verdict names is cited, except `severity-sets-resolution-target`. That claim appears only in the slot verdict for critical-issue-owned-or-escalated, was refuted by the second check, and concerns completion targets rather than assignment time, so leaving it uncited is no gap under criteria 2.
- Strength: every rule is at the strength research.md gives for its claims. These are SHOULD by default. `issue-covers-more-than-defects`, `severity-change-needs-rationale`, `flag-stale-issues`, `communicate-resolution-to-stakeholders` and `close-unanswered-info-requests` are at MAY. No rule carries MUST.
- The two refuted claims are handled. `higher-severity-when-unsure` is carried only at SHOULD, and the rule drops the unsupported "meets several" half. `severity-sets-resolution-target` carries no rule.
- Replace: `issue-has-severity-and-status` is rewritten from `task-may-have-no-severity`, `triage-sets-severity-on-every-defect` and `tracker-status-workflows` as the SHOULD rule `defect-has-severity-every-issue-has-status`. That rule is the merge survivor, and the merge is recorded in renames.json and `rule_aliases`. The prior MUST wording is gone.
- `link-issues-to-findings` is renamed to `link-issues-to-related-records` and now names the raising records in general, as research.md asked. The rename is recorded in renames.json and `rule_aliases`.
- Slots: `triage-time-limit`, `issue-severity-scale`, `stale-issue-age` and `critical-issue-assignment-time` are each declared in `## Slots` with what they take. Each is named by its rule, and no rule fixes a routed value: Mozilla's one week, Kubernetes' 90 days and Mozilla's two business days appear only as informative rationale.
- The old `define-issue-severity-levels` regression clause and its uncited `regression-not-severity` claim are gone. The regression is now its own rule, `mark-regressions-explicitly`. The reporter-inflation reason, which research.md found no source for, is gone from `severity-set-by-assessor-not-reporter`.
- R1.2 from task-breakdown: the rule now covers defects. The intro, how-to step 5 and rationale link task-breakdown for when a backlog task is assigned. The review bar and the reviewer bullets speak of defects. No contradiction with task-breakdown remains in the text; the name is covered under Findings.
- There are no real splits and no open questions, so the text settles nothing that belongs to the owner. No rule is left out by the routing.
- Merges: no two remaining rules require the same practice. `record-resolution-reason`, which covers a reason from a fixed set, is distinct from `resolved-issue-references-resolution`, which records how the issue was resolved and the rationale. `escalate-critical-issues` (immediate attention) is distinct from `critical-issue-owned-or-escalated` (an owner within the slot) and from `escalation-level-set-by-severity` (to whom an issue is escalated).
- Build bar: one `` - `rule-name`: `` line for each of the 33 rules, and no line names a non-rule. `cookr roles check` is ok with 33 rules and no findings, and `cookr validate` passes.
- Frontmatter: `summary` is 155 characters and describes the new text. `tags` and `platforms: []` fit, and `related` holds the five UUIDs the intro and rationale link. `version`, `modified` and the history were not checked (stage 5).
- Cross-guideline consistency: incident response, vulnerability prioritization, risk tracking, project-record linking and task-breakdown are each linked by UUID in `[rdid](cookbook:uuid)` form, and the scope is carved between them.
- How-to, examples, the reviewer bullets and the review bar agree with the rules. The Mozilla S1 to S4 table, including "more than 25% of users", is in the research quotes. The informative parts open with "This part is informative."
- Several rules hold more than one behaviour (behavioral-requirements `must-not-bundle-behaviors-into-one-requirement`). For guidelines the lint reports this as a WARN, `one-requirement-per-rule`, not an error. Most of the bundles are verdict rules kept under their names as the brief requires, so this is not raised as a finding.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking`, with cookr run as instructed. `cookr compile` and `cookr validate` pass.

- Shared checks FM-01 to FM-13 all PASS. These cover the frontmatter block, the UUID id, the index entry against the folder, the type, semver, the required fields, the license, copyright, dates, the summary, the title, the `related` UUIDs and in-text links, the Change History table, and the absence of placeholders.
- These guideline checks PASS: gf-summary-statement, gf-structured-guidance, gf-rfc-keywords, gf-named-rules, gf-rule-cites-research, gf-roled-parts and references, the slots (four, each named by its rule), gf-change-history, and the compliance section (the review and build bars fill that role).
- WARN one-requirement-per-rule: `issue-records-minimum-fields`, `escalate-critical-issues` and `define-issue-severity-levels` each bundle more than one requirement.
- WARN keep-rule-lists-short: "Tracking and escalation" and "Severity" have 7 rules each. The build bar holds one line per rule, which is acceptable for a bar.
- Summary: Pass 19, Warn 2, Fail 0. RESULT: CLEAN.

lint: clean

verdict: fail

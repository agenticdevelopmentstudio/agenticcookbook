# Review: issue-tracking

## Findings

- `rules.md`, **assign-higher-severity-when-unsure**: the rule's text goes beyond the claim it cites. It says an issue "that falls between two severity levels, or meets the description of several, SHOULD be given the higher one". The second check refuted `higher-severity-when-unsure` in part (trust 52 -> 32). Its basis says GitLab's text covers only an issue that "seems to fall between two severity labels". No text covers an issue that "meets several" levels, so that half of the rule follows from no supported claim. The SHOULD strength is right, because a refuted claim cannot carry MUST and this rule is not MUST. This is the only rule that carries the refuted part. The how-to step 4, the build-bar line, the review bar, the reviewer focus and the rationale all say only "between two". Fix: delete ", or meets the description of several," so the rule reads "An issue that falls between two severity levels SHOULD be given the higher one. (claim: higher-severity-when-unsure)".
- `rules.md`, **communicate-resolution-to-stakeholders** against **close-duplicates-linking-canonical** and **close-unplanned-work-definitively**: two separate rules state the same practice at different strengths. There are two instances:
  1. Telling the reporter about a duplicate. **close-duplicates-linking-canonical** requires at SHOULD that a duplicate be closed "and its reporter told". **communicate-resolution-to-stakeholders** says at MAY that the person who raised an issue may be told "which issue it duplicates". Both rest on the same Kubernetes quote ("If a duplicate is found, let the issue reporter know, reference the original issue, and close the duplicate"), which `close-duplicates-link-canonical` and `tell-reporter-the-outcome` both cite.
  2. Explaining a decline. **close-unplanned-work-definitively** requires at SHOULD that work the team will not do be closed "with an explanation". **communicate-resolution-to-stakeholders** says at MAY that the reporter may be told "why it was declined".

  As written, a reader gets SHOULD and MAY for the same act. Under criterion 5 the narrower carve-out binds, so the duplicate rule and the not-planned rule hold at SHOULD. Fix: remove "including why it was declined or which issue it duplicates" from **communicate-resolution-to-stakeholders**, so it covers only the general notice of how an issue was resolved, or state there that duplicates and declined work are covered at SHOULD by those two rules. Keep the citation `(claims: tell-reporter-the-outcome, only-opener-closes)`, and check that its build-bar line still matches.

## Checked

- Every named rule ends with exactly one citation and nothing after it. Every cited id is a claim in research.json that some verdict names. No rule cites a `-prior` claim. I checked this with a script over all 33 rules.
- Every `supported`, `new` and `slot` verdict has a rule. The one exception is `link-issues-to-findings`, which renames.json maps to `link-issues-to-related-records`, matching `rule_aliases` in artifact.json. The contradicted `issue-has-severity-and-status` is likewise mapped, to `defect-has-severity-every-issue-has-status`.
- Every claim named by a `supported` or `new` verdict is cited by some rule. The only claim no rule cites is `severity-sets-resolution-target`. A `slot` verdict names it (not a supported or new one), the second check refuted it in part, and the routing uses it only as a source for the `critical-issue-assignment-time` slot. Leaving it out is not a finding.
- Strengths match research.md. Five rules are MAY, as research.md says: `issue-covers-more-than-defects`, `severity-change-needs-rationale`, `flag-stale-issues`, `communicate-resolution-to-stakeholders` and `close-unanswered-info-requests`. Every other rule is SHOULD, as research.md says. No rule carries MUST, so neither refuted claim (`higher-severity-when-unsure`, `severity-sets-resolution-target`) carries MUST.
- The contradicted rule was replaced as routed. `defect-has-severity-every-issue-has-status` is written afresh from `triage-sets-severity-on-every-defect`, `task-may-have-no-severity` and `tracker-status-workflows`, at SHOULD with the MAY task and enhancement carve-out, not in its prior MUST words.
- The routing's four slots (`triage-time-limit`, `issue-severity-scale`, `stale-issue-age`, `critical-issue-assignment-time`) are declared in `## Slots`. Each says what it is and what values it takes, and each is named by its rule. No rule fixes a slot value: Mozilla's one week, Kubernetes's 90 days and the two business days are gone. The regression clause, which had no source, is gone from `define-issue-severity-levels`.
- The owner list has no real splits and no open questions. The routing has no leave-outs and no deduplicated questions.
- I found no other overlap at conflicting strengths. The status clauses in `issue-records-minimum-fields`, `defect-has-severity-every-issue-has-status` and `track-resolution-status` are all SHOULD. So are the owner clauses in `issue-records-minimum-fields` and `every-issue-has-one-owner`, and the escalation rules `escalate-critical-issues`, `escalation-level-set-by-severity` and `escalate-unresolved-after-time-limit`, which cover distinct practices.
- `## A build must establish` has exactly one line for each of the 33 rules and no extra lines. `cookr roles check` returned ok with no findings and generated the builder, build-verifier, reviewer and review-verifier skills.
- The how-to parts (Triaging a new issue, Closing an issue), the review focus, the review bar and the build bar agree with the rules, with conditional rules written conditionally ("where the project…"). The Examples table matches the `severity-levels-defined` quote.
- The Rationale's attributions match the claim publishers, for example duplicates (Kubernetes, GitLab, GCC, GitHub, Linear) and unanswered requests (Mozilla, Kubernetes, GCC). It states the evidence limits: PRINCE2 alone for the escalation process, through a secondary source, and GitLab alone for the higher-severity rule.
- Frontmatter: the summary is 151 characters and describes the new text. Tags fit. `platforms` is empty, consistent with a method guideline. The four `related` UUIDs resolve to incident-response, vulnerability-prioritization, risk-tracking and project-record-linking, and match the intro's cookbook links. The 30 `references` equal the research sources exactly, and references.md lists them all. I left version, modified and Change History alone, as criterion 6 says.
- Recipe-quality: every normative statement uses an all-caps RFC keyword. Each SHOULD has its reason in the rule or in Rationale, and each MAY states when it applies. Cross-references are UUID links in one format.

## Lint

/lint-artifact compiled the guideline with cookr and ran `cookr validate`, which reported nothing for this artifact; its other failures are in other artifacts.

- Shared checks: FM-01 to FM-13, including FM-11a, all PASS.
- Guideline checks: GF-01 to GF-04, `gf-roled-parts`, `declare-values-left-to-implementer`, `informative-part-says-so`, `scope-holds-no-requirements`, `single-h1` and `no-skipped-heading-levels`, all PASS.
- LINT SUMMARY: Pass: 24 | Warn: 0 | Fail: 0. RESULT: CLEAN, the artifact passes all checks.

lint: clean

verdict: fail

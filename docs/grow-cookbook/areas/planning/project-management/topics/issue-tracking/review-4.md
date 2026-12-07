# Review: issue-tracking

## Findings

- R4.1: `rationale.md`, the quoted earlier text that this round added. It says it quotes the earlier text "word for word", but the rename pass that applied `renames.json` rewrote the old rule names inside those quotes. The quotes now name rules that did not exist in the earlier text. The guideline differs from `draft.md` at these points. Every instance:
  - (1) In the earlier build bar, "`defect-has-severity-every-issue-has-status`: every issue has a severity and a status." The draft has `issue-has-severity-and-status`.
  - (2) In the earlier build bar, "`link-issues-to-related-records`: an issue raised by a specialist finding links to that finding." The draft has `link-issues-to-findings`.
  - (3) In the earlier introduction, "The rule `link-issues-to-related-records`, kept as the owner's text, uses its own term". The draft has `link-issues-to-findings`.

  Two more instances of the same class sit in the paragraph before the quotes, which this round did not change:
  - (4) "kept then as the owner's text under the name `link-issues-to-related-records`". This is L3.15.
  - (5) "so `defect-has-severity-every-issue-has-status`, a MUST, is replaced by `defect-has-severity-every-issue-has-status` at SHOULD". This says a rule replaces itself.

  Fix: write old rule names so the rename pass leaves them alone. The bold `**link-issues-to-findings**:` form survived where the backticked form did not, or the name can be plain text. Then check the converted folder against the draft, not only the draft.
- R4.2: `rationale.md`, the quoted earlier rules that this round added. They reproduce superseded rules in the named-rule form of a `rules` part. Each is a bold `**name**:` with an RFC 2119 keyword (SHOULD or MAY) and a claim citation. Inside the guideline, they cite claims that are not in research.json, and one cites a `-prior` claim. Criteria 2 says every cited claim exists, and criteria 5 says no rule may cite a `-prior` claim. Several also reuse a live rule's name with text that contradicts the live rule. Every instance:
  - `**one-tracker-everyone-uses**`, which cites `pmbok-issue-log`, not in research.json.
  - `**issue-records-minimum-fields**`, which cites `issue-log-minimum-fields`, not in research.json.
  - `**every-issue-has-one-owner**`.
  - `**severity-set-by-assessor-not-reporter**`, which cites `priority-inflation`, not in research.json.
  - `**escalate-unresolved-after-time-limit**`, which cites `escalate-unresolved-after-time`, not in research.json.
  - `**verify-resolution-before-close**`.
  - `**communicate-resolution-to-stakeholders**`, which cites `communicate-resolution`, not in research.json.
  - `**link-issues-to-findings**`, which cites `link-issues-to-findings-prior`.

  The unbolded quotes of `identify-assess-severity-and-triage`, `escalate-critical-issues`, `close-duplicates-linking-canonical` and `close-unplanned-work-definitively` also carry SHOULD in an informative part, under live rule names.

  The archive enters every compiled skill's reference files. `cookr lint` flags it as an archive of earlier rules, bars and steps (`document-the-process-not-a-conclusion`).

  Fix: drop the verbatim archive. Settle each lost sentence through disputes.md, as the brief's lossless section directs. If any history stays in `rationale.md`, paraphrase it without the `**name**:` form, without keywords and without claim citations.
- R4.3: `rationale.md`. The added sentence "this research found no source for GitHub shipping neither field, for Linear having no severity" contradicts the earlier sentence of the same part, "GitHub, Jira and Linear ship no severity field". That earlier sentence is presented as this research's finding, in the paragraph on the contradicted rule. research.md and research.json support only Jira's having no severity field (claim `jira-priority-conflates-severity`). No claim covers GitHub or Linear.

  Fix: make the earlier sentence say that Jira's default scheme ships no severity field (claim `jira-priority-conflates-severity`), and drop GitHub and Linear from it.
- R4.4: `rationale.md`, the text this round added. It refers to the review process, which a reader of the guideline cannot follow. Every instance:
  - "as the round 2 review found";
  - "This research and its routing replaced them";
  - "the routing settled the two rules and the open questions, as said above".

  Fix: name the claim alone, for example "claim `issue-has-one-owner` replaced it with one owner at all times until the issue is closed". Drop the references to reviews and routing.

## Checked

- `diff-4.md` changes only `rationale.md`. It adds the earlier text verbatim, and each quote is followed by the claims that replaced it. No rule, slot, bar, how-to, example or frontmatter changed this round. Only the added rationale text was open to new findings, besides factual errors against cited claims.
- No `disputes.md` exists, so no lossless finding can be ruled disputed-accepted.
- The claims that the added text names as replacements all exist in research.json and say what the text says they say:
  - `bug-database-everyone-uses` says "beyond a weekend project".
  - `prince2-issue-register` covers the identifier, the status, the closure date, and the decisions and actions.
  - `triage-sets-severity-on-every-defect` and `task-may-have-no-severity` cover severity for defects only.
  - `triage-identifies-categorizes-prioritizes` says issues are organized "to be actioned".
  - `issue-has-one-owner` says "at all times, until it is closed".
  - `severity-set-by-assessor` gives no inflation reason.
  - `critical-notifies-beyond-assignee`.
  - `open-severe-issues-reviewed-past-limit` covers review by management or a justification.
  - `verify-resolution` and `only-opener-closes` name a verifier and the opener, not a test.
  - `tell-reporter-the-outcome` names the reporter.
  - `close-duplicates-link-canonical` gives no refiling reason.
  - `close-as-not-planned` and `close-unwanted-honestly` cover not planned, won't fix or canceled, with an explanation. Neither asks for an "honest" explanation.
  - `references-between-records`.
  - `severity-levels-defined` covers about four levels by impact, with no "impact alone".
- research.md says plainly that it found no source for the inflation reason, the refiling reason or "impact alone". The added rationale sentences say the same.
- `owner-list.md` has no real splits and no open questions. The rationale's statement that the routing settled the formerly open questions agrees with it.
- `cookr roles lossless` (base f7736c69) now reports judged-fail 0 and 12 verbatim entries, because the L3 sentences match the quoted archive. It still exits 1 on two content-word failures in `a-build-must-establish`, for `issue-covers-more-than-defects` and `escalation-path-documented`. Both have judged passes in lossless.json, and this round did not touch them. Stage 5's next run will report them. I record them here and raise no finding on unchanged text.
- `cookr roles check`: ok, 33 rules, no findings, four skills compiled.
- The guideline compiled with `cookr compile`. A word diff against `draft.md` shows the five rename-pass changes listed in R4.1 and nothing else.

## Rulings

- L3.1: open — the build bar still drops the impact summary and the target date. A verbatim quote of the old line in rationale is history and carries no requirement, and the round 3 judge rejected history-only notes. No claim covers the lost words, since `prince2-issue-register` gives decisions and actions. The author should have disputed this in disputes.md, which does not exist.
- L3.2: open — the old build-bar line is only quoted as history. The narrowing to defects is claim-backed (`task-may-have-no-severity`, `triage-sets-severity-on-every-defect`, routing "Replace"), so a dispute would succeed, but none was filed.
- L3.3: fixed — no content is lost. `link-issues-to-related-records`, with its build-bar and review-bar lines, requires the link to the record that raised the issue, and a specialist finding is such a record. The verbatim quote clears the check.
- L3.4: open — severity for non-defects and "decided on" are still dropped, and only quoted as history. The drop is claim-backed (`task-may-have-no-severity`, `triage-identifies-categorizes-prioritizes`) but was never disputed.
- L3.5: open — "small" and "impact alone" are quoted only as history. "Impact alone" has no claim, and "small" is carried by claim `severity-levels-defined` but by no rule, which now leaves the scale to the slot. Neither was restored or disputed.
- L3.6: open — "beyond the triage queue" is still narrowed to "beyond its assignee", and only quoted as history. Claim `critical-notifies-beyond-assignee` backs the change, but it was never disputed.
- L3.7: fixed — no content is lost. `critical-issue-owned-or-escalated`, with its build-bar line, the review bar and how-to step 5, carries owned within the team's `critical-issue-assignment-time` or escalated. The stated time is a routed slot.
- L3.8: open — the build bar still accepts "or justified" in place of escalation, and drops "by the agreed procedure". This is only quoted as history. Claim `open-severe-issues-reviewed-past-limit` backs the alternative, but it was never disputed.
- L3.9: open — "a test" is only quoted as history. No claim covers a test (`verify-resolution`, `only-opener-closes`), so it called for a dispute, and none was filed.
- L3.10: open — the stakeholders are still narrowed to the reporter, and only quoted as history. Claim `tell-reporter-the-outcome` backs the change, but it was never disputed.
- L3.11: open — same as L3.6, for the review bar.
- L3.12: open — same as L3.8, for the review bar.
- L3.13: open — same as L3.9, for closing-an-issue step 1.
- L3.14: open — same as L3.10, for closing-an-issue step 4.
- L3.15: open — the definition is kept, but `rationale.md` still says the rule was "kept then as the owner's text under the name `link-issues-to-related-records`". The added quote repeats the misnaming ("The rule `link-issues-to-related-records`, kept as the owner's text"), because the rename pass rewrote both (R4.1).
- L3.16: fixed — the informative sentence is quoted whole, and the added text says this research found no source for GitHub or Linear. Its factual clash with an earlier sentence is new finding R4.3.
- L3.17: fixed — the informative sentence is quoted whole, and paragraph 2 keeps Mozilla's, GitLab's and Atlassian's levels.
- L3.18: fixed — the informative sentence is quoted whole. research.md says no source was found for the study, and the rationale says so.
- L3.19: fixed — the informative rationale sentence is quoted whole with the reason for the change. The normative loss of "a test" stays open under L3.9, L3.13 and L3.30.
- L3.20: fixed — the informative sentence is quoted whole. owner-list.md has no open questions, so saying the routing settled both rules is true.
- L3.21: fixed — the informative sentence is quoted whole. owner-list.md has no open questions, and the rationale says which were settled and that no source settles whether priority is required.
- L3.22: open — the old rule is only quoted as history. The "weekend project" exception is claim-backed (`bug-database-everyone-uses`), but it was never disputed.
- L3.23: open — same as L3.1, for the rule.
- L3.24: fixed — no content is lost. `link-issues-to-related-records` carries linking an issue to the records that raised it, and it is SHOULD, as the old rule was.
- L3.25: open — same as L3.4, for the rule.
- L3.26: fixed — a tripwire false positive. `every-issue-has-one-owner` still says "exactly one owner", and is stronger ("at all times").
- L3.27: open — the inflation reason is only quoted as history. No claim covers it (research.md says no source was found), so it called for a dispute, and none was filed.
- L3.28: open — same as L3.6, for the rule.
- L3.29: open — beyond the dropped word "after", the target, like L3.8, accepts justification in place of escalation by the agreed procedure. This is only quoted as history and was never disputed.
- L3.30: open — same as L3.9, for the rule.
- L3.31: open — same as L3.10, for the rule.
- L3.32: open — the refiling reason is only quoted as history. No claim covers it, so it called for a dispute, and none was filed.
- L3.33: open — "honest" is only quoted as history. No claim covers it (`close-unwanted-honestly` asks to close rather than leave open, not for an honest explanation), so it called for a dispute, and none was filed.
- L3.34: open — same as L3.1, for the reviewer's list.
- L3.35: open — same as L3.8, for the reviewer's list.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking` (lint v2.0.2, mechanical checks): Pass 22, Warn 0, Fail 0. RESULT: CLEAN.

- PASS: FM-01 to FM-13, including FM-10 (summary 151 characters) and FM-11a (related UUIDs resolve; `cookr validate` reports nothing for this artifact).
- PASS: GF-01, GF-02 (33 rule bullets under 6 subsections), GF-03, gf-named-rules (33 unique kebab-case names), single-h1, no-skipped-heading-levels, gf-roled-parts, rule-has-rationale and GF-04.

`cookr lint` Phase A passed all deterministic checks. Its Phase B advisory pass also flagged the rationale archive (`document-the-process-not-a-conclusion`) and the rename-pass misnamings (`rationale-accuracy`); both are raised above as R4.2 and R4.1.

lint: clean

verdict: fail

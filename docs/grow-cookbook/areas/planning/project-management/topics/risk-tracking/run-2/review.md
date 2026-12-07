# Review: risk-tracking

## Findings

none

## Checked

- The published folder matches draft.md. diff-3.md changes the intro, `no-duplicate-risk-entries`, `response-from-team-vocabulary`, `flag-project-at-risk`, steps 1 and 5 of keeping-a-risk-register, and the rationale (the closing sentence of its first paragraph, Strength, a new Settled questions paragraph, and Gaps).
- `cookr roles lossless --base f7736c69 --draft` now reports `failures: []` and `missing: []`. All twelve round-2 lossless failures are gone, with 89 entries reworded and not yet judged. That is allowed under `--draft`, and stage 5 judges them.
- `cookr roles check` returns ok: 36 rules, no findings.
- `no-duplicate-risk-entries` is still SHOULD, with the same two citations (ilx-vague-or-duplicated-risks, roam-eliminate-duplicates). "not repeated in slightly different forms" is the ILX quote's wording.
- `response-from-team-vocabulary` is still SHOULD with the same six citations. It still names `risk-response-vocabulary`. Its option list says "such as", so it does not fix the slot's value. Each listed option is in a cited claim: avoid, share and retain in iso-treatment-options; reduce in prince2-reduce-is-action-now; contingent plans in prince2-contingent-plans-wait; escalate in pmbok8-threat-responses-include-escalation.
- `flag-project-at-risk` is still MAY with one citation. linear-health-at-risk says the indicator marks a project's or initiative's state, which supports "the project as a whole and not a single risk".
- Step 1 of keeping-a-risk-register: "ships task, bug and feature types and allows up to 25 organisation issue types" matches github-custom-issue-types (its claim and its quote). The fields named (impact, probability, proximity, owner and actionee) are the record's own fields from the PRINCE2 claims, given as examples.
- Step 5 matches the rules. It names every option above, escalation under the team's criteria, and "Accept no risk beyond tolerance instead of escalating it". That last sentence matches `escalate-risks-beyond-tolerance` and prince2-accept-not-beyond-tolerance.
- Intro: issues are excluded and routed to issue-tracking, which covers issue severity and triage. `related` still lists issue-tracking, dependency-tracking and project-record-linking. The frontmatter summary (138 characters), tags and platforms still describe the text, and this round changed none of them.
- Rationale Strength: "recommends" is PRINCE2's word in prince2-capture-risks-when-identified. "typically" is PRINCE2's field wording in prince2-proximity-field and prince2-risk-status-field. The earlier quoted "should be recorded", which no claim held, is gone. The scoring rule's evidence is described as a vendor guide (atlassian-probability-times-impact) and a training provider's view (ilx-overly-complex-scoring), with no study behind either. That is true of the PMBOK 8 commentary it also cites (pmbok8-quantitative-not-always-needed), so the sentence states nothing false.
- Rationale Settled questions agrees with owner-list.md, which has no real splits and no open questions. Each question it closes points to a rule or slot that exists: `risk-review-interval`, `risk-response-vocabulary`, `record-opportunities-as-well-as-threats`, `risk-response-has-an-actionee` and `track-risks-in-the-team-tracker`.
- Rationale Gaps: "no study measuring how review cadence or scoring, or any other register practice, affects register outcomes" agrees with research.md's limitations.
- The changed text cites no `-prior` claim, adds no new rule and leaves every rule's strength unchanged.

## Rulings

- L2.1: fixed — intro reads "This guideline does not cover issues: a risk whose event has happened is raised as an issue under issue-tracking, the guideline that covers issue severity and triage"; lossless passes.
- L2.2: fixed — keeping-a-risk-register step 1 now carries the small-team GitHub/Jira sentence with task, bug and feature, the 25-type limit and the impact, probability, proximity, owner and actionee fields; lossless passes.
- L2.3: fixed — `flag-project-at-risk` now says the Linear indicator marks the project as a whole and not a single risk; lossless passes.
- L2.4: fixed — step 5 lists reducing, contingent plans, avoiding, sharing, retaining and escalating under the team's escalation criteria, with benefit weighed against cost; lossless passes.
- L2.5: fixed — rationale restores "will act on; a risk with none of these is just a line in a document"; lossless passes.
- L2.6: fixed — Strength restores "not requirements" and PRINCE2's "recommends"/"typically" wording, now grounded in prince2-capture-risks-when-identified and the PRINCE2 field claims; lossless passes.
- L2.7: fixed — Strength restores "a vendor guide and a training provider's view with no study behind either"; lossless passes.
- L2.8: fixed — the new Settled questions paragraph carries all five questions and says how each is now settled, consistent with owner-list.md's empty open questions; lossless passes.
- L2.9: fixed — Gaps restores "no study measuring how review cadence or scoring ... affects register outcomes"; lossless passes.
- L2.10: fixed — `no-duplicate-risk-entries` restores "not repeated in slightly different forms", same strength and citations; lossless passes.
- L2.11: fixed — `response-from-team-vocabulary` now names the defined set with avoiding, reducing, sharing, retaining, contingent plans and escalating as examples, still naming its slot without fixing it; lossless passes.
- L2.12: fixed — step 5 adds "Accept no risk beyond tolerance instead of escalating it", matching `escalate-risks-beyond-tolerance`; lossless passes.

## Lint

/lint-artifact on cookbook/guidelines/planning/project-management/risk-tracking (guideline, v1.0.2), with checks from `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`: Pass 27 | Warn 3 | Fail 0. RESULT: CLEAN.
- WARN FM-03 / FM-11a: the index entry and all three `related` UUIDs resolve. The repo-wide `cookr validate` fails on other topics' unknown claims, and its truncated table does not attribute any failure to this folder.
- WARN gf-rule-cites-research: all 36 rules cite claims, and every cited claim exists in research.json (0 unknown). The warning is only that `cookr validate` could not be isolated to this folder.
- WARN no-subjective-terms: "sufficiently" in `no-open-risk-without-review`.
- All other checks pass:
  - frontmatter, title and placeholders, and Change History
  - summary, conformance and scope statements
  - heading levels and roled parts
  - informative parts marked as informative
  - named kebab-case rules with RFC 2119 keywords
  - rule-list lengths
  - the three declared slots
  - references marked informative
  - the research folder

lint: clean

verdict: pass

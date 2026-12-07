# Review: milestone-scheduling

## Findings

- `a-build-must-establish.md`, `a-complete-review-must-establish.md`, `what-a-reviewer-looks-for.md`: some bar and review lines carry only part of their rule, so a build or review can pass while the other part is unmet. Every instance:
  - Build bar, `one-place-for-the-target-date`: the line says only "each target ship date is tracked in one place". It drops the rule's second requirement, that every level of schedule reporting comes from that one schedule (claim `single-schedule-dataset`). Fix: add ", and every level of schedule reporting is drawn from that one schedule".
  - Build bar, `link-milestones-by-logic-not-fixed-dates`: the line requires logic links but drops "rather than placed by fixed dates, so that the milestone dates are calculated through that logic". Fix: add "and each milestone date is calculated through that logic, not placed by a fixed date".
  - Build bar, `schedule-has-start-and-finish-milestones`: the line drops "with no work before the start and all of the scope done before the finish". Fix: add "with no work before the start milestone and all of the scope done before the finish milestone".
  - Complete-review bar, line 10 ("A baseline is kept … is explained"), and the reviewer-focus bullet "A changed milestone date, or a salient schedule change, with no explanation or effect stated": both cover only the salient changes of `document-schedule-changes`. They drop its first requirement, that every change made during statusing is documented. Fix: in the review bar, say "every change made during statusing is documented and every salient one justified with its effect". In the reviewer focus, add "a change made during statusing that is not documented".

## Checked

- Citations (scripted against research.json): all 42 rules end with exactly one `(claim: …)` or `(claims: …)` citation, with nothing after it. Every cited id exists in research.json and is named by some verdict. No rule cites a `-prior` claim.
- Coverage: every `supported` and `new` verdict has its rule. Every claim named by a supported, new, slot or contradicted verdict is cited by at least one rule. The only uncited claims are the four `-prior` claims.
- Strength:
  - The three MUSTs follow claims that state a must or an impossibility. `justify-missing-logic` rests on GAO "must be clearly justified" (`missing-logic-justified`). `justify-unavoidable-hard-constraints` rests on GAO "must be fully justified" (`justify-unavoidable-hard-constraint`). `milestone-chains-have-no-cycles` rests on "cannot validly exist" (`assess-network-for-circular-logic`), on Microsoft Project being unable to calculate (`ms-project-refuses-circular-dependency`) and on the topological-order fact (`topological-order-iff-acyclic`).
  - The new rules carry their claims' "should": `milestone-has-completion-criteria`, `float-is-not-contingency`, `contingency-under-change-control`, `find-variance-cause-and-impact` and `reforecast-work-left-before-the-status-date`.
  - Every supported rule keeps its prior strength.
- Refuted claims (second check): `jira-flag-impediment` is cited only by two SHOULD rules, `identify-at-risk-or-blocked-milestones` and `blocked-milestone-has-issue-or-concern`. `rolling-wave-near-term-detail` is cited only by the MAY rule `plan-near-term-in-detail`. No refuted claim carries a MUST. No claim lost only a citation.
- Replaced (contradicted) rules are written afresh from the claims the routing names, at the strength those claims support:
  - `consider-tracking-more-often-than-reported` is a MAY, from GAO's "should consider".
  - `explain-every-milestone-date-change` absorbs `milestone-has-status-and-target-date` at SHOULD. It gives each key milestone's status and its target date "where it has one", per `linear-milestones-optional-date`.
  - `blocked-milestone-has-issue-or-concern` drops from MUST to SHOULD, since the trackers allow a reason but do not require one.
  - None keeps its prior words.
- Slot: `cycle-check-method` is declared in `## Slots` with its values, the old topological-sort value returning as the team's setting. `check-chains-for-cycles` names the slot and fixes no value. The how-to and the review bar defer to the slot.
- Renames: renames.json maps `check-chains-by-topological-sort`, `track-more-often-than-reported` and `milestone-has-status-and-target-date` to rules that exist. artifact.json `rule_aliases` carries all three, plus an older alias that also resolves to `explain-every-milestone-date-change`.
- Merges:
  - The one merge, of `milestone-has-status-and-target-date` into `explain-every-milestone-date-change`, stands at SHOULD, the lower strength.
  - The close pairs require different practices and are both at the same strength, so leaving them separate is no finding: `milestone-marks-a-key-event` / `work-is-not-a-milestone`, `hold-explicit-schedule-contingency` / `estimate-without-padding`, `explain-every-milestone-date-change` / `document-schedule-changes`, and `milestone-chains-have-no-cycles` / `check-chains-for-cycles`.
- Owner list: there are no real splits and no open questions. The routing has no leave-outs.
- Rule text against claims: each rule says what its claims say. Examples are GAO's working-copy hard-constraint exception (`avoid-hard-date-constraints` quote), the status-date and view-date wording, the single schedule dataset and the GitHub single target date.
- Examples: I ran the Python example. It prints `30 ['start', 'api-freeze', 'beta', 'launch']` as commented. With `start` depending on `launch`, it raises `cycle in milestone chain: api-freeze -> docs-ready -> launch -> start -> api-freeze` as the text states, and the result is stable across hash seeds.
- Informative parts say so, and every reference is marked informative. The Rationale explains each SHOULD and MAY strength choice and the three MUSTs.
- Frontmatter:
  - `summary` is 153 characters and describes the new text. `tags` fit and `platforms` is `[]`.
  - The three `related` UUIDs (dependency-tracking, task-breakdown, project-record-linking) resolve in the index and match the intro's links.
  - `references` lists every source in References.
- `cookr roles check`: ok, 42 rules, no findings. Every rule has exactly one build-bar line, and no line names a non-rule.
- Conformance statement: the intro says "A team following this guideline meets the rules below; each rule's keyword says how strictly." This is the same conformance sentence the sibling task-breakdown uses.

## Lint

/lint-artifact (cookr run as instructed, read-only) reported the artifact CLEAN:
- FM-01 to FM-13: PASS. This covers frontmatter, the index entry and rdid, the H1, the 3 related UUIDs (`cookr validate` reports nothing for this artifact), Change History, and no placeholders.
- gf-summary-statement, guideline-defines-scope, gf-structured-guidance, gf-rfc-keywords, gf-named-rules, gf-roled-parts, informative-part-says-so, references-marked-normative-or-informative, gf-research-folder, single-h1 and no-skipped-heading-levels: PASS.
- conformance-statement: reported FAIL because the word "conform" does not appear. That is a false positive. The rule asks for a statement of what following the guideline requires, and intro.md has one: "A team following this guideline meets the rules below; each rule's keyword says how strictly." This is the form the sibling guidelines use, so it is not counted as an error.
- gf-change-history: PASS on layout.

lint: clean

verdict: fail

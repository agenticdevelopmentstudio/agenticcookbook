# Review: milestone-scheduling

## Findings

none

## Checked

- Diff-3 changes two paragraphs of `rationale.md` and nothing else. The published `rationale.md` matches `draft.md` on both.
- `rationale.md`, cycle paragraph: the restored sentence says Jira does not stop a cyclic link, Atlassian detects it afterwards, and Microsoft Project offers to cancel the action. That matches claims `jira-cyclic-links-detected-after` ("detects them afterwards by scanning an exported CSV") and `ms-project-refuses-circular-dependency` ("its Planning Wizard offers to cancel the link").
- In the same paragraph, "a topological sort the team runs itself is the dependable check" follows from `topological-order-iff-acyclic` and `topological-sort-detects-cycles`. It does not fix the slot. The paragraph still says no source fixes the method, leaves it to `cycle-check-method`, and calls the topological sort the setting "until the team names another". That agrees with `slots.md` and routing.md's Slots entry.
- `rationale.md`, "No source makes either a must-hold check.": this is accurate. `explain-every-milestone-date-change` rests on GAO's "should" (`schedule-narrative-explains-changes`) and on optional tracker dates (`linear-milestones-optional-date`). `blocked-milestone-has-issue-or-concern` rests on tracker features that permit a reason but do not require one. Both rules are SHOULD.
- No rule changed this round. Rule strengths, citations and the slot declaration are as round 2 left them.
- The disputed points were checked against research.json:
  - `consider-tracking-finer-than-reporting`'s basis says it "supports MAY, not SHOULD".
  - `critical-path-vs-critical-chain`'s basis says neither source states constant utilisation.
  - No claim counts the software teams that run a schedule risk analysis. `margin-sizing-methods-vary` lists the analysis as one sizing method among several.
- lossless.json records the dropped sentences, "few software teams run one" and the constant-utilisation wording, each with a reason that cites its claim.

## Rulings

- L2.1: disputed-accepted — the routing made the topological sort the `cycle-check-method` slot ("no source fixes its value"). Restoring it as a fixed review requirement would itself be a criterion-5 finding. The no-cycle and report-the-cycle parts are kept, and the topological sort stays the slot's default.
- L2.2: disputed-accepted — the only claim, `consider-tracking-finer-than-reporting`, supports MAY, not SHOULD (its trust basis says so). An unconditional requirement would exceed that strength. The status date and cadence parts are kept.
- L2.3: disputed-accepted — an unconditional topological-sort step would fix the value the routing made the `cycle-check-method` slot. Step 5 runs the team's method and, with the default topological sort, exports the links and runs the check.
- L2.4: disputed-accepted — no claim supports "since few software teams run one". The MAY now rests on `margin-sizing-methods-vary` and on `schedule-risk-analysis-sizes-contingency`'s basis. The drop is recorded in lossless.json.
- L2.5: fixed — the sentence is restored word for word in `rationale.md`, and it is consistent with the slot.
- L2.6: fixed — "No source makes either a must-hold check." is restored word for word in `rationale.md`, and it is accurate against the cited claims.
- L2.7: disputed-accepted — `critical-path-vs-critical-chain`'s basis says neither source states that critical chain keeps resources at a constant utilisation. The rule now says what `critical-path-vs-critical-chain` and `critical-chain-uses-buffers` support. The drop is recorded in lossless.json.
- L2.8: disputed-accepted — making "no topological-sort check" a fixed finding would fix the `cycle-check-method` slot value. The bullet flags a missing check by the team's method.
- L2.9: disputed-accepted — an unconditional finding would enforce a MAY-strength claim (`consider-tracking-finer-than-reporting`) above its strength. The bullet matches `consider-tracking-more-often-than-reported`.

## Lint

The /lint-artifact skill ran cookr as instructed, against the compiled milestone-scheduling guideline (v1.0.1).
- FM-01 to FM-13: all pass. `cookr validate` reports "All 401 artifacts passed deterministic checks" for this artifact. The three related UUIDs resolve, and there is no placeholder text.
- GF-01 to GF-03: pass. Also pass: gf-named-rules, gf-rule-cites-research, gf-roled-parts, declare-values-left-to-implementer (the slot `cycle-check-method` is named by `check-chains-for-cycles`), scope and conformance, references marked informative, change history, and heading levels.
- WARN `informative-part-says-so`: the review-focus, review-bar and build-bar parts carry no informative note. They may count as normative.
- WARN GF-04: there is no `## Compliance` section. The build and review bars do that job in this format.

```
=== LINT SUMMARY ===
Artifact: milestone-scheduling
Type: guideline
Pass: 28 | Warn: 2 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: pass

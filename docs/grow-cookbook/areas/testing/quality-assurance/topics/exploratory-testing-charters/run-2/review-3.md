# Review: exploratory-testing-charters

## Findings

none

## Checked

- `intro.md`: the scope paragraph now opens with the lost L2.1 sentence word for word, and the conformance statement says each MAY rule is used where it helps. It still states correctly that the guideline holds no MUST rule.
- `rules.md`, `session-is-time-boxed`: it now reads "within a time box set before it starts, toward a stated goal". The claims and the SHOULD strength did not change.
- `rules.md`, `off-charter-ideas-become-new-charters`: the wording was reordered, and it still follows `ks-hend-temptations-new-charters` and `bp-gov-ideas-further-testing` at SHOULD.
- `rules.md`, `finding-gives-steps-to-reproduce`: the rule now also cites `ks-azure-action-log` ("It can be used to reproduce the issue"). The claim exists, and the "unless they are obvious" carve-out from R1.1 is kept.
- `rules.md`, `occasional-finding-carries-more-information`: "how often it appeared" follows `bp-rst-seen-more-than-once` ("Have you seen the problem more than once? If so, what other times").
- `rules.md`, `finding-is-observed-not-inferred`: "inference or speculation" follows `pg-mozilla-facts-vs-speculation` ("Clearly separate facts (observations) from speculations").
- `rules.md`, `check-for-duplicate-before-filing` and `time-box-puzzling-bug-investigation`: they now give the similar-title search (`ks-azure-duplicate-search`) and the "no more than about ten minutes before checking in" wording (`bp-rst-ten-minute`) at MAY.
- `rules.md`, `clean-session-reports-coverage-and-gaps`: "what was not tested … and why the testing done was good enough" follows `ev-framing-tell-story` ("…about what you haven't tested… and about why what you did was good enough").
- `a-build-must-establish.md`: the changed lines for the occasional-finding, observed-not-inferred, duplicate-check, ten-minute and clean-session rules match their rules.
- `running-a-chartered-session.md`, step 2: Hendrickson's format "Explore [target] With [resources] To discover [information]" is attributed through Lyndsay, which matches research.json's limitations. Step 10 matches the reporting rule.
- `examples.md`: the "Why enough" line and the restored "A charter:" label illustrate the rules and set no slot value beyond the example team's setting.
- `what-a-reviewer-looks-for.md`: the Sessions bullet makes the length check conditional on the slot being set, which matches the MAY rule. The Session reports bullet matches the clean-session rule.
- `rationale.md`, Charters paragraph: Lyndsay's budget view follows `ks-lyndsay-duration-time-prepared`. Calling Whittaker's advice tour advice is consistent with `ks-whittaker-landmark-concentrate` and with `pg-at-charter-priority`, which ranks a charter as a whole.
- `rationale.md`, Sessions paragraph: the session sheet's bugs, issues and notes follow `ks-sbtm-bugs-issues-notes`, and the abort follows `ks-sbtm-abort`. The ninety-minute, loosely timed figure follows `ks-sbtm-session-length`, 10 to 120 minutes follows `ks-lyndsay-session-10-120`, and 60 to 120 minutes follows `pg-at-session-60-120`. "No study backs any of the three lengths" matches research.json's limitations.
- `rationale.md`, Findings paragraph: ISTQB's "reproduce and resolve" follows `pg-ctfl-defect-report-reproduction`, Android's "it isn't working" follows `pg-android-steps`, and the reproduction attempt follows `bp-rst-already-reported`. The pedantic and vacuous points follow `bp-rst-pedantic` and `bp-rst-no-vacuous-expected`. The refuted `pg-ta-expected-results-noted` is still carried by no rule, and that matches second-check.md.
- `rationale.md`, Reporting paragraph: Bolton's product and testing stories follow `ev-going-product-story` and `ev-framing-tell-story`.
- `rationale.md`, Strength paragraph: the LOW-MEDIUM how-to bar and the Statistical bar for session length match research.json's `research_type`. Each rule named as multi-publisher or single-publisher matches its citations in `rules.md`: the steps rule cites ISTQB, Mozilla, Apple, Android, RST and Azure; the time-box rule cites ISTQB, SBTM and GOV.UK; the to-do-sheet rule cites `ks-sbtm-todo-sheets` alone.
- The disputes were checked against the research. No claim holds "judicious", "curios", "false positive", "not limited to" or the "scope, objectives, limitations, timelines, risks" mission. Ghazi et al. and the ISTQB TA v4.0 syllabus are not among research.json's sources. `ks-sbtm-abort` is not in second-check.md. The routing replaced or returned every prior MUST rule, and owner-list.md holds no split or question.
- The changed text adds no MUST, no `-prior` citation and no fixed slot value.

## Rulings

- L2.1: fixed — the intro's scope paragraph now holds the sentence word for word.
- L2.2: disputed-accepted — the MAY clause is restored, and "keeping every MUST rule" cannot be, because the routing returned or replaced every MUST rule and the guideline holds none.
- L2.3: disputed-accepted — the TA v4.0 syllabus could not be read, no claim gives the five-part mission, and Ghazi et al. are not among research.json's sources.
- L2.4: disputed-accepted — this research's second check confirmed the Lyndsay, session-sheet and charter claims and refuted only `pg-ta-expected-results-noted`.
- L2.5: disputed-accepted — the abort sentence is carried in the Sessions paragraph, and the second check never checked `ks-sbtm-abort`, so the "covers the abort only" clause has no ground.
- L2.6: disputed-accepted — the pedantic, oracle and vacuous reasons are carried, and no claim holds "judicious about an Expected: line".
- L2.7: fixed — the Findings paragraph now says the ten-minute heuristic and the duplicate search are a single heuristic and a single tool feature, so both are MAY.
- L2.8: disputed-accepted — Bolton's two stories are carried, and no claim holds HTSM's "story including bugs and curios".
- L2.9: disputed-accepted — research.json gives a LOW-MEDIUM how-to bar with single-publisher claims, not "broad independent consensus", and the Strength paragraph says so.
- L2.10: fixed — the Strength paragraph carries the sentence, correctly naming GOV.UK for the time box and Microsoft for the steps rule, as the rules' citations show.
- L2.11: fixed — the Strength paragraph carries the sentence word for word.
- L2.12: fixed — the Strength paragraph carries the sentence, corrected so that the new-charter and documentation rules are not called single-publisher, as their citations show.
- L2.13: disputed-accepted — routing.md returned or replaced all five prior rules, so they are no longer kept as the owner's text.
- L2.14: disputed-accepted — owner-list.md holds no split and no open question.
- L2.15: disputed-accepted — the research read and cites TA v3.1.2, because v4.0 refused download.
- L2.16: disputed-accepted — the research cites the AST page under its publisher, and no claim names Walen and Rohrman.
- L2.17: disputed-accepted — that Ghazi paper is not among research.json's sources.
- L2.18: disputed-accepted — that Ghazi paper is not among research.json's sources.
- L2.19: fixed — step 2 gives the format, attributed through Lyndsay as research.json's limitations require.
- L2.20: disputed-accepted — the step cap and the origin rule were returned as unsupported, the out-of-charter rule was replaced, and the remaining checks are carried by build lines.
- L2.21: disputed-accepted — the URL or path and the unconditional steps belong to the replaced `anomaly-carries-all-four-parts`, and R1.1 made the steps conditional per `bp-rst-steps-if-not-obvious`.
- L2.22: disputed-accepted — the rule is contradicted, and its sources support only MAY ("may also identify", "can", "often"), so the routing folds it into the MAY rule and its slot.
- L2.23: disputed-accepted — that list is the old slot value, returned as the team's setting of `charter-optional-fields`.
- L2.24: disputed-accepted — the routing made the length the slot `session-time-box-length`, so a rule may not fix the 10 to 120 minute bound.
- L2.25: disputed-accepted — R1.1 required the not-obvious carve-out from `bp-rst-steps-if-not-obvious`.
- L2.26: fixed — the rule and its build line now say "how often it appeared".
- L2.27: fixed — the rule and its build line now keep inference and speculation apart.
- L2.28: fixed — the rule and its build line now require why the testing was good enough (`ev-framing-tell-story`).
- L2.29: disputed-accepted — the guideline holds no MUST rule after the routing's returns and replacements.
- L2.30: disputed-accepted — the rule was merged into the MAY rule `charter-may-carry-optional-contents` (renames.json), so it cannot be listed at SHOULD.
- L2.31: fixed — the label "A charter:" is restored in the examples.
- L2.32: disputed-accepted — the limitation field belongs to the returned slot value, and research.json finds no source for it.
- L2.33: disputed-accepted — those contents now sit at MAY through the slot, per the routing.
- L2.34: disputed-accepted — the URL or path belongs to the replaced rule, and the steps are conditional per R1.1.
- L2.35: disputed-accepted — the "not limited to" wording comes from the unread v4.0 syllabus, and the Charters paragraph uses the held wording, "may include" and "may also identify".
- L2.36: disputed-accepted — Lyndsay's budget view is restored. Whittaker ranking focus areas is not, because `ks-whittaker-landmark-concentrate` is tour advice and `pg-at-charter-priority` ranks a whole charter.
- L2.37: fixed — the Sessions paragraph again says SBTM, as Jonathan Bach first published it, keeps bugs, issues and notes apart on the session sheet.
- L2.38: fixed — the Sessions paragraph now says no study backs any length, ninety minutes is one team's practice and 10 to 120 is one practitioner's range, so the rule is MAY.
- L2.39: fixed — the Findings paragraph now carries ISTQB's "resolve", Android's "it isn't working" and RST's reproduction attempt.
- L2.40: disputed-accepted — the statement is the old one word for word, and the missing words are old claim ids research.json no longer holds.
- L2.41: fixed — the rule again reads "within a time box set before it starts".
- L2.42: fixed — the rule again states the SHOULD in the old sentence's words, "noted as a charter for a later session".
- L2.43: disputed-accepted — R1.1 narrowed the steps per `bp-rst-steps-if-not-obvious`, and the old citations are carried by `ks-azure-action-log`, `pg-android-steps` and `bp-rst-not-enough-info`.
- L2.44: fixed — the rule now says "how often it appeared".
- L2.45: fixed — the rule now keeps "inference or speculation" apart.
- L2.46: disputed-accepted — the rule keeps "SHOULD NOT" word for word, and the matcher's negation report is a false positive.
- L2.47: fixed — the rule and its build line now name searching the existing bugs for one with a similar title.
- L2.48: fixed — the rule now reads "investigate a puzzling bug for no more than about ten minutes before checking in with a developer about it".
- L2.49: fixed — the rule now requires "why the testing done was good enough".
- L2.50: disputed-accepted — those charter contents are the team's `charter-optional-fields` per the routing, and the example team's setting shows them.
- L2.51: disputed-accepted — the list comes from the unread v4.0 syllabus and is the returned slot value.
- L2.52: disputed-accepted — no claim holds either point, and Ghazi et al. are not among the sources.
- L2.53: disputed-accepted — the step cap was returned as unsupported.
- L2.54: fixed — the Sessions paragraph now says "as first published, used sessions of about ninety minutes, loosely timed".
- L2.55: fixed — the Sessions paragraph now says no study backs any of the lengths, which research.json's limitations support.
- L2.56: disputed-accepted — the site origin belongs to `stay-on-charter-origin`, returned as unsupported, and step 6 keeps the rest.
- L2.57: disputed-accepted — step 8 carries the rest, and the steps stay conditional per R1.1.
- L2.58: disputed-accepted — step 10 and the rule now carry what was not tested and why the coverage was good enough, and no claim asks why an area was left untested (`ev-going-coverage`).
- L2.59: disputed-accepted — direction, finishability, target, resources and information are checked by build lines, and the old contents are the MAY slot.
- L2.60: disputed-accepted — the Session reports bullet carries the rest, and the padding check belonged to the contradicted `clean-pass-reports-coverage` (`ks-sbtm-bugs-issues-notes`).

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters` (guideline, v1.0.1, compliance `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`). Shared checks FM-01 to FM-13 all PASS, including FM-11a: all 401 artifacts pass link checks, and `cookr validate --research` passes on this folder. Guideline checks GF-01 to GF-03, conformance and scope, roled parts, named rules citing research, declared slots, informative-part labels and change history all PASS. There are three WARNs:

- keep-rule-lists-short: "Session records and off-charter work" holds 8 rules.
- range-for-left-values: `charter-optional-fields` has no closed value set.
- no-subjective-terms: "looks important", "focused enough", "in short" and "good enough" are subjective, but the build bar gives each an operational check.

Pass: 30 | Warn: 3 | Fail: 0. RESULT: CLEAN.
lint: clean

verdict: pass

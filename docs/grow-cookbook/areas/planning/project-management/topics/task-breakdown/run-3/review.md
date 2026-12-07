# Review: task-breakdown

## Findings

none

## Checked

- The diff this round changes only `rationale.md`, in paragraphs 1 to 3. `rules.md` and the other parts are unchanged.
- The rationale's paragraph 1 adds "through a Responsibility Assignment Matrix" to the sentence on NASA. The cited claim `nasa-ram-assigns-responsibility` is the handbook's RAM claim (its id, and its research query "work breakdown structure responsibility assignment matrix"), and its quote covers the mechanism the sentence keeps: integrating the WBS with the organisational structure. No cited claim is contradicted. The text is informative and changes no rule.
- The rationale's paragraph 2 says "Spolsky and DORA independently give small figures, both with a week as too big". This matches `small-tasks-hours-to-days` ("a 40 hour (one week) task ... not breaking it down enough") and `not-small-enough-is-the-pitfall` ("longer than a week ... is too big"). The two are separate publishers. Calling Spolsky's 2 to 16 hours "hours to a couple of days" is accurate, since 16 hours is two working days. Each figure is attributed to its own source, so the paragraph keeps the R1.1 fix.
- In paragraph 2, "the range the cited sources jointly support, hours to a few days" matches `not-small-enough-is-the-pitfall` ("no more than a few days") and the rule's own bound. The size rules are still stated as SHOULDs.
- In paragraph 3, "One owner per piece of work comes from Linear" follows from `single-accountable-owner` ("assigned to a single person at a time"). The Cohn and Scrum.org sentence is unchanged.
- `rules.md` **task-sized-hours-to-a-few-days** and its build-bar, review-bar and review-focus lines still all say "hours to a few days". Nothing in the guideline reverses R1.1.
- research.json has no claim, source or citation that names GitLab or a directly responsible individual.
- owner-list.md lists no real splits and no open questions, and routing.md lists no slots.

## Rulings

- L2.1: disputed-accepted — the cited claim `not-small-enough-is-the-pitfall` (DORA: features take "no more than a few days", and only over a week is too big) allows a few days, so a couple-of-days bound would forbid what a cited claim permits. R1.1 asked for this bound, and no claim makes that fix wrong. The rationale still carries Spolsky's couple of days, attributed to him, and the week-or-more limit is kept.
- L2.2: fixed — the rationale again names the Responsibility Assignment Matrix as the means by which NASA ties responsibility to organisations, alongside the integration of the WBS with the organisational structure (`nasa-ram-assigns-responsibility`).
- L2.3: fixed — the rationale restores "independently", Spolsky's figure as hours to a couple of days, and a week as too big for both sources. Not restoring "DORA gives a couple of days" is correctly disputed: the `not-small-enough-is-the-pitfall` quote says "a few days", so that attribution would be false.
- L2.4: disputed-accepted — "the number is an open question for the owner" described the process, and it no longer holds. owner-list.md has no real splits and no open questions, routing.md has no slots, and R1.1 fixed the range from the cited claims. The rationale keeps the point that the sources agree on "small" but not on one number, so the size rules are SHOULDs.
- L2.5: disputed-accepted — "one owner per piece of work" from Linear (`single-accountable-owner`) is restored, and so is the Cohn and Scrum.org advice. GitLab's DRIs rest on no claim in research.json, and old text is never evidence. The narrowing to started tasks comes from the routed replacement of the contradicted **task-has-assignee-and-priority** (routing.md, renames.json).
- L2.6: disputed-accepted — the evidence is the same as for L2.1: `not-small-enough-is-the-pitfall` sets the limit at a few days. Breaking each too-big backlog item into smaller tasks at planning (or refinement) is kept at SHOULD in **task-sized-hours-to-a-few-days**.
- L2.7: disputed-accepted — the evidence is the same as for L2.1. "Hours to a few days" is the bound the cited claims jointly support. The week-or-more limit and "has not been broken down enough" are kept in **task-sized-hours-to-a-few-days**.

## Lint

lint-artifact on cookbook/guidelines/planning/project-management/task-breakdown (type: guideline, v1.0.2; compliance file: guideline-formatting rules.md). cookr was run as instructed. `cookr validate` passed all 401 artifacts on frontmatter, links, compile, neutrality and host additions. Its closing "Validation failed" line comes from a rules table elsewhere in the cookbook and does not name this artifact.

- PASS: FM-01 to FM-12, including FM-11a (links resolve), FM-03 (index entry and rdid), FM-06 (required fields) and FM-12 (Change History).
- PASS: FM-13. Its one match is "todo" in ordinary Rationale prose, not a TODO marker, so it is a false positive.
- PASS: GF-01 and gf-summary-statement; GF-02 and gf-structured-guidance; GF-03, gf-rfc-keywords and gf-named-rules; conformance-statement.
- PASS: roled parts and their informative labels; test-assertion-per-rule; gf-change-history, change-history-newest-first and change-history-dates-each-version; references-marked-normative-or-informative.
- N/A: Slots. The guideline has none and no rule needs one.
- Summary: Pass all, Warn 0, Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass

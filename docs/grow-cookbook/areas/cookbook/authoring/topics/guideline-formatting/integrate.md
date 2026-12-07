# Integrate: guideline-formatting

Not integrated: the topic stopped at stage 5. Round 4, the round its lossless failure opened, failed review.

## Lossless

The lossless failure after round 3 (`lossless-3.md`, L3.1 to L3.102) opened round 4, and round 4's review failed. Under the skill, that stops the topic.

Part of the failure came from a defect in `cookr roles lossless`, which adtoolkit 63b488e8 fixes. The check did not strip a cited rule's citation before matching it against its prior quote in `research/research.json`, so rules the research had routed away were reported missing. On 2026-12-06 stage 5 was re-run with the fixed cookr. The 14 entries that covered only a routed rule are removed from `lossless.json`, and the 24 returned and 16 replaced base sentences are now accounted for by the research. The 23 entries that cover no missing sentence are removed too.

The stop stands, because the failure was not all the defect. Of the 102 L3 failures:
- 12 were the routed-rule defect (8 returned, 4 replaced);
- 4 were a second cookr defect: a rule name inside a code span lends a negation or a number;
- 23 no longer fail;
- 12 now need only a judge;
- 51 still fail a tripwire under the fixed cookr. These are the failures that keep the stop:
  - the build-bar and review-bar lines for `gf-change-history`, `conv-legacy-keeps-working`, `conv-skill-names` and `gf-roled-parts`, and the line "The build bar has exactly one line per named rule";
  - the how-to's frontmatter, keyword-choice and indentation steps;
  - 11 rationale sentences, most naming sources;
  - 10 reference lines whose sources are still in the research but are no longer in `references`;
  - the base rules `gf-summary-statement`, `conformance-and-scope-statement`, `gf-structured-guidance` and `no-positional-rule-identifiers`;
  - the role table rows, the research-format sentences, and the review-focus findings.

## For the owner

- **R2.1** (open after round 3; round 2: raised; round 3: open — . The author took the second fix R2.1 offered: say plainly that the doc form does not keep single-h1, and why. The why given is wrong, though. The H1 is authored in the intro part of the source, not written by the compiler, so the source folder does not keep single-h1 either. The how-to's method ("write no H1 of your own in any part file") still is not a way to keep the rule in this cookbook, and it conflicts with FM-11. See the finding above.): `how-to-keep-the-rules.md` "Give the title once, then the summary", against `rules.md` **single-h1** and `rationale.md` "One title, one hierarchy" (all three changed this round; cookbook-compliance, behavioral-requirements): the how-to's method does not keep the rule it describes in this cookbook. single-h1 now says, consistent with `mdl-md025-front-matter-title`, that a front-matter `title` counts as the top-level heading, so the title is the front-matter `title` or a first-line H1 "and never both", and the rationale adds that "a front-matter `title` and an H1 are two titles". The how-to tells the author to "Set the title in the meta `title` and write no H1 of your own in any part file", but `cookr compile` writes both into the doc form: this guideline's own compiled doc has `title: "Guideline Formatting"` in its front matter (line 3) and `# Guideline Formatting` (line 66), and /lint-artifact's FM-11 requires that H1 to match the title. So following the how-to still yields two top-level headings by single-h1's own count, and every compiled cookbook guideline, this one included, breaks single-h1, with nothing in the guideline saying so. Every instance: the how-to bullet above (its method), and the guideline's own compiled form (it does not keep its own SHOULD rule, and no part says why). Fix: make the how-to describe a way that actually keeps single-h1 in this cookbook, or state plainly, as informative text, that cookr's doc form writes both the meta `title` and an H1, so the compiled doc does not keep single-h1, and why (the rule is SHOULD, so a stated reason is how it is not kept); leave single-h1 as written, since it follows its claim. The conflict with cookr's compile output and the lint FM-11 check is the team's tooling to settle, not this rule's.
- **R3.1** (open after round 3; round 3: raised): `how-to-keep-the-rules.md`, "Give the title once, then the summary" (the two sentences added this round): they get wrong where this cookbook's H1 comes from. Both instances:
    (1) "The source folder then keeps `single-h1`". In this cookbook the H1 is in the source. Its intro part is the H1 plus the statement: cookr's `artifact.py` documents `intro.md` as "the body before its first `## ` heading (H1 + statement)". This guideline's own `intro.md` has `# Guideline Formatting` on line 2, next to the meta `title: "Guideline Formatting"` in `artifact.json`. 284 of the 296 guideline `intro.md` parts start with an H1. So the source folder holds two titles by single-h1's own count, just as the doc form does.
    (2) "the compiler writes that H1". `cookr compile` (`compose_document`) copies the intro part as written. It adds no H1: the H1 at line 66 of the compiled doc is the one in `intro.md`.
    So the method is still not what this cookbook does. An author who followed "write no H1 of your own in any part file" would get a compiled doc with no H1, and FM-11 checks that H1. Fix: state, as informative text, that in this cookbook the intro part carries an H1 that matches the meta `title` (the source format puts it there and FM-11 checks it). Say that neither the source folder nor the compiled doc keeps `single-h1`, this guideline included, and give that as the stated reason the SHOULD is not kept. Then either describe the method as one for a guideline outside this tooling, or drop the claim that following it keeps the rule here. Leave `single-h1` as written.

## Re-classification (2026-12-06, after cookr `follows`)

The stop is confirmed. `reclassification.md` sorts the 102 failures in `lossless-3.md` into three classes:

| Class | Count |
|---|---|
| (a) restates a returned or replaced rule | 25 |
| (b) no research claim, or owner-kept text with an empty owner list | 23 |
| (c) genuine | 54 |

13 of the 54 (c) have no routing behind them. Examples: SHOULD raised to MUST (L3.61, L3.63), a MUST weakened (L3.62), `approved-by`/`approved-date` lost (L3.16), and the keyword-to-strength mapping (L3.21).

Round 4's review also failed on 7 findings that are not lossless findings, such as change-history-not-commit-log saying "never". No lossless re-run can void a stop that those findings also decide, so none was made.

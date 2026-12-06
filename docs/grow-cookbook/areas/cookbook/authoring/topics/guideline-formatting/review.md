# Review: guideline-formatting

## Findings

- `how-to-keep-the-rules.md` "Give the title once, then the summary", against `rules.md` **single-h1** and `rationale.md` "One title, one hierarchy" (all three changed this round; cookbook-compliance, behavioral-requirements): the how-to's method does not keep the rule it describes in this cookbook. single-h1 now says, consistent with `mdl-md025-front-matter-title`, that a front-matter `title` counts as the top-level heading, so the title is the front-matter `title` or a first-line H1 "and never both", and the rationale adds that "a front-matter `title` and an H1 are two titles". The how-to tells the author to "Set the title in the meta `title` and write no H1 of your own in any part file", but `cookr compile` writes both into the doc form: this guideline's own compiled doc has `title: "Guideline Formatting"` in its front matter (line 3) and `# Guideline Formatting` (line 66), and /lint-artifact's FM-11 requires that H1 to match the title. So following the how-to still yields two top-level headings by single-h1's own count, and every compiled cookbook guideline, this one included, breaks single-h1, with nothing in the guideline saying so. Every instance: the how-to bullet above (its method), and the guideline's own compiled form (it does not keep its own SHOULD rule, and no part says why). Fix: make the how-to describe a way that actually keeps single-h1 in this cookbook, or state plainly, as informative text, that cookr's doc form writes both the meta `title` and an H1, so the compiled doc does not keep single-h1, and why (the rule is SHOULD, so a stated reason is how it is not kept); leave single-h1 as written, since it follows its claim. The conflict with cookr's compile output and the lint FM-11 check is the team's tooling to settle, not this rule's.

## Checked

- R1.1: guideline-defines-scope is MUST on `w3c-define-scope` and `iso-scope-mandatory` only; the placement moved to the new scope-at-beginning at SHOULD on `w3c-scope-at-beginning`. scope-holds-no-requirements is MUST NOT on `iso-scope-no-requirements` ("shall not contain requirements, permissions or recommendations") alone, and its wording now matches that claim; `w3c-scope-no-requirements` keeps a rule in scope-states-facts at SHOULD ("Write simple, direct statements of fact"). examples-are-non-normative is MUST NOT on `iso-examples-no-requirements` alone, narrowed to examples, and `mos-examples-informative` carries notes and figures in notes-and-figures-non-normative at SHOULD NOT. gf-structured-guidance is SHOULD.
- R1.2: gf-roled-parts keeps only the role list, naming `## Slots`, on `diataxis-four-forms`, `w3c-label-in-heading` and `w3c-optional-features-own-section`; the item form and declaration live in declare-values-left-to-implementer alone, which picked up `w3c-optional-feature-designation`. gf-change-history is narrowed to the layout in `change-history-format`; the per-version entry and the account of changes are stated once each, and `w3c-process-document-new-features` moved to change-history-explains-changes. key-rules-identifiable is merged into gf-structured-guidance at SHOULD with both rules' claims; mark-normative-and-informative is merged into informative-part-says-so at SHOULD, with the narrower first-sentence carve-out binding. Both merges are in renames.json and in artifact.json `rule_aliases`, which match.
- R1.3: single-h1 now has one reading of the front-matter-title-plus-H1 case, consistent with `mdl-md025-front-matter-title`. The review focus Layout bullet counts a front-matter `title` as a top-level heading, and the "disagrees with the front-matter `title`" check is gone, so no part restates gf-title-heading. (The how-to's method is raised as the new finding above.)
- R1.4: the review focus no longer checks "a citation not at its end", the review bar no longer checks the build bar, and the title-agreement check is gone; the how-to describes the build bar and citation placement as cookbook conventions, in its informative voice.
- Strength: the ten MUST / MUST NOT rules now listed (`gf-summary-statement`, `conformance-statement`, `guideline-defines-scope`, `scope-holds-no-requirements`, `examples-are-non-normative`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`) cite only mandating claims; each new or merged SHOULD rule is no stronger than its weakest claim.
- Citations: all 52 rules end with a citation; every cited id is a claim in research.json; no `-prior` claim is cited; every claim of a `supported` or `new` verdict is still cited by some rule (script check).
- The review bar lists 9 MUST and 43 SHOULD rules, matching the 52 rules once each with the new and merged names; the build bar has a line for scope-at-beginning, scope-states-facts and notes-and-figures-non-normative, and none for the merged-away names; no part names a merged-away rule.
- The changed reviewer bullets ("A value left to the team declared outside `## Slots`", "A change history not in the layout of the team's `change-history-format` setting", "a scope written as anything but plain statements of fact", "a note or figure made normative") each check a rule in `## Rules`.
- The changed rationale bullets agree with the research: ISO's scope and example bars as MUST NOT, the W3C techniques and the Manual of Style as advice at SHOULD, and the merges explained.
- `cookr roles check` is ok: 52 rules, no findings.
- Frontmatter: `summary` still describes the text after this round's changes and is under 160 characters; tags, platforms and related need no change for a round of merges and splits.

## Rulings

- R1.1: fixed — each of the four MUST rules now cites only mandating claims, and the advisory claims keep rules at SHOULD (scope-at-beginning, scope-states-facts, notes-and-figures-non-normative) or the rule was lowered (gf-structured-guidance).
- R1.2: fixed — gf-roled-parts holds only the role list, gf-change-history only the layout, and the two duplicate pairs are merged at SHOULD with the narrower carve-out binding, recorded in renames.json and `rule_aliases`.
- R1.3: fixed — single-h1 has one reading consistent with `mdl-md025-front-matter-title`, and the how-to and review-focus bullets no longer carry gf-title-heading's agreement check; the how-to's method is a new finding of this round.
- R1.4: fixed — the citation-position, build-bar and title-agreement checks are dropped from the reviewer parts.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/guideline-formatting` (cookr compile and cookr validate run with the given cookr command):

```
[PASS] FM-01: frontmatter present
[PASS] FM-02: id is a valid UUID
[PASS] FM-03: cookbook/index.json has 99eb40d3... at guidelines/cookbook/authoring/guideline-formatting, rdid adc.guideline.cookbook.authoring.guideline-formatting; no domain field; index drift ok
[PASS] FM-04: type is guideline
[PASS] FM-05: version 1.0.1 is valid semver
[PASS] FM-06: all required fields present
[PASS] FM-07: license is MIT
[PASS] FM-08: copyright is "2026 Mike Fullerton"
[PASS] FM-09: created and modified are 2026-11-21
[PASS] FM-10: summary is non-empty
[PASS] FM-11: H1 "Guideline Formatting" matches title
[PASS] FM-11a: links resolve; cookr validate reports no unresolved link for this artifact
[PASS] FM-12: "## Change History" has two rows (1.0.1, 1.0.0)
[PASS] FM-13: no placeholder text
[PASS] GF-01: a summary paragraph directly follows the H1
[PASS] GF-02: rules grouped under H3 headings as bulleted named rules
[PASS] GF-03: rules use RFC 2119 keywords
[PASS] GF-04: review and build parts present

=== LINT SUMMARY ===
Artifact: guideline-formatting
Type: guideline
Pass: 17 | Warn: 0 | Fail: 0
RESULT: CLEAN
```

cookr validate's overall failure comes from other artifacts (activity-triggers, cookbook-formatting, testing guidelines), none against this one.

lint: clean

verdict: fail

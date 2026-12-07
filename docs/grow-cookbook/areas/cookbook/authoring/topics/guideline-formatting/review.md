# Review: guideline-formatting

## Findings

none

## Checked

- how-to-keep-the-rules.md, "Start from the frontmatter": the UUID instruction, the `type: guideline` and no-`domain` description and the empty `approved-by`/`approved-date` instruction are carried in the new text. The last of these matches guide/introduction/conventions.md, which gives `""` as the unapproved value. The bullet is informative and uses no requirement keyword.
- how-to-keep-the-rules.md, "Give the title once, then the summary": it matches single-h1 and what-a-reviewer-looks-for.md ("a front-matter `title` counted as one"). It rests on mdl-md025-front-matter-title and google-single-h1, and it no longer cites FM-11 or exempts the cookbook.
- rules.md, link-instead-of-repeating: it now states one practice (link, invoke by reference) on iso-by-reference and diataxis-reference-links-out, at SHOULD as both claims support. w3c-reuse-not-rewrite is still cited by conv-one-source-per-topic, so no supported claim goes uncited. The build-bar and review-focus lines for both rules still fit.
- rationale.md, the changed bullets checked against their claims:
  - "One title, one hierarchy…": mdl-md025-front-matter-title, mdl-md041-first-line-heading (a "should", so a should-strength expectation), mdl-md001-heading-increment and mdl-custom-rules.
  - The merged "One clear, verifiable, testable thought…": nasa-one-thought, nasa-clear-unambiguous, nasa-unverifiable-terms, nasa-verifiable-by-four-methods, iom-compliance-evaluable, iom-standardized-form, w3c-write-test-assertions and w3c-test-assertions-find-gaps.
  - The extended "Each rule carries its reasons…": nasa-intelligible-rationale, nasa-rationale-captured, iom-reasoning-per-recommendation, iom-evidence-and-gaps and diataxis-explanation-bounded.
  - The trimmed "One home per topic": iso-avoid-duplication, iso-by-reference, w3c-reuse-not-rewrite and diataxis-reference-links-out.
- lossless.json, the entries from R1.2:
  - moved 96 carries the UUID sentence to the how-to.
  - The approved-by sentence is kept verbatim in the how-to.
  - dropped 27 (xml2rfc) and dropped 28 (`enum`, remark-lint) each give a reason for every half. Each is a single sentence with an unsourced half, so it is recorded as dropped and names where its sourced half is carried, the same form as the dropped entries 1, 2 and 7 that round 1 let stand.
  - moved 97 records the headings rationale as moved.
  - moved 98 records the NASA/AGREE sentence as moved.
- live lossless.json and draft-lossless.json hold the same entries. They differ only in the draft's `routed` annotations.
- Frontmatter: the summary is 159 characters and describes the new text; `tags` and `related` are unchanged and still fit.
- `cookr roles check cookbook/guidelines/cookbook/authoring/guideline-formatting`: ok, 52 rules, no findings.

## Rulings

- R1.1: fixed — the bullet is now "Give the title once, then the summary". It keeps single-h1 by giving the title once (frontmatter `title` or first-line H1, never both), drops the copy-the-title instruction, the FM-11 citation and the cookbook-wide exemption, and agrees with what-a-reviewer-looks-for.md.
- R1.2: fixed — #23 is carried and recorded (moved 96), #24 is carried verbatim in the how-to, and #31/#32 are dropped with a reason for each half (dropped 27, 28). #34 is moved (moved 97). On #36 the author's dispute is accepted: "each uniquely referenceable" is supported by iso-list-item-unique-identifier and w3c-variability-identifier-per-item, and carried by gf-named-rules and the Names rationale. Only the NASA attribution lacked a source, and the new text does not repeat it, so moved 98 is right.
- R1.3: fixed — link-instead-of-repeating no longer repeats conv-one-source-per-topic's no-duplication clause or cites w3c-reuse-not-rewrite. It states one practice at SHOULD.
- R1.4: fixed — "Writing each rule" now has two bullets. The compliance and test-assertion bullets are merged into "One clear, verifiable, testable thought…", and "Each rule has its reasons" is merged into "Each rule carries its reasons and its evidence…". The RFC 7322 sentence is gone from "One home per topic".

## Lint

/lint-artifact v2.0.2 ran read-only on the guideline folder with the cookr command given above: Pass 25, Warn 0, Fail 0. RESULT: CLEAN.
- FM-01 to FM-13 pass, FM-11a included. `cookr validate` reports nothing for this artifact.
- GF-01 to GF-04 pass.
- gf-frontmatter-complete, gf-roled-parts, the slots and research folder, and the change history all pass.
- `cookr validate` fails as a whole only on other artifacts (guidelines/testing/ rules that cite no claim), none of them this one.

lint: clean

verdict: pass

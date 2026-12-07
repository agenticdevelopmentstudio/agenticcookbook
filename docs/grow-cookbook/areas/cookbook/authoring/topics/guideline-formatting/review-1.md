# Review: guideline-formatting

## Findings

- how-to-keep-the-rules.md, the "Write the H1 and the summary next" bullet (ruling on single-h1): the bullet says to copy the frontmatter title into the H1 word for word and cites FM-11, which carries on the practice of the contradicted gf-title-heading (lossless.json follows #3 records single-h1 as its replacement). The bullet also says, in an informative part, that this cookbook does not keep single-h1. That exempts the whole cookbook from a rule, which is a normative decision the author may not make, and it contradicts what-a-reviewer-looks-for.md, which checks for "more than one top-level heading … a front-matter title counted as one". Fix: remove the exemption and the copy-the-title-into-the-H1 instruction, and describe keeping single-h1 by giving the title once. The conflict between cookr's source format and FM-11 is a tool behaviour that no outside source speaks to, so hand it to the orchestrator for the team instead of settling it in the how-to. The author does not edit the owner list or the routing.
- lossless.json, mixed follows entries (ruling: a follows entry holds only when every piece of the old sentence restates a routed rule; any unrouted or carried piece is split out, as a moved entry where the new text carries it, or as a dropped entry with a reason where its source is not in the research). These entries break that:
  - #23: "give the artifact a new UUID as its id" is not the content of any routed rule, so it is lost. Fix: carry it in the new text and record it as moved, or record it as dropped with its reason.
  - #24: leaving approved-by and approved-date as "" is not in gf-frontmatter-complete's old field list, so it does not follow that rule. Fix: split it out as moved or dropped with a reason.
  - #31: the xml2rfc half has no source in the research. Fix: record it as dropped. The RFC 7322 half is carried by the rationale bullet "Meta fields are a team's setting", so record it as moved there.
  - #32: the JSON Schema required/additionalProperties half is carried by the rationale. Fix: record it as moved. The `enum` and remark-lint halves have no source. Fix: record them as dropped.
  - #34: the headings rationale is carried by the "One title, one hierarchy" rationale bullet and the mdl-custom-rules line. Fix: record it as moved, not as follows.
  - #36: the NASA and AGREE halves are carried. Fix: record them as moved. "each uniquely referenceable" has no source (nasa-uniquely-referenced is not in the research). Fix: record it as dropped.
  - #19, #29, #30, #59, #60 and #63 also mix content, but each mixes only routed rules or gives a reason for every piece. They stand as written.
- rules.md, conv-one-source-per-topic and link-instead-of-repeating: both rules say the guideline SHOULD NOT repeat what existing documentation already says, and both cite w3c-reuse-not-rewrite. link-instead-of-repeating also bundles several requirements in one rule. Fix: either trim the duplicate clause from link-instead-of-repeating so each rule states one practice, or merge the two rules (both are SHOULD, so the merge stays SHOULD) and record the rename.
- rationale.md, "Writing each rule": three bullets repeat others. "Each rule carries its reasons and its evidence, kept apart from it" overlaps "Each rule has its reasons". "A rule is worded so compliance can be judged…" repeats "One clear, verifiable thought" and "Test assertions find gaps". "One home per topic" repeats RFC 7322 reference marking, which the "Normative and informative" bullet already covers. Fix: merge each pair into one bullet and drop the RFC 7322 sentence from "One home per topic".

## Checked

- Ruling on the six strength-change drops (lossless.json dropped entries 22 to 27): they are lossless. Each practice is carried by a rule at the strength its cited claims support:
  - conformance-statement is MUST, from W3C Requirement 01.
  - guideline-defines-scope is MUST, from w3c-define-scope and iso-scope-mandatory.
  - scope-holds-no-requirements is MUST NOT, from ISO's "shall not".
  - normative-keywords-only-where-required is MUST, from RFC 2119's MUST.
  - references-marked-normative-or-informative is MUST, from RFC 7322's "must".
  - gf-structured-guidance is SHOULD. Its merge with key-rules-identifiable lowered it, because AGREE's rating and W3C's "stick to style" advice are its weakest claims.

  The keyword level changed in each, so recording the old sentence as dropped, not moved, is correct. The old citations (w3c-qa-…) are not in the research, and the renames are recorded.
- gf-roled-parts names the `slots` role, which meets the fixed phase criterion.
- Citations: every cited id exists and is named by a verdict. No rule cites a `-prior` claim, and no supported or new claim goes uncited.
- Strengths: every MUST and MUST NOT rule cites must- or shall-level claims. The refuted json-schema-required claim (trust 80 to 60) carries no MUST, since gf-frontmatter-complete is SHOULD. Merges take the lowest strength. Each rule carries exactly one requirement keyword.
- Routing: the contradicted rules are rewritten (gf-title-heading as single-h1, gf-rfc-keywords, gf-named-rules, gf-roled-parts, conv-role-values, gf-rule-cites-research). Every unsupported rule is left out. The three slots (required-meta-fields, research-record-layout, change-history-format) are declared in slots.md and named by gf-frontmatter-complete, gf-research-folder and gf-change-history.
- renames.json matches artifact.json `rule_aliases`. The three splits (scope-at-beginning, scope-states-facts, notes-and-figures-non-normative) add no duplicate practice.
- a-complete-review-must-establish.md lists every MUST rule and every SHOULD rule, in rules.md order, with nothing missing or extra. The build bar has one line per rule.
- Each informative part labels itself in its first sentence. references.md marks each reference normative or informative.
- The frontmatter summary is 159 characters (no more than 160). The tags and `related` fit the new text. The version, modified date and history are in order.
- `cookr roles check`: ok, 52 rules, no findings. `cookr validate` fails only on other artifacts, and reports nothing for guideline-formatting or the authoring area.

## Lint

/lint-artifact v2.0.2 ran read-only on the guideline folder, using the cookr command given in the prompt: 0 errors, 0 FAIL, 0 WARN.
- FM-01 to FM-13 pass. `cookr validate` reports no link or index drift for this artifact, and its 4 in-text `cookbook:` links resolve.
- GF-01 to GF-04 pass. `cookr roles check` is ok (52 rules, 0 findings) and `cookr validate --research` passes.
- The part order and roles, the informative labels, the normative/informative split of the references and the change history all pass.
- The repo-wide rule-cites-nothing failures are all under guidelines/testing/, outside this artifact.

lint: clean

verdict: fail

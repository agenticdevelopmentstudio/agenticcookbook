# Review: guideline-formatting

## Findings

- `rules.md`, the MUST rules that cite an advisory claim (criteria 2 and 3, strength rule): four MUST rules cite a claim whose source only suggests or advises, so each rule is stronger than its weakest cited claim. Every instance:
  - **guideline-defines-scope** (MUST) cites `w3c-scope-at-beginning`, a W3C QA Framework *technique* ("Include the scope section in the beginning of the document"; trust basis "W3C Recommendation technique"). Research treats techniques as suggestions (`w3c-optional-features-own-section`, same kind, is read as "suggests"). The "at its beginning" half of the rule rests on this claim alone.
  - **scope-holds-no-requirements** (MUST NOT) cites `w3c-scope-no-requirements`, also a W3C technique (trust basis "W3C Recommendation technique"), beside the mandating `iso-scope-no-requirements`.
  - **examples-are-non-normative** (MUST NOT) cites `mos-examples-informative`, from the W3C Manual of Style, which by research's own record "holds no requirements for W3C publications, so it advises" (`mos-distinguish-informative` trust basis, same source).
  - **gf-structured-guidance** (MUST) cites `w3c-stick-to-style`, a technique the claim itself reads as advice ("The W3C advises ... it should stick to it"), and `w3c-differentiate-requirements`, a rationale sentence ("It is important ..."), beside the mandating `w3c-consistent-requirement-style`.
  Fix: either lower each of the four to SHOULD / SHOULD NOT (and move them, in `a-complete-review-must-establish.md`, from the MUST list to the SHOULD list), or keep MUST on the mandating claims only and carry the advisory claims in a separate SHOULD rule so they keep a rule (for guideline-defines-scope: MUST define its scope on `w3c-define-scope`, `iso-scope-mandatory`, and a SHOULD rule placing it at the beginning on `w3c-scope-at-beginning`). The other six MUST rules (`gf-summary-statement`, `conformance-statement`, `normative-keywords-only-where-required`, `keywords-impose-no-method`, `references-marked-normative-or-informative`, `released-versions-immutable`) cite only mandating claims and are right.
- `rules.md`, unmerged overlaps (criterion 5, merge): rules requiring the same practice are left as separate rules. Every instance:
  - **gf-roled-parts** and **declare-values-left-to-implementer**: gf-roled-parts defines the `slots` part as one "that declares the values no source fixes, one item per slot written `` - `kebab-name`: … ``" and cites the same values-left-to-the-implementer claims (`w3c-optional-features-own-section`, `w3c-variability-identifier-per-item`, `iso-supplier-values-stated`, `c11-implementation-choices-listed`, `vale-params`), while declare-values-left-to-implementer requires the same declaration. Fix: gf-roled-parts keeps only the role list (with `slots` named in it) on its role claims, and the slot declaration and item form live in declare-values-left-to-implementer alone (or merge them, at SHOULD). This also takes gf-roled-parts back to one requirement (one-requirement-per-rule).
  - **gf-change-history**, **change-history-entry-per-version** and **change-history-explains-changes**: gf-change-history requires a guideline to "document the changes of each version", which is what the other two require (all three cite `kac-entry-per-version` or the W3C/ISO change claims). Fix: narrow gf-change-history to the layout ("laid out as the team sets in `change-history-format`") so the per-version entry and the account of changes are stated once each, or merge at SHOULD.
  - **gf-structured-guidance** and **key-rules-identifiable**: a consistent style "that sets them apart from the rest of its text" and each rule "easy to pick out where it stands" are the same practice (requirements distinguishable from the rest). Fix: merge into one rule at the lower strength, SHOULD, citing both rules' claims, and record `key-rules-identifiable` (or the merged-away name) in renames.json.
  - **mark-normative-and-informative** and **informative-part-says-so**: both require informative content to be marked as such; informative-part-says-so is the narrower carve-out (say so in the first sentence). Fix: merge at SHOULD with the narrower carve-out binding, and record the merged-away name in renames.json.
- `rules.md` **single-h1**, `how-to-keep-the-rules.md` "Write the title, then the summary", `what-a-reviewer-looks-for.md` Layout bullet 2 (replace routing, criterion 5; rule-specific-and-unambiguous): the replacement for the contradicted `gf-title-heading` is ambiguous, and the informative and reviewer parts still carry the prior rule. single-h1 says the title is "given by the front-matter `title` or written as the file's first line" without saying whether a front-matter `title` plus an H1 is one top-level heading or two; its own claim `mdl-md025-front-matter-title` says the front-matter title *is* the top-level heading and a later H1 is reported. The how-to then says "Let the front-matter `title` and the H1 agree", and the review focus lists "a title heading that disagrees with the front-matter `title`", which is the prior gf-title-heading ("The first H1 heading MUST match the frontmatter `title` field exactly") restated as a check. Fix: write single-h1 so it has one reading of the front-matter-title-plus-H1 case, consistent with `mdl-md025-front-matter-title`, and make the how-to and the review-focus bullet follow it; drop the "disagrees with the front-matter `title`" check, which no current rule states.
- `what-a-reviewer-looks-for.md` and `a-complete-review-must-establish.md`, checks no rule states (criterion 5, leave out; completeness): the reviewer parts check cookr mechanics that the routing left out (`conv-roled-artifact-complete` and the other cookr-mechanics rules returned to the team) and that no rule in `## Rules` requires. Every instance: review focus "a citation not at its end" (Rules bullet 6; gf-rule-cites-research requires only an explicit link to the claims); review bar "The build bar has exactly one line per named rule and no other line naming anything" (no rule requires a build bar at all); and the title-agreement check named in the finding above. Fix: drop these checks from the reviewer parts, or state each as a rule from research claims; the how-to may still describe cookr's conventions as informative text.

## Checked

- Every named rule ends with exactly one citation, `(claim: …)` or `(claims: …)`, with nothing after it; every cited id is a claim in research.json named by some verdict; no rule cites a `-prior` claim (script check over all 51 rules).
- Every claim of every `supported` and `new` verdict is cited by at least one rule; every supported, new, slot and contradicted verdict's rule is present or mapped in renames.json, and every renames.json target exists in `## Rules`.
- The refuted claim `json-schema-required` is cited only by gf-frontmatter-complete, which stands at SHOULD.
- The forty-one SHOULD / SHOULD NOT rules are no stronger than their weakest cited claims.
- The six contradicted rules are rewritten from their routed claims, none in its prior words: single-h1 (for gf-title-heading), gf-rfc-keywords at SHOULD on RFC 8174 and the W3C styles claims, gf-named-rules at SHOULD, gf-roled-parts with the `slots` role, gf-rule-cites-research at SHOULD; conv-role-values merged into gf-roled-parts.
- renames.json maps gf-title-heading, conv-named-rules, conv-role-values, conv-roled-parts, conv-research-cited and conformance-and-scope-statement to survivors, each merged at SHOULD or at the survivor's justified strength; artifact.json `rule_aliases` matches it.
- The nine unsupported rules (no-domain-field, gf-type-field, conv-roled-artifact-complete, conv-no-roles-under-reviewing, conv-four-skills, conv-skill-names, conv-legacy-keeps-working, gf-compliance-section, gf-triggers-field) are absent from `## Rules`, as routed.
- The three routed slots, `required-meta-fields`, `research-record-layout` and `change-history-format`, are declared in `## Slots` with what each takes, and named by gf-frontmatter-complete, gf-research-folder and gf-change-history, none of which fixes a value.
- No real split and no open question, so no rule needs to name two sides.
- `cookr roles check` is ok: 51 rules, no findings; the build bar has one line per named rule; the review bar lists all 10 MUST and 41 SHOULD rules once each.
- Frontmatter: `summary` is 159 characters and describes the new text (slots, cited rules, labelled informative parts); `tags` add `research` and `slots`; `platforms` is empty, right for a cookbook-authoring guideline; `related` holds the four guidelines the intro links plus recipe-quality template-conformance.
- The intro has a summary under the title, a conformance statement and a scope statement holding no requirement, and links the neighbouring guidelines rather than restating them.
- How-to, examples, rationale and references each open by saying they are informative; the examples' rule text is fenced and labelled sample text; the references part marks each reference normative or informative.
- The rationale gives the sources behind every rule group, and its account of strengths (keywords and evidence link at SHOULD, JSON Schema claim partly refuted) agrees with the research and the second check.
- Version, `modified` and Change History are left for stage 5's `cookr bump` (not reviewed, per criterion 6).

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/guideline-formatting` (structure only; the settings-based checks of gf-frontmatter-complete, gf-research-folder and gf-change-history were not run against team settings):

```
[PASS] FM-01: frontmatter present
[PASS] FM-02/FM-03: id 99eb40d3-98a6-4213-9fee-f8a62694dba4 is a UUID and has an index entry at guidelines/cookbook/authoring/guideline-formatting
[PASS] FM-04/FM-05/FM-07/FM-08/FM-09/FM-10: type guideline, version 1.0.1, MIT, "2026 Mike Fullerton", ISO dates, summary present
[PASS] FM-06: all required fields present
[PASS] FM-11: H1 "Guideline Formatting" matches title
[PASS] FM-11a: no failure reported for this artifact by cookr validate
[PASS] FM-12: Change History present, 2 rows, newest first
[PASS] FM-13: no placeholder text
[PASS] GF-01: summary directly under the H1
[PASS] GF-02: structured as named rule bullets under headings
[PASS] GF-03: all 51 rules carry an RFC 2119 keyword
[PASS] GF-04: Rules and review-bar parts present
[PASS] rule research citations: all 51 rules cite claims, and every cited claim id exists in research/research.json
[PASS] single H1 and no skipped heading levels in the compiled doc

=== LINT SUMMARY ===
Artifact: guideline-formatting
Type: guideline
Pass: 14 | Warn: 0 | Fail: 0
```

`cookr validate` fails repo-wide on `unknown-claim` errors in the testing guidelines; none involve this artifact.

RESULT: CLEAN

lint: clean

verdict: fail

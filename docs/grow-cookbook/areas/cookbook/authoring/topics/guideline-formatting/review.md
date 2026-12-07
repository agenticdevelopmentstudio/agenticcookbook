# Review: guideline-formatting

## Findings

- `a-build-must-establish.md` line 12 and `what-a-reviewer-looks-for.md` line 12 (both changed this round; behavioral-requirements, cookbook-compliance): the checks for `gf-summary-statement` tie the summary to an H1, but the rule only says "directly under its title". Under `single-h1` the title is either the front-matter `title` or a first-line H1, so a guideline that keeps `single-h1` with a front-matter `title` has no H1. The checks would then fail a conforming guideline and test something no rule states. Both instances: (1) build bar: "`gf-summary-statement`: a summary statement appears immediately after the H1."; (2) review focus: "A summary that is not directly under the H1". Fix: word both as "directly under the title". This cookbook's practice, where the summary sits immediately after the intro's H1, already lives in the how-to ("Write the H1 and the summary next"), so retarget that lossless.json entry (the old review-bar sentence, L3.1) to `how-to-keep-the-rules` instead of keeping the H1 wording in the bar.
- `rules.md` **notes-and-figures-non-normative** (line 29) and its build-bar line (`a-build-must-establish.md` line 29), both changed this round (criteria 5, unmerged overlap): the rule now reads "SHOULD NOT make any example, diagram, figure or note normative". That puts examples under it, and examples are already governed by **examples-are-non-normative** ("An example MUST NOT state a requirement", `iso-examples-no-requirements`). So two separate rules now require the same practice for examples, at different strengths. Its claim `mos-examples-informative` does cover examples. Still, `examples-are-non-normative` is the narrower case at the higher strength and binds, so the overlap has to go. Fix: return notes-and-figures-non-normative to notes, diagrams and figures (drop "example") in the rule and its build-bar line. Carry the old `examples-are-non-normative` sentence (L3.72) by retargeting its lossless.json entry to `examples-are-non-normative` and `notes-and-figures-non-normative`.
- `rules.md` **conv-one-source-per-topic** (line 67) against **link-instead-of-repeating** (line 68), both changed this round (criteria 5, unmerged overlap): conv-one-source-per-topic now opens "A guideline SHOULD NOT duplicate what existing documentation already says", and link-instead-of-repeating now opens "A guideline SHOULD link to material held in another document rather than contain it". These are one practice, not repeating another document's content, stated as two rules, and both cite `w3c-reuse-not-rewrite`. Fix: either restore conv-one-source-per-topic to its topic-level requirement ("A topic SHOULD be written once, in one guideline") and let link-instead-of-repeating carry the don't-duplicate sentence (retarget L3.84's lossless entry there), or merge the two into one SHOULD and record the merged-away name in renames.json.
- `rules.md` **change-history-not-commit-log** (line 78), changed this round (source-fidelity, the strength rule): "A change history entry SHOULD NOT be a commit-log diff, so the change history is never a log of commits". The trailing "never" states an absolute, which is stronger than the rule's SHOULD NOT and stronger than its claim `kac-not-commit-log` ("a bad idea"). This is the only rule changed this round with such an absolute. Fix: drop the "so … never …" clause, or word it as the outcome the SHOULD NOT aims at ("so the change history is not a log of commits").
- `what-a-reviewer-looks-for.md` line 41 and `how-to-keep-the-rules.md` line 15, both changed this round (behavioral-requirements, cross-recipe-consistency): both treat a new version as what makes a rename acceptable. **stable-rule-identifiers** says a rule's name SHOULD stay the same from one version to the next, and **no-positional-rule-identifiers** says a rule SHOULD NOT be identified by position at all. Both instances: (1) review focus: "A rule renamed or numbered by position, or a released version's content changed, without a new version", which implies a rename or positional numbering is fine with a new version, and which contradicts line 31 of the same part ("a name changed between versions"); (2) how-to: "a rename comes only with a new version". Fix: make line 41 "A released version's content changed in place rather than released as a new version" (renames and positions are already line 31). In the how-to, say a name stays the same from one version to the next, and when one must change, `cookr roles rename` keeps the old name as an alias.
- `what-a-reviewer-looks-for.md` line 27, added this round (behavioral-requirements; the R1.4 principle that the reviewer parts check only what a rule states): "A bullet in a `rules` part that has no kebab-case name". No rule requires kebab-case. **gf-named-rules** asks for a unique, readable name, and the author's own dispute of L3.64 says the research holds no claim for the kebab form. Fix: "that has no name"; the kebab-case form stays in the how-to as this cookbook's practice.
- `rationale.md` line 32, "A rule is worded so compliance can be judged, and says what it asks and when" (added this round; source-fidelity): "the W3C QA Framework describes test assertions as measurable or testable statements" rests on no claim in research.json. The W3C claims on test assertions are `w3c-write-test-assertions` and `w3c-test-assertions-find-gaps`, and neither describes assertions as measurable or testable statements. Nothing else in the rationale text added this round lacks a claim. Fix: drop the clause, or restate it from `w3c-test-assertions-find-gaps`.

## Checked

- R2.1/R3.1: the how-to bullet "Write the H1 and the summary next" now says the intro part carries an H1 matching the meta `title` (the source format puts it there, FM-11 checks it), says neither the source folder nor the compiled doc keeps `single-h1`, this guideline included, gives that as the stated reason the SHOULD is not kept, and describes the single-title method only for a guideline outside this tooling. `single-h1` is unchanged.
- `cookr roles lossless --base b37bf7e… --draft`: 32 of the 102 L3 entries no longer fail (L3.1, 2, 3, 5, 17, 18, 19, 20, 24, 25, 28, 29, 30, 31, 32, 36, 37, 41, 43, 60, 65, 70, 71, 85, 87, 88, 92, 93, 94, 95, 99, 102). The other 70 still fail mechanically, and each has a ruling below.
- The disputes' claim-existence statements are right. `json-schema-enum`, `rfc7991-front-matter-metadata`, `remark-lint-frontmatter-schema`, `wcag-sc-number-and-short-name`, `rfc7991-anchor-attribute`, `vale-markup-aware-scopes`, `w3c-qa-consistent-requirement-style`, `asvs-versioned-identifiers` and `diataxis-how-to-link-out` are not in research.json. None of the research's citation URLs is WCAG, xml2rfc/RFC 7991, ASVS, Fowler, GOV.UK, Astro, remark-lint, the National Academies chapters or markdownlint CustomRules.md.
- `json-schema-required` was refuted by the second check (trust 80→60), so `gf-frontmatter-complete` cannot be a MUST, as the L3.56 dispute says.
- `rfc2119-sparingly` says the keywords "MUST only be used where it is actually required", which supports `normative-keywords-only-where-required` at MUST (L3.63). `w3c-include-conformance-clause` is a QA Framework Requirement, which supports `conformance-statement` at MUST (L3.61).
- routing.md leaves out no-domain-field, gf-type-field, conv-roled-artifact-complete, conv-no-roles-under-reviewing, conv-four-skills, conv-skill-names, conv-legacy-keeps-working, gf-compliance-section and gf-triggers-field. It makes required-meta-fields, research-record-layout and change-history-format slots. owner-list.md has no splits and no questions, which matches the disputes on L3.45 and the old review-bar lists.
- The other rule rewordings this round follow their claims at their stated strength: gf-summary-statement, summary-complete-in-itself, gf-roled-parts, informative-part-says-so (the merged mark-normative-and-informative, in renames.json), one-requirement-per-rule and released-versions-immutable.
- The other rationale text changed this round matches its claims. That covers the W3C conformance clause and scope, the consistent requirement style, Diátaxis consistency, RFC 2119 care and method, Microsoft and Google lists, NASA, IOM and AGREE II, SemVer, the W3C Process "publicly", and Keep a Changelog's "full of noise".
- `cookr roles check` on the folder: ok, 52 rules, no findings, four skills compiled.
- Frontmatter: the summary is 155 characters and describes the new text. Tags and related fit.

## Rulings

- R2.1: fixed — the how-to now states plainly that this cookbook's intro carries an H1 matching the meta `title`, so neither form keeps `single-h1`, and gives that as the stated reason; `single-h1` is left as written.
- R3.1: fixed — both wrong statements are gone ("The source folder then keeps `single-h1`", "the compiler writes that H1"). The text now says the source format puts the H1 in the intro and FM-11 checks it, and confines the single-title method to a guideline outside this tooling.
- L3.1: fixed — the sentence is present again (but see the first finding: it belongs in the how-to, not the build bar).
- L3.2: fixed — carried verbatim in the build bar.
- L3.3: fixed — carried verbatim in the build bar.
- L3.4: disputed-accepted — the four required roles and the `routes`/`hosts/` ban are conv-roled-artifact-complete, which routing.md leaves out; gf-roled-parts carries the role-per-part part.
- L3.5: fixed — carried in the gf-roled-parts build-bar line.
- L3.6: disputed-accepted — conv-four-skills is left out by routing.md.
- L3.7: disputed-accepted — conv-skill-names is left out by routing.md.
- L3.8: disputed-accepted — conv-legacy-keeps-working is left out by routing.md.
- L3.9: disputed-accepted — the heading, columns and place are the `change-history-format` slot per routing.md.
- L3.10: disputed-accepted — the old MUST list names left-out and replaced rules at old strengths; the current review bar lists every current MUST.
- L3.11: disputed-accepted — same as L3.10 for the SHOULD list.
- L3.12: disputed-accepted — gf-compliance-section is left out by routing.md.
- L3.13: disputed-accepted — no rule requires a build bar (R1.4); the how-to keeps the informative build-bar description.
- L3.14: open — no dispute, and the entry still fails. The example now says "each version is one change history row", but lossless.json still targets `what-a-reviewer-looks-for`. Retarget the entry to `examples`.
- L3.15: disputed-accepted — `type: guideline` and no `domain` are the left-out gf-type-field and no-domain-field, and the field list is the `required-meta-fields` slot.
- L3.16: disputed-accepted — the approval stamp fields are part of the field list routing.md makes the `required-meta-fields` slot's value.
- L3.17: fixed — carried in the how-to.
- L3.18: fixed — carried in the how-to.
- L3.19: fixed — carried in the how-to.
- L3.20: fixed — carried in the how-to.
- L3.21: disputed-accepted — no claim states the weakest-claim rule; it belongs to rule-ownership-and-strength, which the how-to links (link-instead-of-repeating).
- L3.22: disputed-accepted — `research/research.json` and verdicts are the `research-record-layout` slot; the how-to keeps "each id is a claim in the folder's research record".
- L3.23: open — dispute rejected. "No claim speaks to it" is not a reason to drop how-to text. The how-to is informative and needs no claim, and it keeps other cookr practice that no claim covers (`cookr roles set`, `cookr bump`, the build bar). Continuation indenting is no left-out rule and no slot. Restore it in the how-to as this cookbook's practice and retarget the entry.
- L3.24: fixed — carried in the how-to (but see the fifth finding on its rename wording).
- L3.25: fixed — carried in the how-to.
- L3.26: disputed-accepted — xml2rfc v3 is not a research source; the RFC 7322 part is kept in "Meta fields are a team's setting".
- L3.27: disputed-accepted — JSON Schema `enum` and remark-lint-frontmatter-schema are not in the research; `required`/`additionalProperties` are kept.
- L3.28: fixed — carried in the rationale.
- L3.29: fixed — carried in the rationale.
- L3.30: fixed — carried in the rationale.
- L3.31: fixed — carried in the rationale.
- L3.32: fixed — carried in the rationale.
- L3.33: disputed-accepted — the keyword rule "kept for the owner" was replaced by the contradicted verdict on gf-rfc-keywords; owner-list.md is empty.
- L3.34: disputed-accepted — WCAG, xml2rfc anchors and Vale scopes are not research sources.
- L3.35: disputed-accepted — OWASP ASVS is not a research source; the Manual of Style part is kept from `mos-keep-anchors-across-versions`.
- L3.36: fixed — carried in the rationale (but see the last finding on its W3C clause).
- L3.37: fixed — carried in the rationale.
- L3.38: disputed-accepted — Martin Fowler is not a research source; the Diátaxis part is kept.
- L3.39: disputed-accepted — WCAG 2.2 is not a research source; the W3C, Manual of Style and RFC 7322 parts are kept.
- L3.40: disputed-accepted — GOV.UK and `diataxis-how-to-link-out` are not in the research; the Diátaxis reference part is kept.
- L3.41: fixed — carried in the rationale.
- L3.42: disputed-accepted — no claim covers a status section; the substantive-changes part is kept.
- L3.43: fixed — carried in the rationale.
- L3.44: disputed-accepted — Astro and Vale's existence check are not in the research; Write the Docs and MD043 are kept.
- L3.45: disputed-accepted — routing.md and owner-list.md settle every old owner question; none is open.
- L3.46: disputed-accepted — not a research source; the references part lists only the research's sources.
- L3.47: disputed-accepted — not a research source.
- L3.48: disputed-accepted — not a research source.
- L3.49: disputed-accepted — not a research source (the research holds markdownlint's README and Rules.md).
- L3.50: disputed-accepted — not a research source.
- L3.51: disputed-accepted — not a research source.
- L3.52: disputed-accepted — not a research source.
- L3.53: disputed-accepted — not a research source.
- L3.54: disputed-accepted — not a research source.
- L3.55: disputed-accepted — not a research source.
- L3.56: disputed-accepted — the field list is the `required-meta-fields` slot, and the second check refuted `json-schema-required`, so MUST cannot stand.
- L3.57: disputed-accepted — gf-type-field is left out by routing.md, and `json-schema-enum` is not in the research.
- L3.58: disputed-accepted — it cites `gf-title-heading-prior`, which can never be cited; replaced by single-h1.
- L3.59: disputed-accepted — the rule's MUST and "ahead of the body" are kept, and its claims speak of the title, not an H1 (but see the first finding: the H1 wording must not live in the build bar).
- L3.60: fixed — carried in summary-complete-in-itself.
- L3.61: disputed-accepted — `w3c-include-conformance-clause` is a Requirement, so conformance-statement is a MUST; the statement is kept.
- L3.62: disputed-accepted — the old MUST is not supported; its claims set SHOULD.
- L3.63: disputed-accepted — `rfc2119-sparingly` supports MUST; the old SHOULD understated it.
- L3.64: disputed-accepted — the contradicted gf-named-rules is replaced, and its old claims are not in the research.
- L3.65: fixed — carried in one-requirement-per-rule.
- L3.66: disputed-accepted — the ASVS claims are not in the research; the rule now cites `iso-dated-references-renumbering` at SHOULD NOT.
- L3.67: disputed-accepted — the role table and its worked example are conv-four-skills mechanics, which routing.md leaves out.
- L3.68: disputed-accepted — build-bar mechanics; see L3.13.
- L3.69: disputed-accepted — the role-to-skill table row is conv-four-skills.
- L3.70: fixed — carried in gf-roled-parts.
- L3.71: fixed — carried in informative-part-says-so.
- L3.72: open — no dispute, and the entry still fails. Its content was pushed into notes-and-figures-non-normative, which creates the overlap in the second finding, and lossless.json still targets `informative-text-not-normative-sounding`. Retarget to `examples-are-non-normative` and `notes-and-figures-non-normative`.
- L3.73: disputed-accepted — it cites a `-prior` claim of the left-out conv-roled-artifact-complete.
- L3.74: disputed-accepted — it cites `conv-role-values-prior`; that rule was replaced by gf-roled-parts.
- L3.75: disputed-accepted — conv-no-roles-under-reviewing is left out, and the sentence cites a `-prior` claim.
- L3.76: disputed-accepted — it cites `conv-four-skills-prior`, a left-out rule.
- L3.77: disputed-accepted — it cites `conv-skill-names-prior`, a left-out rule.
- L3.78: disputed-accepted — conv-legacy-keeps-working is left out.
- L3.79: disputed-accepted — the record's fields are the `research-record-layout` slot.
- L3.80: disputed-accepted — verdict values are the research record's layout (slot).
- L3.81: disputed-accepted — owner-decides handling is cookr and record-layout mechanics; no rule cites a `-prior` claim now.
- L3.82: disputed-accepted — it cites `gf-research-folder-prior`; the contradicted rule is replaced.
- L3.83: disputed-accepted — it cites `gf-rule-cites-research-prior`; the contradicted rule is replaced.
- L3.84: open — no dispute, and the entry still fails. Its content was pushed into conv-one-source-per-topic, which creates the overlap in the third finding, and lossless.json still targets `a-complete-review-must-establish` and `rationale`. Retarget it to whichever rule carries the don't-duplicate practice once the overlap is resolved.
- L3.85: fixed — carried in link-instead-of-repeating.
- L3.86: disputed-accepted — the columns are the `change-history-format` slot, and `w3c-process-document-substantive-changes` supports documenting changes, not columns.
- L3.87: fixed — carried in change-history-not-commit-log (but see the fourth finding).
- L3.88: fixed — carried in released-versions-immutable.
- L3.89: disputed-accepted — gf-compliance-section is left out, and the sentence cites a `-prior` claim.
- L3.90: disputed-accepted — gf-triggers-field is left out, and the sentence cites a `-prior` claim.
- L3.91: disputed-accepted — the `domain`, `type` and `triggers` checks belong to left-out rules; the missing-field check is kept for `required-meta-fields`.
- L3.92: fixed — carried in the review focus (but see the first finding on "under the H1").
- L3.93: fixed — carried in the review focus.
- L3.94: fixed — carried in the review focus (but see the sixth finding on "kebab-case").
- L3.95: fixed — carried in the review focus.
- L3.96: disputed-accepted — `research/research.json` and verdicts are the `research-record-layout` slot; the no-citation check is kept.
- L3.97: disputed-accepted — required roles, `routes`/`hosts/` and reviewing-folder placement are left-out rules; the role check is kept.
- L3.98: disputed-accepted — build-bar mechanics; see L3.13.
- L3.99: fixed — carried in the review focus (but see the fifth finding on its wording).
- L3.100: disputed-accepted — the last-section and column checks are the `change-history-format` slot; the rest is kept.
- L3.101: disputed-accepted — gf-compliance-section is left out by routing.md.
- L3.102: fixed — carried in the review focus.

## Lint

/lint-artifact v2.0.2 on `cookbook/guidelines/cookbook/authoring/guideline-formatting` (guideline v1.0.1, id 99eb40d3-98a6-4213-9fee-f8a62694dba4, compiled into the scratchpad): CLEAN, Pass 24, Warn 0, Fail 0.
- FM-01 to FM-10: PASS
- FM-11, the H1 "Guideline Formatting" matches `title`: PASS
- FM-11a, links in format 2: PASS
- FM-12, Change History has 2 rows: PASS
- FM-13: PASS
- GF-01 to GF-04: PASS
- gf-roled-parts, gf-summary-statement/conformance-statement/guideline-defines-scope, gf-named-rules/gf-rule-cites-research, gf-change-history, declare-values-left-to-implementer and single-h1 (the doc states this cookbook does not keep it): PASS
- Repo-wide `cookr validate` fails on `unknown-claim` errors in `guidelines/testing…` artifacts, none of them in this artifact. `cookr roles check` on this folder: ok.

lint: clean

verdict: fail

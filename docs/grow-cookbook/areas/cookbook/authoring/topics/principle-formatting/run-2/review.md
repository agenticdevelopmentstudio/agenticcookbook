# Review: principle-formatting

## Findings

none

## Checked

- diff-4.md changes `rules.md` (pf-bullet-list-shape, pf-only-what-the-agent-lacks, pf-format-checks-tool-enforced), `how-to-keep-the-rules.md` (the `cookr roles check` line), `what-a-reviewer-looks-for.md` (list-shape and body-cap lines), `a-build-must-establish.md` (pf-bullet-list-shape, pf-only-what-the-agent-lacks) and `rationale.md` (list-shape, state-why, only-what-the-agent-lacks, observed-gap, format-checks and named-rules items). The source part files carry the same text as draft.md.
- Every claim cited in `rules.md` exists in research.json and is named by a verdict. No `-prior` claim is cited, and every non-prior claim a verdict names is cited by some rule.
- `pf-bullet-list-shape` ("two to seven fairly short items, at least two and, where it can, no more than seven, all of one structure") follows `ms-list-length` ("at least two items but (if possible) no more than seven items", each fairly short) at SHOULD. The build line, the reviewer line and the rationale item match it.
- `pf-only-what-the-agent-lacks`: the new SHOULD NOT clause follows `rules-linter-not-style-guide` and `claude-code-already-knows`. "Since the model reads the text whatever its headings" follows `context-eng-formatting-less-important` as research.json words that claim. The rule is a merge of pf-only-what-the-agent-lacks, pf-no-copied-conventions and pf-text-holds-untooled-guidance, all supported and all at SHOULD, so it is no stronger than the weakest. renames.json and `rule_aliases` both map the merged names to it.
- `pf-format-checks-tool-enforced` now cites `markdownlint-md025-front-matter-title`, which the pf-title-heading verdict names. The added "front-matter `title` counted as its top-level heading" matches that claim's quote. The rule stays at SHOULD.
- `how-to-keep-the-rules.md`: running `cookr roles check` on the folder returns `ok: true`, 33 rules, no findings and four skills. That supports "the census of roled parts and that every rule has its build line".
- `what-a-reviewer-looks-for.md`: "(in this cookbook, ~50 lines)" is the team's `principle-body-line-cap` setting as `## Slots` declares it. It sits in an informative part and fixes no value in a rule, the same pattern as the `bullet-sentence-form` note in the how-to, so criterion 5's slot rule holds.
- `rationale.md`: the new wording holds to its claims. `ms-list-length` gives "fairly short". `diataxis-explanation-deepens` gives "gives the why", since its trust basis notes the page lists "why: reasons and justifications". `rules-add-on-repeated-mistake` gives "add rules only when the agent makes the same mistake repeatedly", the source's own "only". `markdownlint-md025-front-matter-title` gives "MD025 counts a front-matter title as the top-level heading". Some rationale items now mention a claim cited by a sibling rule rather than by the rules they head: `rules-add-on-repeated-mistake` in the only-what-the-agent-lacks item, `ms-list-length` in the named-rules item, and `context-eng-formatting-less-important` in the format-checks item. Each such claim is cited elsewhere in `rules.md` and stated faithfully. No recipe-quality rule limits an informative rationale item to its own rule's claims, so this is not a finding.
- second-check.md records exactly one correction, a refutation of `claude-code-important-wont-fix` (supports-claim partly), and confirms every other checked claim. `exceptionless-rules-enforced-outside-text` cites it at SHOULD, so the strength rule holds. No rule is MUST except `pf-frontmatter-complete`, whose claims `skills-frontmatter-required` and `json-schema-required` are unrefuted.
- The research.json check: pep-preamble-required, astro-frontmatter-schema, codex-lint-in-ci, agentsmd-any-headings, evaluator-optimizer, markdownlint-custom-rules-frontmatter, vale-script, vale-metric-formulas, ms-lists-short, cursor-use-a-linter, skill-frontmatter-required, docs-as-code, claude-md-hooks-for-absolutes, md043-required-headings, skills-lighter-than-always-loaded and agentskills-progressive-disclosure are not claims in research.json. That bears out the disputes resting on R1.6.
- routing.md: the returned rules (pf-no-domain-field, pf-type-field, standard-research-cited, roles-vocabulary, roles-every-part-roled, roles-four-skills and roles-principle-routing) are absent. The replaced rules (pf-title-heading, pf-statement, pf-bullet-for-a-repeated-mistake, pf-change-history and roles-principle-skill-names) are written from their named claims, never their prior words. Both slots are declared in `## Slots` and named by their rules. owner-list.md has no real split.
- Frontmatter `summary` is exactly 160 characters and still describes the text.

## Rulings

- L3.1: disputed-accepted — the `domain` ban is pf-no-domain-field, which routing returns to the team as unsupported. Its absence is never a finding (criterion 5).
- L3.2: disputed-accepted — requiring `type: principle` is pf-type-field, which was returned as unsupported. pf-format-checks-tool-enforced already sends the type value to a schema check (json-schema-enum).
- L3.3: disputed-accepted — the matching H1 is pf-title-heading's prior wording. Routing replaces that contradicted rule from the MD025 and google-unique-h1 claims, which support one title. The H1 survives as the recorded exception (Q12).
- L3.4: disputed-accepted — "core idea, typically one to three sentences" is pf-statement's prior wording. That rule is replaced from claims that fix no length (R1.3).
- L3.5: fixed — pf-bullet-list-shape now says "two to seven fairly short items".
- L3.6: disputed-accepted — the repeated-mistake-only condition is the contradicted rule's prior wording. It is replaced by pf-bullet-for-an-observed-gap from claude-md-add-triggers-include-teammate and skills-identify-gaps.
- L3.7: disputed-accepted — the heading, last position and four columns are pf-change-history's prior wording. No keepachangelog or MD043 claim fixes them.
- L3.8: disputed-accepted — standard-research-cited was returned as unsupported.
- L3.9: disputed-accepted — roles-vocabulary was returned as unsupported.
- L3.10: disputed-accepted — the `routes`/`hosts/` ban is roles-every-part-roled, which was returned as unsupported.
- L3.11: disputed-accepted — the four skills are roles-four-skills, which was returned as unsupported.
- L3.12: disputed-accepted — the fixed `principle-t` names are prior wording. skills-consistent-naming supports only one consistent pattern.
- L3.13: disputed-accepted — roles-principle-routing was returned as unsupported.
- L3.14: disputed-accepted — the `domain` and `type` checks come from returned rules. The required-field check is kept.
- L3.15: disputed-accepted — "follow the H1" and "one to three sentences" are replaced prior wording, and no claim fixes the length.
- L3.16: disputed-accepted — the repeated-mistake check is the replaced condition, and the observed-gap check is kept.
- L3.17: disputed-accepted — "last" and "four columns" are replaced prior wording that no claim supports.
- L3.18: disputed-accepted — the per-rule citation check is standard-research-cited, which was returned.
- L3.19: disputed-accepted — each missing piece belongs to a returned rule (standard-research-cited, roles-every-part-roled, roles-four-skills, roles-principle-routing). The rest is kept.
- L3.20: disputed-accepted — "typically in one to three sentences" is prior wording, and no claim fixes the length.
- L3.21: disputed-accepted — the census is restored, which I confirmed with `cookr roles check`. "The four skills" is the returned roles-four-skills.
- L3.22: disputed-accepted — `type: principle` as a requirement is the returned pf-type-field, and "core idea" is replaced prior wording. The how-to still sets the type as a step.
- L3.23: disputed-accepted — PEP 1, Astro and `const` have no claim in research.json, and the other two rules were returned. The MUST rests on skills-frontmatter-required and json-schema-required.
- L3.24: disputed-accepted — routing replaces pf-title-heading and owner-list.md is empty, so "kept as written for the owner" would contradict the routing.
- L3.25: disputed-accepted — MD041 and markdownlint custom rules have no claim. The MD025 half is kept (markdownlint-md025-front-matter-title).
- L3.26: disputed-accepted — routing replaces pf-statement and owner-list.md is empty.
- L3.27: disputed-accepted — NN/g's inverted pyramid, Google's opening-sentence weight, PEP 1 and paragraph length have no claim. ms-lead-with-most-important and the SHOULD are kept.
- L3.28: disputed-accepted — Microsoft's first screen and Google's opening sentence have no claim. Lost in the Middle, IFScale and nng-first-lines-more-gazes are kept.
- L3.29: disputed-accepted — second-check.md has no IFScale entry. Its only correction is claude-code-important-wont-fix.
- L3.30: disputed-accepted — Nygard on bullets has no claim. The rest is kept.
- L3.31: disputed-accepted — "gives the why" is now present (diataxis-explanation-deepens). No adr claim says motivation is "one of the hardest things to track".
- L3.32: disputed-accepted — second-check.md confirms adr-one-or-two-pages and records no partial confirmation of a Nygard claim.
- L3.33: fixed — the rationale now says the Cursor-style page says "to add rules only when the agent makes the same mistake repeatedly".
- L3.34: disputed-accepted — second-check.md records no partial confirmation of a skill-authoring claim.
- L3.35: disputed-accepted — routing makes the cap the `principle-body-line-cap` slot. ~50 stands as the team's setting in `## Slots`, and owner-list.md is empty.
- L3.36: disputed-accepted — the slot makes the cap the team's setting, not an owner question.
- L3.37: disputed-accepted — "kept for the owner" contradicts the routing. Keep a Changelog's three practices and MD043 are kept, and the final heading is prior wording.
- L3.38: disputed-accepted — "reads the text whatever its headings" is now present (context-eng-formatting-less-important). OpenAI's CI, AGENTS.md headings, custom rules and Vale `script` have no claim.
- L3.39: disputed-accepted — the only second-check correction is the refutation of claude-code-important-wont-fix, and the rationale states it.
- L3.40: disputed-accepted — evaluator-optimizer and the Agent Skills spec have no claim, and roles-four-skills was returned. Progressive disclosure and separate files are kept.
- L3.41: disputed-accepted — "fairly short" is now present (ms-list-length). Cursor's composable rules have no claim.
- L3.42: disputed-accepted — routing returns three of the rules and replaces roles-principle-skill-names, and owner-list.md is empty.
- L3.43: disputed-accepted — the sentence would be false for roles-principle-skill-names (skills-consistent-naming), and the other rules were returned.
- L3.44: disputed-accepted — not a research source, and R1.6 asked for its removal.
- L3.45: disputed-accepted — not a research source (R1.6).
- L3.46: disputed-accepted — MD041, MD013 and Custom Rules are not research sources (R1.6). MD025 and MD043 are kept.
- L3.47: disputed-accepted — the research cites Vale's Styles page, which is kept, and the metric, occurrence and script pages are not sources (R1.6).
- L3.48: disputed-accepted — `const` is not a research source. The type check rests on json-schema-enum.
- L3.49: disputed-accepted — Astro is not a research source (R1.6).
- L3.50: disputed-accepted — Building effective agents is not a research source (R1.6).
- L3.51: disputed-accepted — GitHub Copilot's page is not a research source (R1.6).
- L3.52: disputed-accepted — Google's Paragraphs page is not a research source (R1.6).
- L3.53: disputed-accepted — Microsoft's Scannable content page is not a research source (R1.6).
- L3.54: disputed-accepted — the old claim ids are not in research.json. The MUST and every required field are kept from skills-frontmatter-required and json-schema-required.
- L3.55: fixed — pf-bullet-list-shape now says "two to seven fairly short items … of one structure".
- L3.56: fixed — pf-only-what-the-agent-lacks now says "it SHOULD NOT copy in common style conventions the agent already knows or anything a linter can check".
- L3.57: disputed-accepted — the single title, with the front-matter title counted, is now in the list and cites markdownlint-md025-front-matter-title. The H1-against-title comparison is replaced prior wording, and the other old claim ids are not in research.json.
- L3.58: disputed-accepted — "reads the text whatever its headings" and "a required structure serves authors and tools" are now present. codex-lint-in-ci and agentsmd-any-headings are not claims.
- L3.59: disputed-accepted — "a builder, a reviewer and their two verifiers" is the returned roles-four-skills, and the old claim ids are not in research.json.
- L3.60: disputed-accepted — the `domain` and `type` findings come from returned rules. The missing-field finding is kept.
- L3.61: disputed-accepted — "core idea" and "one to three sentences" are replaced prior wording, and no claim fixes the length.
- L3.62: fixed — the reviewer line now says "a list outside two to seven fairly short items". Fragments are the `bullet-sentence-form` slot's value, and the line names the setting as routing requires.
- L3.63: disputed-accepted — "no mistake agents make" is the replaced condition. The observed-gap form is what claude-md-add-triggers-include-teammate and skills-identify-gaps support.
- L3.64: fixed — the reviewer line now says "(in this cookbook, ~50 lines)", the team's slot setting.
- L3.65: disputed-accepted — "not last" and the four columns are replaced prior wording that no claim supports. The other three checks are kept.
- L3.66: disputed-accepted — "a named rule that cites no claim" is standard-research-cited, which was returned.
- L3.67: disputed-accepted — each missing piece belongs to a returned rule (roles-vocabulary, standard-research-cited, roles-every-part-roled, roles-four-skills, roles-principle-routing). roles-principle-skill-names fixes no names, per skills-consistent-naming.

## Lint

/lint-artifact v2.0.2 on cookbook/guidelines/cookbook/authoring/principle-formatting (guideline, v1.0.1, id 51a6fb7d-6668-4e64-9bc0-aa5b568092a3): RESULT CLEAN. 70 checks: Pass 63, Warn 7, Fail 0.

- `cookr validate`: all 401 artifacts pass the deterministic checks. The repo-wide citation rows (`prior-rule-kept`, `unknown-claim`) are in other topics, and none names principle-formatting.
- FM-01 to FM-13 and FM-11a: PASS.
- GF-01 to GF-04: PASS. GF-04 is met by the conformance statement in the intro.
- Named rules from guideline-formatting: 45 PASS, 7 WARN.
  - single-h1: the frontmatter title plus the H1 is the recorded exception.
  - keep-rule-lists-short: 33 rule bullets in one list.
  - one-requirement-per-rule.
  - rules-are-verifiable and no-subjective-terms: "fairly short", "just enough".
  - conv-rationale-to-references: inline "since …" reasons in rules.
  - released-versions-immutable and change-history-explains-changes: the version, modified date and history are left for stage 5's `cookr bump`, which is never a finding under criterion 6.
- A WARN is not an error.

lint: clean

verdict: pass

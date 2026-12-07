# Review: principle-formatting

## Findings

none

## Checked

- `how-to-keep-the-rules.md` line 5 (changed) now says to use "no `# Title` H1 and no other level-1 heading anywhere in the body". This matches `pf-single-title` ("nor a second level-1 heading"; markdownlint-md025-single-title, google-unique-h1).
- `how-to-keep-the-rules.md` line 11 (changed) names `cookr roles set`, `cookr roles check` and "the four skills it compiles to". The part is informative, the count matches `guide/introduction/conventions.md` ("It compiles to four skills"), and `cookr roles check` on this folder reports `ok: true`, 33 rules and exactly four skills: builder, build-verifier, reviewer and review-verifier. It describes the tool and does not bring back the returned `roles-four-skills` as a rule.
- `what-a-reviewer-looks-for.md` lines 14, 16 and 19 (changed) only reword. Line 14 pairs with `pf-brevity` and `pf-always-loaded-budget`. Line 16 pairs with `pf-change-history` and the three `pf-history-*` rules. Line 19 pairs with `standard-roled-parts`, `roles-intro-history-unroled`, `standard-named-rules`, `roles-rationale-references-linked` and `roles-principle-skill-names`. None adds a check that has no rule.
- `a-complete-review-must-establish.md` line 18 (changed) adds "four" to "the skills' names". This is consistent with the conventions and the roles check. The check is still the consistent-pattern one (skills-consistent-naming), at its existing strength.
- `rationale.md` change-history bullet (changed): "no source fixes the history's heading, its place last in the file, or its four columns" agrees with research. markdownlint-md043-required-headings quotes only matching "the array of headings", and the Keep a Changelog claims (entry-per-version, date-displayed, latest-first) say nothing about position or columns. No rule fixes either one.
- `rationale.md` roled-parts bullet (changed): "A roled principle compiles to a builder, a reviewer and their two verifiers" is an informative fact, matching conventions.md line 120. It is not a rule.
- `rationale.md` named-rules bullet (changed): the AGREE II and IOM sentence matches research.json `limitations[0]` word for word in substance, and `standard-research-cited` is routed unsupported (routing.md "Leave out"). Its absence from the rules is not a finding.
- No rule in `rules.md` changed this round. No strength changed, no citation was added or dropped, and no `-prior` claim is cited.
- The disputes' factual premises hold. research.json has 27 `sources`, and the only Vale source is docs.vale.sh/topics/styles. The only JSON Schema sources are the object and enum pages, with no `const`. building-effective-agents is not a source, and no `evaluator-optimizer` claim exists.
- renames.json maps `pf-no-copied-conventions` to `pf-only-what-the-agent-lacks`, which matches `artifact.json` `rule_aliases`.

## Rulings

- L3.1: fixed — the review bar (line 15) checks a required heading, an entry per version, a date on each entry and newest-first order, carried by `pf-change-history`, `pf-history-row-per-version`, `pf-history-dated` and `pf-history-newest-first`. "Being last" and "four columns" are answered in the rationale's change-history bullet, which says no source fixes them, and no claim backs them.
- L3.2: fixed — review-bar line 18 now carries the role of every part but the intro and history, the unroled intro and history, the name and keyword, the placement of `rationale` and `references`, and the four skills' names. Citation, `routes`/`hosts/` and skill routes followed rules returned unsupported (`standard-research-cited`, `roles-every-part-roled`, `roles-principle-routing`), so their absence is not a finding.
- L3.3: fixed — `how-to-keep-the-rules.md` line 5 now carries "no other level-1 heading anywhere in the body", alongside `pf-single-title` and build-bar line 4.
- L3.4: fixed — `how-to-keep-the-rules.md` line 11 carries roling every part but the intro and history with `cookr roles set` and confirming the census and the four skills with `cookr roles check`. `standard-roled-parts` and `roles-intro-history-unroled` carry the practice.
- L3.5: disputed-accepted — the sentence's "kept as written for the owner" is a process note that no longer holds, since routing.md replaces `pf-change-history`. The practice is carried by `pf-history-row-per-version` (keepachangelog-entry-per-version), `pf-history-dated` (keepachangelog-date-displayed), `pf-history-newest-first` (keepachangelog-latest-first), `pf-change-history` (markdownlint-md043-required-headings) and the rationale bullet. "Final" heading has no claim, because MD043's quote checks a heading list, not position last.
- L3.6: disputed-accepted — the Vale `script` page is not among research.json's 27 sources, and no claim rests on it. The Vale claims are vale-occurrence, vale-metric and vale-existence, all carried by `pf-format-checks-tool-enforced` and the rationale. A source research does not hold cannot be kept.
- L3.7: disputed-accepted — the JSON Schema `const` page is not among the sources, and no claim cites it. Allowed values rest on json-schema-enum, which is in `pf-format-checks-tool-enforced`. The object page stays in References.
- L3.8: disputed-accepted — "Building effective agents" is not among the sources, and research.json has no evaluator-optimizer claim. `standard-roled-parts` rests on skills-progressive-disclosure, skills-metadata-at-startup and claude-md-skills-load-on-demand. "Effective context engineering" stays in References.
- L3.9: fixed — both halves are carried at the old SHOULD NOT strength: copying in a style convention the agent knows is in `pf-only-what-the-agent-lacks` (claude-code-already-knows), and a linter's job is in `pf-format-checks-tool-enforced` ("copying in no rule a linter checks"; humanlayer-no-linter-job, rules-linter-not-style-guide). renames.json records the merge. The stage-5 lossless judge still has to pin this.
- L3.10: fixed — `standard-roled-parts` keeps "a principle the cookbook adds or rewrites SHOULD give each part but the intro and the change history a role, so each skill … loads only the parts its task needs". The rationale now carries "compiles to a builder, a reviewer and their two verifiers".
- L3.11: fixed — reviewer line 14 carries both the cap (now the `principle-body-line-cap` slot, as routed) and weighing the always-loaded total against the hosts' limits (`pf-always-loaded-budget`).
- L3.12: fixed — reviewer line 16 carries a skipped version, a missing date and oldest-first. "Not last" and the four columns are answered as unsupported in the rationale's change-history bullet.
- L3.13: fixed — reviewer line 18 carries research missing from `research/` (`standard-research-kept`). "A named rule that cites no claim" followed the returned `standard-research-cited`, and the rationale now records why (AGREE II and IOM unfetchable, per research.json limitations).
- L3.14: fixed — reviewer line 19 carries an intro or history carrying a role and `rationale` or `references` placed in a SKILL.md. An unknown role, `routes`/`hosts/` and skill routes followed returned rules (`roles-vocabulary`, `roles-every-part-roled`, `roles-principle-routing`).

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/principle-formatting`, with cookr run through the adtoolkit worktree venv as instructed: Pass 33, Warn 0, Fail 0. RESULT: CLEAN.
- `cookr compile` produced a 288-line doc in the scratchpad, which was read and then deleted. `cookr validate` printed "Validation passed", with no notice for this artifact.
- FM-01 to FM-13 passed: the frontmatter, UUID, index entry, type, semver, required fields, license, copyright, dates, summary, H1 matching the title, UUID links, a Change History with two rows, and no placeholders. The second "## Change History" sits inside the Examples code fence.
- GF-01 to GF-04 passed: the summary after the H1, structured rule bullets, RFC 2119 keywords, and the conformance statement.
- The guideline-formatting named rules passed: single H1, heading levels, conformance and scope statements, roled parts, two declared slots both named by rules, informative parts marked, unique kebab rule names, every rule citing claims, `research/` present, and a change history dated per version, newest first.
- `cookr roles check`: ok, 33 rules, four skills, no findings.

lint: clean

verdict: pass

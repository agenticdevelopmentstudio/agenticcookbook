# Review: principle-formatting

## Findings

- `rules.md`: the R1.2(b) change left two rules that both forbid copying style conventions into a principle's text. They require the same practice, and both are SHOULD.
  - `pf-only-what-the-agent-lacks` keeps "its bullets SHOULD NOT copy in a common style convention the agent already knows".
  - `pf-format-checks-tool-enforced` gained "copying in no style guide or rule a linter checks". It also gained the `rules-linter-not-style-guide` citation, whose quote is "Use a linter instead. Agent already knows common style conventions." So both rules now rest on the same reason, the agent already knowing common style conventions.
  - The repeat also appears in `what-a-reviewer-looks-for.md`. Line 12 has "copied style conventions" and line 17 has "a style guide or a linter's job copied into the text". The paired lines in `a-complete-review-must-establish.md` (line 11, "whether it copies a style convention the agent knows") and `a-build-must-establish.md` carry the same split.
  - **Fix:** state the style-convention prohibition in one rule, at SHOULD. Keep it in `pf-only-what-the-agent-lacks`, which cites `claude-code-already-knows`. Drop "style guide or" from `pf-format-checks-tool-enforced`, so that it reads "copying in no rule a linter checks", and keep `rules-linter-not-style-guide` there to back using a linter. In `what-a-reviewer-looks-for.md` line 17, write "a linter's job copied into the text" in place of "a style guide or a linter's job copied into the text".

## Checked

- R1.1: `how-to-keep-the-rules.md` bullet 2 now gives the principle one front-matter `title` with no `# Title` H1, and leaves MD025 at its default. That matches `markdownlint-md025-front-matter-title`, which says an H1 after a front-matter title is reported. The advice to change the option is gone.
- R1.1: `rationale.md` now records Q12 as a ruling, in `pf-single-title` and in `pf-summary-what-and-when`. That matches area-plan line 118.
- R1.2(a): `pf-bullet-list-shape` no longer says "of one structure" and no longer cites `ms-list-consistent-structure` or `google-list-parallel`. Its build, reviewer and complete-review lines were cut to match. `pf-bullet-sentence-form` alone carries one structure, and the rationale credits the two claims to it.
- R1.2(b): `pf-only-what-the-agent-lacks` no longer holds the tool clauses. `context-eng-formatting-less-important`, `rules-linter-not-style-guide` and `humanlayer-no-linter-job` back `pf-format-checks-tool-enforced`. `renames.json` maps `pf-text-holds-untooled-guidance` to `pf-format-checks-tool-enforced`.
- R1.2(c): `standard-one-source-per-topic` is limited to one folder per topic, and its build line was cut to match. Linking is left to `standard-link-detail-not-copy`, which still cites `rules-reference-not-copy` and `wtd-pointers-not-copies`.
- R1.3: `standard-roled-parts` and its build line now say "each part but the intro and the change history". This agrees with `roles-intro-history-unroled` and with the how-to.
- After the moves, every claim that left a rule is still cited by another rule, so no supported claim was left without a rule.
- The changed rules are all SHOULD, and none cites a refuted claim or a `-prior` claim.
- The new clause in `pf-format-checks-tool-enforced` says the model reads the text whatever its headings or exact formatting. It follows from `context-eng-formatting-less-important`, at SHOULD.
- `cookr roles check` returns ok, with 33 rules and no findings.

## Rulings

- R1.1: fixed. The how-to and the rationale now treat Q12 as ruled, give a principle one front-matter title, and keep MD025 at its default. The changes to conventions.md and cookr's compile were routed by the orchestrator.
- R1.2: fixed. Pairs (a), (b) and (c) are each now stated in one rule, along with their build and reviewer lines, and the merged name is mapped in renames.json. The style-convention overlap left after (b) is raised above as a new finding.
- R1.3: fixed. `standard-roled-parts` and its build line now exclude the intro and the change history.

## Lint

/lint-artifact on `principle-formatting` (adc.guideline.cookbook.authoring.principle-formatting): 0 errors, 0 warnings.
- cookr compile: 1 of 1 compiled.
- `cookr validate --research` passed.
- The repo-wide `cookr validate` fails, but only on `rule-cites-nothing` errors in other artifacts. None of them is in `principle-formatting`.
- Frontmatter, index entry, structure, parts and Change History all check out, and no placeholder text was found.
- The linter only spot-checked the `guideline-formatting` named rules; it did not run them one by one.

lint: clean

verdict: fail

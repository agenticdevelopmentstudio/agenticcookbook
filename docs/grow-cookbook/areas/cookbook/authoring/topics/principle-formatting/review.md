# Review: principle-formatting

## Findings

none

## Checked

- `rules.md` `pf-format-checks-tool-enforced` now reads "copying in no rule a linter checks", with "style guide or" gone, as R2.1 asked. It still cites `rules-linter-not-style-guide` ("Use a linter instead. ...") to back using a linter, and `humanlayer-no-linter-job` ("Never send an LLM to do a linter's job."). The rule stays SHOULD.
- `rules.md` `pf-only-what-the-agent-lacks` is now the only rule that forbids copying in a style convention the agent already knows. It is SHOULD NOT and cites `claude-code-already-knows`, whose quote supports it.
- `what-a-reviewer-looks-for.md` line 17 now reads "a linter's job copied into the text", as R2.1 asked. Line 12 ("copied style conventions") is the single reviewer line for `pf-only-what-the-agent-lacks`.
- `a-complete-review-must-establish.md` line 11 (style conventions) and line 16 (a linter's job), and `a-build-must-establish.md` lines 12 and 20, now each pair with exactly one rule. No style-convention wording is left under `pf-format-checks-tool-enforced`.
- `rationale.md`, `pf-format-checks-tool-enforced` entry (changed this round): "the Cursor-style rules page sends that work to a linter rather than into the rules" agrees with the `rules-linter-not-style-guide` quote. It no longer repeats the agent-already-knows reason, which belongs to `pf-only-what-the-agent-lacks`.
- The diff changes nothing else. No rule's strength changed, no citation was added or dropped, and no `-prior` claim is cited.
- `how-to-keep-the-rules.md` line 8 is unchanged and consistent with both rules.

## Rulings

- R2.1: fixed — the style-convention prohibition now lives only in `pf-only-what-the-agent-lacks` at SHOULD. `pf-format-checks-tool-enforced` keeps only "no rule a linter checks", with `rules-linter-not-style-guide` backing the linter. `what-a-reviewer-looks-for.md` line 17 reads "a linter's job copied into the text".

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/principle-formatting`, with cookr run through the adtoolkit worktree venv as instructed: CLEAN, with 0 FAIL and 0 WARN.
- `cookr compile` succeeded (1 of 1).
- `cookr validate` printed "All 401 artifacts passed deterministic checks". The index, compiled-docs and guideline-rules sections were all ok.
- FM-01 to FM-13 passed: the frontmatter fields, the H1 matching the title, the index path, the links, a Change History table as the last section, and no placeholders.
- GF-01 to GF-04 passed: the summary after the H1, named RFC 2119 rule bullets, the conformance and scope statements, and the rules section.
- The heading layout passed. The second "## Change History" sits inside the Examples part as a sample, so it is not a real section.

lint: clean

verdict: pass

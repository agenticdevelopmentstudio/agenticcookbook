# Review: file-naming

## Findings

none

## Checked

- Scope: `diff-2.md` changes six text parts (`intro.md`, `rules.md`, `what-a-reviewer-looks-for.md`, `a-complete-review-must-establish.md`, `a-build-must-establish.md`, `rationale.md`); in `artifact.json` only the `synced` hash changed. There is no `disputes.md`.
- `intro.md`: the order of names now agrees with `should-follow-language-file-conventions`, with `project-guide-beats-pep8` and with step 2 of `naming-a-new-file-or-directory.md`.
- `should-make-case-only-renames-through-git`: still SHOULD, with its four citations unchanged. The commands given as examples are what `git-mv-records-case-rename` (with the text the second check found on its page), `two-step-directory-case-rename` and `vercel-temporary-name-rename` describe.
- `a-build-must-establish.md`: three lines dropped "new" (`should-follow-language-file-conventions`, `should-name-files-for-their-contents`, `should-keep-one-file-name-style`). They now cover every file, as the rules and the review bar do, and each keeps "or the reason is recorded".
- `should-name-files-for-their-contents` and `should-check-import-case-automatically`: rule, look-for line and both bars now test the same thing.
- `rationale.md`, **Existing names**: agrees with `google-docs-match-existing-directory`, `wordpress-match-existing-names` and `google-js-new-files-use-guide`, including the limit in the last one's trust basis.
- `rationale.md`, **Renames that change only case**: the new reason to depart, a file Git does not track, follows from Git having no recorded name for it and contradicts no claim.
- `guidelines roles check`: ok, 15 rules, no findings.

## Rulings

- R1.1: fixed — the intro now says "unless the project's own style guide replaces that" and names the slot `file-name-style`.
- R1.2: fixed — the rule asks only that Git records the rename and gives the commands after "such as"; the rationale says the same, and the three lines match the rule.
- R1.3: fixed — both bars now say "and has no empty word such as `Util`", and the look-for line catches a check "that the project's tools offer and that is not on".
- R1.4: fixed — the limit is credited to Google's and WordPress's documentation guides, and the JavaScript guide is given as pulling the other way, about code style in general.

## Lint

`cookbook-project guidelines lint cookbook/guidelines/implementing/language/file-naming`: `adc.guideline.implementing.language.file-naming: no formatting problem`, exit 0, no errors and no warnings.

lint: clean

verdict: pass

# Review: principle-formatting

## Findings

none

## Checked

- diff-3.md shows two changed lines, the `intro.md` first paragraph and the `rationale.md` item for `pf-format-checks-tool-enforced`, `exceptionless-rules-enforced-outside-text`. The source files carry the same text as draft.md.
- `rationale.md`: the item now says Claude Code "says adding emphasis probably won't fix a line the model keeps ignoring". That holds to the source quote behind `claude-code-important-wont-fix`, and it agrees with the item's closing sentence that the second check refuted the emphasis claim in part. No other sentence in the guideline says emphasis "will not" fix a line. `what-a-reviewer-looks-for.md` mentions emphasis only as something a reviewer flags.
- `intro.md`: "says why it holds" matches `pf-state-why`, which asks the principle as a whole to say why it holds, not each bullet.
- `intro.md`: "when it loads on every task, it is sized against everything an agent always loads" matches the scope of `pf-always-loaded-budget`, "Principles that load on every task".
- `intro.md`: "a roled principle's parts carry roles" matches `roles-principle-may-be-roled`, which is a MAY, and `standard-roled-parts`. It no longer states roles as universal.
- `intro.md`: "follows with specific bullets" is the wording R2.2's fix asked for. Rule 3 bars asking to reverse it, and the changed paragraph has no other unconditional statement of a conditional rule. That keeps it consistent with `no-conflicting-instructions`.
- `rules.md`: `exceptionless-rules-enforced-outside-text` stays at SHOULD while citing the refuted-in-part `claude-code-important-wont-fix`, so the strength rule holds.

## Rulings

- R2.1: fixed — `rationale.md` now says "adding emphasis probably won't fix a line the model keeps ignoring", which follows `claude-code-important-wont-fix` at the source's hedge and agrees with the item's closing sentence.
- R2.2: fixed — `intro.md` now says "follows with specific bullets, says why it holds", "when it loads on every task, it is sized against…", and "a roled principle's parts carry roles", each as the finding asked. Every listed instance is resolved.

## Lint

/lint-artifact on cookbook/guidelines/cookbook/authoring/principle-formatting (guideline, v1.0.1, id 51a6fb7d-6668-4e64-9bc0-aa5b568092a3): Pass 20 | Warn 1 | Fail 0.

- `cookr validate`: all 401 artifacts pass the frontmatter and link checks, there is no index drift, and every source folder compiles.
- FM-01 to FM-13 and FM-11a: PASS.
- GF-01 summary statement follows the H1: PASS.
- GF-02 structured guidance: PASS.
- GF-03 RFC 2119 keywords used, 47 times: PASS.
- GF-04 WARN: there is no `## Compliance` section. The intro paragraph states conformance instead, and a WARN is not an error.
- RESULT: CLEAN.

lint: clean

verdict: pass

# Review: guideline-formatting

## Findings

- `how-to-keep-the-rules.md`, "Give the title once, then the summary" (the two sentences added this round): they get wrong where this cookbook's H1 comes from. Both instances:
  (1) "The source folder then keeps `single-h1`". In this cookbook the H1 is in the source. Its intro part is the H1 plus the statement: cookr's `artifact.py` documents `intro.md` as "the body before its first `## ` heading (H1 + statement)". This guideline's own `intro.md` has `# Guideline Formatting` on line 2, next to the meta `title: "Guideline Formatting"` in `artifact.json`. 284 of the 296 guideline `intro.md` parts start with an H1. So the source folder holds two titles by single-h1's own count, just as the doc form does.
  (2) "the compiler writes that H1". `cookr compile` (`compose_document`) copies the intro part as written. It adds no H1: the H1 at line 66 of the compiled doc is the one in `intro.md`.
  So the method is still not what this cookbook does. An author who followed "write no H1 of your own in any part file" would get a compiled doc with no H1, and FM-11 checks that H1. Fix: state, as informative text, that in this cookbook the intro part carries an H1 that matches the meta `title` (the source format puts it there and FM-11 checks it). Say that neither the source folder nor the compiled doc keeps `single-h1`, this guideline included, and give that as the stated reason the SHOULD is not kept. Then either describe the method as one for a guideline outside this tooling, or drop the claim that following it keeps the rule here. Leave `single-h1` as written.

## Checked

- The diff this round touches one bullet of `how-to-keep-the-rules.md` and nothing else. No rule, slot, citation or frontmatter changed.
- The added text uses no requirement keyword and stays inside the part's informative label.
- `single-h1` still follows its claims (google-single-h1, mdl-md025-single-title, mdl-md025-front-matter-title, mdl-md041-first-line-heading) at SHOULD, and is left as written, as R2.1 asked.
- `cookr roles check` on the folder: ok.
- The claim that `/lint-artifact` FM-11 requires the first `# ` heading to match the `title` is right (lint-artifact SKILL.md, FM-11).
- The compiled doc has `title: "Guideline Formatting"` (line 3) and `# Guideline Formatting` (line 66), as the new text says.

## Rulings

- R2.1: open. The author took the second fix R2.1 offered: say plainly that the doc form does not keep single-h1, and why. The why given is wrong, though. The H1 is authored in the intro part of the source, not written by the compiler, so the source folder does not keep single-h1 either. The how-to's method ("write no H1 of your own in any part file") still is not a way to keep the rule in this cookbook, and it conflicts with FM-11. See the finding above.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/guideline-formatting` (guideline v1.0.1, id 99eb40d3-98a6-4213-9fee-f8a62694dba4, compiled into the scratchpad): CLEAN, 0 FAIL and 0 WARN.
- FM-01 to FM-10: PASS
- FM-11, the H1 matches `title`: PASS
- FM-11a, `cookr validate` links and index: PASS
- FM-12, Change History has 2 rows: PASS
- FM-13: PASS
- GF-01 to GF-04: PASS
- gf-frontmatter-complete, gf-roled-parts, informative-part-says-so, references-marked and gf-research-folder: PASS
- Repo-wide `cookr validate` flags 83 `prior-rule-kept` items, none of them in this artifact.

lint: clean

verdict: fail

# Review: decision-records

## Findings

none

## Checked

- `intro.md` scope paragraph: it now gives the guideline a decision record's links to the decisions it supersedes, to the issues that carry it out and to the code review that checks changes against it. That matches `decision-links-to-its-work` in `rules.md` (claims aws-code-review-links-adr, madr-links-to-issue-systems, github-docs-link-pr-to-issue, jira-link-work-items and others), and general linking stays with project-record-linking.
- `rationale.md` paragraph 1, Fowler: "keeps a record short, typically a single page" matches `fowler-brevity-single-page` ("typically a single page") and is consistent with `fowler-short-couple-of-pages`.
- `rationale.md` paragraph 1, keeping superseded records: the "strongest consensus" ranking is gone. The new sentence "The exception is Zimmermann, who allows outdated records to be marked superseded or even deleted from the log" matches `zimmermann-supersede-or-delete` ("mark certain ADRs as outdated and superseded by other ones (or even delete them from your log)") and research.md's "Zimmermann's aside is the exception".
- `writing-a-decision-record.md` step 2: the Y-statement leanness claim is now attributed to its author, Zimmermann. That matches `y-statements-leaner` (quoted from Zimmermann) and research.md's "Their author argues they are leaner".
- `references.md`: the Microsoft title "Maintain an architecture decision record (ADR)", the Zimmermann 2023 title "How to create Architectural Decision Records (ADRs) — and how not to" and the retitled Zimmermann 2026 entry "Ten Common Mistakes in Architectural Decision Records (ADRs)" each match a citation title in research.json exactly. The URLs are unchanged.
- diff-2.md: the two lossless notes (Microsoft and Zimmermann 2023 references) are retitles of the same URLs, not lost content.
- No other text changed this round, and no new factual error against a cited claim was found in the changed text.

## Rulings

- R1.1: fixed — the intro scope sentence now claims the links to the issues and the code review that `decision-links-to-its-work` requires, and leaves general record linking to project-record-linking.
- R1.2: fixed — all three instances are corrected as asked: the "strongest consensus" phrase is removed and Zimmermann's deletion aside is named as the exception, Fowler now reads "short, typically a single page", and the Y-statement leanness is attributed to its author, Zimmermann.
- R1.3: fixed — the Microsoft and Zimmermann 2023 references now use the research.json citation titles.

## Lint

/lint-artifact on cookbook/guidelines/planning/project-management/decision-records (cookr run as instructed): RESULT CLEAN, 0 errors, 2 WARN. The artifact compiled (1 of 1), and `cookr validate` passed with nothing reported for this artifact. FM-01 to FM-13 and GF-01 to GF-03 PASS. The warnings: GF-04, no `## Compliance` section (advisory), and the linter did not confirm that each reference entry is marked normative or informative.
lint: clean

verdict: pass

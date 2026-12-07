# Review: issue-tracking

## Findings

none

## Checked

- `slots.md` declares `info-request-wait` (a duration) and `severe-issue-review-point` (a point in the release cycle, or a duration from filing). Each item says what the value is and the values it takes.
- `close-unanswered-info-requests` now requires the team's `info-request-wait`, and `escalate-unresolved-after-time-limit` requires the team's `severe-issue-review-point`. Neither rule fixes a value. Their strengths are unchanged (MAY and SHOULD) and their citations are unchanged.
- The build-bar lines, how-to step 7, the review-bar bullet and the reviewer bullet now name the new slots. No "agreed point", "the project's wait" or "a wait the project sets" wording remains in any part.
- The rationale's new clause says the waits differ (none stated, 20 days, three months). That matches the quote and the `trust.basis` of claim `close-unanswered-info-requests` (Mozilla, Kubernetes, GCC).
- `every-issue-has-one-owner` is renamed `every-defect-has-one-owner`, and `communicate-resolution-to-stakeholders` is renamed `tell-reporter-the-resolution`. Both renames appear in `renames.json` and in `artifact.json` `rule_aliases`, and the build-bar lines carry the new names. No other cookbook guideline references either old name.
- `cookr roles check` is ok, with 33 rules and no findings.
- No change touches the frontmatter `summary`, and it still describes the text ("one owner per defect" fits the renamed rule).

## Rulings

- R1.1: fixed — both values are now declared slots (`info-request-wait`, `severe-issue-review-point`) named by their rules, and the build bar, how-to step 7, review bar and reviewer bullets use them.
- R1.2: fixed — the rules are renamed `every-defect-has-one-owner` and `tell-reporter-the-resolution` to match their text. Both renames are in renames.json and rule_aliases, and the build-bar lines match.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/issue-tracking`, with cookr run as instructed. `cookr compile` and `cookr validate` pass ("Validation passed.").

- FM-01 to FM-13 PASS (including FM-11a: all five `related` UUIDs and the in-text `cookbook:` links resolve).
- GF-01 to GF-04 PASS, and the other type-specific checks (`gf-frontmatter-complete`, `single-h1`) pass too.
- Summary: Pass 24, Warn 0, Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass

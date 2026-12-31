# swift: integrate

integrated: 2026-12-30

- lossless against `base.txt`: exit 0 (18 reworded, 24 revised, 13 follows and 5 dropped entries judged, 6 replaced).
- Review: 3 rounds, passed at round 3, lint clean.
- `owner_list.py` reports `should-use-appkit-and-uikit` as `dropped`: the owner's decision (area plan, Owner question 8), not a defect. Its one home is `prefer-explicit-apple-apis`.

## For the owner

- **should-declare-own-conformance-in-one-of-two-places** (`owner-decides`): Should a type's own conformance to a protocol be declared in an extension of its own, or on the type's declaration with MARK comments? For an extension: `conformance-extension-preferred` (Kodeco), `conformance-extension-cleaner-unless-overridden` (LinkedIn). For the declaration: `conformance-extension-obscures` (Mozilla), `swiftlint-no-grouping-extension` (SwiftLint, off by default). The rule stands at SHOULD naming both until the owner answers.
  - **Answered 2026-12-31:** the cookbook keeps the rule as it stands, at SHOULD and naming both places. The owner's own choice, an extension of its own, is their policy and no cookbook rule.

## Log

- Bumped 1.1.1 to 2.0.0, linted clean and approved 2026-12-30, although `team_return.py` had already failed: the commands ran in one batch.
- `cookbook-project check` fails on one thing, the sibling `file-naming`'s `research.md`, whose folder holds only `research/` until its stage 3. `reindex` scaffolded frontmatter into that file and counted it in `cookbook/guidelines/INDEX.md`; both were reverted. `reindex` and the full check run again once `file-naming` is a guideline.
- `team_return.py` first exited 1: `worklist.json` had no `implementing/language` batch, which stage 1 of this area should have added as `testing/test-quality`'s did. The batch was added with the plan's two topics (`stage_status.py` output unchanged, approval still `current`), and it then wrote `team-return.md` with nothing returned.
- With `file-naming` integrated, `reindex` ran and `cookbook-project check` exits 0.

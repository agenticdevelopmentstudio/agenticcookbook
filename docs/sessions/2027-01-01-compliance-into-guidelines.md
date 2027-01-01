# Session: compliance becomes part of the guidelines

- **Date:** 2027-01-01
- **Session:** `cfa177e4-8846-4112-891a-fb822a55b990`
- **Branch:** `quickfix-compliance-guidelines`, `quickfix-delete-compliance-checks`, `docs-update-ingrown`

The owner asked what the separate compliance checks were for and how they differed from the guidelines, then
ruled: "It should just be part of the guideline." This session did that here and in every cookbook that cited the
checks, and deleted the checks. It is finished. It carries on from
[the README and tbd/workflows session](2026-12-30-readme-install-and-what-tbd-references-and-guide.md).

## Decisions

- **A Compliance row cites a guideline's own rule**, `<rule-name> ([<rdid>](cookbook:<uuid>))`, or the guideline
  alone when no single rule fits. A second list of the same rules only drifts from the first. Statuses were kept;
  where two checks became one rule, the lower status stands.
- **No redirect.** The owner chose simple batches: put the rules in the guidelines, leave the old checks in place,
  convert each repo, and delete the checks last. So no reader ever met a dead link.
- **Frozen `versions/` folders were not touched.** They still cite the old checks, as they did when released, and
  `cookbook-project check` does not fail on them.
- **Each converted recipe took a patch version**, which keeps its code confirmations.
- **Submodule pointers stayed where each repo had them**, so each change was docs only.
- **adtoolkit still reads a check catalog in one place**, the upgrade of a cookbook old enough to hold its own.

## What landed

- Here: PR #118 (30 rules added to 17 guidelines and principles, 40 recipes and ingredients converted) and PR #119
  (`tbd/compliance/` and its 142 index entries deleted).
- adtoolkit: PR #464 (the tools read guideline citations) and PR #473 (they stop reading the checks).
- The cookbooks: adhsdk (#157 to #162, #165), adhbackend #230, adhubwebsite #159, temporaltoolkit #14,
  adhintegrations #24, whatsnowwebsite, adhfeatures #11, agenticdaemon #23 and resstapp #39.
- `myagenticteams/teams` #11: the recipe author reads the `template-conformance` guideline in place of
  `recipe-formatting.md`.

## Findings

- **Search for the thing, not its usual label.** Three adhsdk recipes arrived from another session after adhsdk
  was converted. Running each repo's check against a copy of this cookbook without the checks found them; a
  search by the 142 check UUIDs then named them.
- **`git merge --ff-only` has a 60-second limit in `proj`.** On a loaded machine it was killed partway through
  resstapp's 1,452 files and left the main checkout half written. The fix: prove every changed file is identical
  to the branch's, restore, and run the same `proj wt merge` again.
- The check-to-rule map is in git history: `git show 8ab19dd3:tbd/compliance/guideline-map.json`.

## Open threads

- The installed `cookbook-project` is older than these changes. adtoolkit's `./install` brings them in, and
  `cookbook update` then brings this version into the store.
- adcookbookwebsite publishes its own old copy of the cookbook, compliance pages included. It links nothing here,
  so nothing broke; the pages go when that copy is next synced.

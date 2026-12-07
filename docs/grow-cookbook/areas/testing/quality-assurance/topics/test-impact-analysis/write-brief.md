# Write brief: test-impact-analysis

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /private/tmp/claude-501/s/274344585119/scratchpad/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (160 characters or fewer), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- fail-closed-when-unsure: supported (claims: azure-tia-safe-fallback, azure-tia-unknown-file-type-runs-all, turborepo-shallow-checkout-all-changed, gha-diff-timeout-always-runs, gitlab-changes-true-without-push, develocity-unreachable-runs-all, bazel-diff-fallback-logged, rts-safe-selects-all-affected)
- each-selection-justified-by-diff: contradicted (claims: each-selection-justified-by-diff-prior, develocity-records-selection-reason, nx-explain-why-affected, target-determinator-verbose-explains, azure-tia-reports-selection)
- every-changed-path-accounted-for: contradicted (claims: every-changed-path-accounted-for-prior, azure-tia-unknown-file-type-runs-all, bazel-diff-changed-list-correctness-contract, hammant-resource-files-unmapped)
- fail-closed-is-stated: contradicted (claims: fail-closed-is-stated-prior, bazel-diff-fallback-logged, develocity-records-selection-reason)
- reasoning-cites-diff-contents: contradicted (claims: reasoning-cites-diff-contents-prior, aws-tia-examines-code-differences, mill-folder-based-selection-not-enough, bazel-diff-content-hashes)
- shared-inputs-select-everything: supported (claims: nx-lockfile-affects-every-task, pants-lockfile-change-all-users, bazel-diff-hashes-all-inputs, gradle-unmodeled-inputs-need-rerun, hammant-resource-files-unmapped)
- select-by-dependency-graph-not-paths-alone: supported (claims: tap-affected-targets-reverse-dependencies, meta-build-deps-select-all-possibly-impacted, bazel-rdeps-operator, bazel-tests-operator, target-determinator-changed-targets, pants-changed-dependents, nx-selects-by-task-inputs, nx-dependson-not-affected, turborepo-affected-package-level, gha-paths-filter-any-match-runs, android-test-mapping-directory-rules, mill-folder-based-selection-not-enough, mill-module-graph-granularity, hammant-coverage-builds-the-map, single-language-rts-unsafe, rtslinux-ekstazi-misses-dependencies, meta-build-deps-overselect)
- diff-against-a-known-good-base: supported (claims: nx-base-latest-successful-commit, pants-merge-base-for-presubmit, gitlab-compare-to-ref, target-determinator-changed-targets)
- select-from-every-changed-file: supported (claims: bazel-diff-changed-list-correctness-contract, gha-diff-timeout-always-runs)
- decide-change-by-content: supported (claims: bazel-diff-content-hashes, bazel-diff-hashes-all-inputs)
- always-select-new-changed-and-failing-tests: slot (claims: always-select-new-changed-and-failing-tests-prior, azure-tia-robust-selection, develocity-pts-always-chooses)
- run-the-full-suite-periodically: supported (claims: azure-tia-periodic-full-run, develocity-remaining-tests-mode, develocity-pts-trades-comprehensiveness, launchable-full-suite-later-in-pipeline, launchable-full-suite-nightly, aws-full-suite-runs-asynchronously, meta-stabilization-runs-all-tests, apple-test-plans-subset-and-full, hammant-nightly-all-tests)
- batch-affected-runs: supported (claims: tap-milestones-batch-commits, tap-all-affected-infeasible-per-change)
- map-a-separate-postsubmit-group: supported (claims: android-test-mapping-presubmit-postsubmit, leong-presubmit-and-postsubmit-stages)
- validate-selection-against-full-runs: supported (claims: azure-tia-validate-against-all-tests, launchable-observation-mode, develocity-simulator-compares-actual-results, meta-learning-test-runs)
- retrain-a-learned-selector: slot (claims: retrain-a-learned-selector-prior, meta-retrain-weekly, meta-blog-retrain-regularly, develocity-model-updated-each-scan, launchable-model-inputs, hammant-update-the-map)
- record-why-each-test-was-selected: supported (claims: develocity-records-selection-reason, nx-explain-why-affected, target-determinator-verbose-explains, azure-tia-reports-selection)
- log-each-fallback: supported (claims: bazel-diff-fallback-logged, develocity-records-selection-reason)
- measure-selection-recall-and-savings: supported (claims: meta-predictive-selection-results, meta-learning-test-runs, develocity-simulator-compares-actual-results, launchable-observation-mode, tap-affected-tests-rarely-fail, ekstazi-time-savings, rtslinux-ekstazi-misses-dependencies, leong-selection-remains-open)
- path-skipped-required-checks-resolve: supported (claims: gha-skipped-required-check-pending, gha-paths-filter-any-match-runs)
- optimize-execution-before-predictive-selection: new (claims: aws-optimize-before-predictive-selection)
- keep-security-tests-out-of-predictive-exclusion: new (claims: aws-no-predictive-exclusion-of-security-tests)

Second-check corrections, refuted (criteria 3 applies to these claims):
none

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

- **each-selection-justified-by-diff** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Develocity's Build Scan records which tests were selected and which were not, with the reason for each. (Develocity documentation (docs.develocity.ai); claim `develocity-records-selection-reason`)
  - from: Nx's --explain flag shows why each task is affected and can write the reasons as JSON. (Nx (nx.dev); claim `nx-explain-why-affected`)
  - from: target-determinator offers a verbose mode that explains why each target is selected to run. (GitHub (bazel-contrib); claim `target-determinator-verbose-explains`)
  - from: Microsoft's Test Impact Analysis is integrated into test reporting at summary and detail level, and a developer can use that reporting to validate the selection manually. (Microsoft Learn; claim `azure-tia-reports-selection`)
- **every-changed-path-accounted-for** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: When Microsoft's Test Impact Analysis sees an unknown file type in a commit, it runs all tests, which Microsoft calls good from a safety perspective. (Microsoft Learn; claim `azure-tia-unknown-file-type-runs-all`)
  - from: When bazel-diff is given a list of modified files, the list must be a superset of what actually changed, because a changed file left off it has its impacted targets missed. (GitHub (Tinder); claim `bazel-diff-changed-list-correctness-contract`)
  - from: A practitioner's account: a test impact tool cannot determine which tests depend on a resource file, and can only rerun all tests or those the user names. (martinfowler.com; claim `hammant-resource-files-unmapped`)
- **fail-closed-is-stated** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: When bazel-diff cannot derive impacted targets incrementally it falls back to a full generation, which costs speed but never correctness, and its log says which path each run took. (GitHub (Tinder); claim `bazel-diff-fallback-logged`)
  - from: Develocity's Build Scan records which tests were selected and which were not, with the reason for each. (Develocity documentation (docs.develocity.ai); claim `develocity-records-selection-reason`)
- **reasoning-cites-diff-contents** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Test impact analysis decides which tests a change most likely affects by examining the differences in the codebase, and runs only that subset. (Amazon Web Services (AWS Well-Architected DevOps Guidance); claim `aws-tia-examines-code-differences`)
  - from: A build-tool author's account: selecting tests by the folders a change touches is not enough, because a change can pass its own tests yet break downstream modules that depend on it, which is found only after merging. (Mill build tool blog (mill-build.org); claim `mill-folder-based-selection-not-enough`)
  - from: bazel-diff decides that a source file changed from a SHA256 hash of its content. (GitHub (Tinder); claim `bazel-diff-content-hashes`)

## Leave out

none

## Slots

- **always-select-new-changed-and-failing-tests** (slot `recent-test-window`): declare `recent-test-window` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Microsoft's Test Impact Analysis selects existing impacted tests together with previously failing tests and newly added tests. (Microsoft Learn; claim `azure-tia-robust-selection`)
  - from: Develocity Predictive Test Selection always chooses tests that are recently new, changed, failed or flaky, without fixing what 'recently' means in the guide. (Develocity documentation (docs.develocity.ai); claim `develocity-pts-always-chooses`)
  - the old value, which returns as the team's setting: "A selection SHOULD always include the tests that were added, changed, failed or flaky within a window the team states and records, whatever the change-based analysis selects."
- **retrain-a-learned-selector** (slot `selector-retraining-cadence`): declare `selector-retraining-cadence` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Meta retrains its selection model on a weekly basis with freshly collected data, asserts the new model meets predefined recall and selection-rate criteria, and only then deploys it. (arXiv (Facebook, Inc.); claim `meta-retrain-weekly`)
  - from: Meta's engineers state that a learned selector can be kept current by regularly retraining it on the test results of recently submitted changes. (Engineering at Meta; claim `meta-blog-retrain-regularly`)
  - from: Develocity trains its predictive model on code changes and test outcomes and updates it with each new Build Scan. (Develocity documentation (docs.develocity.ai); claim `develocity-model-updated-each-scan`)
  - from: Launchable's model is trained on test history, test characteristics, the historical correlation between changed files and failed tests, path similarity and change characteristics, not on a file-to-test map alone. (Launchable Docs (help.launchableinc.com); claim `launchable-model-inputs`)
  - from: A practitioner's account: a coverage-built impact map goes stale, so a team must commit to updating it at some frequency, using its CI. (martinfowler.com; claim `hammant-update-the-map`)
  - the old value, which returns as the team's setting: "A team that selects tests with a learned model SHOULD retrain it, on a cadence the team states and records, on the test results of changes submitted since it was last trained."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `a-build-must-establish.md` (with `what-a-reviewer-looks-for.md` and `selecting-tests-for-a-change.md` step 11): three build-bar lines check less than their rule asks, so the build verifier never checks part of the rule (completeness; behavioral-requirements must-be-independently-testable). Every instance:
    - `keep-security-tests-out-of-predictive-exclusion`: the line ("no security-related test can be excluded by predictive selection") drops the rule's second SHOULD NOT, not relying on predictive selection for a sensitive system critical to the business (claim `aws-no-predictive-exclusion-of-security-tests`). The review-focus part ("predictive selection cannot exclude a security-related test") and how-to step 11 also leave it out, so no part apart from the rule itself carries it. Fix: add the second clause to the build-bar line, for example "…, and predictive selection is not relied on for a sensitive, business-critical system, or the departure is stated". Name it in the review-focus sentence and in step 11 as well.
    - `measure-selection-recall-and-savings`: the line ("the failures still reported and the time or cost saved are measured") leaves out the faulty changes still reported (change recall), which the rule names ("the share of test failures and faulty changes its selection still reports"). Fix: "the share of test failures and of faulty changes still reported, and the time or cost saved, are measured on the team's history".
    - `decide-change-by-content`: the line ("where used, a file's change is decided from a hash of its content") leaves out the rule's second half, a target's change decided from a hash of all its attributes and inputs (claim `bazel-diff-hashes-all-inputs`). Fix: "where used, a source file's change is decided from a hash of its content, and a target's from a hash of all its attributes and inputs, not from names or commit metadata".

## Lossless entries failed before round 2

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "A selection is judged first on safety, selecting every affected test, and then on precision, selecting no unaffected one." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps safety and precision as the two axes but loses the order 'judged first on safety ... then on precision'; no rule or part states that safety comes before precision (fail-closed-when-unsure carries only its consequence for unsure changes).
- "At Meta it marked tests as impacted more often than necessary; at Google only 63K of 5.5 million affected test targets ever failed over 500K changes in a month (Memon et al., ICSE-SEIP 2017)." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps Meta over-selecting and 63K of 5.5 million affected tests failing, but loses the sample 'over 500K changes in a month' (and 'test targets' becomes 'tests'); no rule or part carries it, and the entry is not marked revised although tap-affected-tests-rarely-fail gives only 'a time period'.
- "Google's churn rules out running every affected target per change, so TAP batches consecutive commits into milestones, cut as often as compute allows, and runs every target affected since the previous one; batching is an option for a team whose change rate rules out per-change runs, and it is a MAY because the research shows it at Google alone." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps batching into milestones, running every target affected since the previous one and the MAY reason, but replaces 'cut as often as compute allows' with 'cut by heuristics that weigh delay against fresh results'; no rule or part carries the old cadence, and the change is not marked revised (tap-milestones-batch-commits supports the new wording).
- "No source speaks to judgments resting on commit messages or branch names, and path-based mapping (Nx inputs, GitHub Actions path filters, Android TEST_MAPPING) is the platform norm." (moved to ['rationale']): judged fail by independent judge (opus): Rationale keeps that no source speaks to judgments on commit messages or branch names, but loses 'path-based mapping (Nx inputs, GitHub Actions path filters, Android TEST_MAPPING) is the platform norm', now only that path-selecting sources select by pattern, with Nx inputs dropped; no rule or part carries it.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- lossless moved entry 14 ("At Meta it marked tests as impacted more often than necessary; at Google only 63K ..."): now a `revised` entry, not a carry-back: claim tap-affected-tests-rarely-fail quotes only "of the 5.5 Million affected tests that we analyzed for a time period, only 63K ever failed", so no claim supports "over 500K changes in a month" or "test targets"; the Rationale keeps the rest (Meta over-selecting, from meta-build-deps-overselect, and the 63K of 5.5 million figure).
- lossless moved entry 15 ("Google's churn rules out running every affected target per change, so TAP batches ..."): now a `revised` entry, not a carry-back: claim tap-milestones-batch-commits says TAP cuts a milestone "using heuristics based on the tradeoff between delay to execute work, and getting the data about the freshest CL possible", which the Rationale carries, and no claim says milestones are cut "as often as compute allows"; the rest of the sentence is carried unchanged.

# Write brief: test-impact-analysis

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: `rules.md`: three claims that verdicts name are cited by no rule. (1) `android-test-mapping-directory-rules` is named by the `supported` verdict of `select-by-dependency-graph-not-paths-alone`, so criterion 2 ("no claim with a `supported` or `new` verdict is left without a rule") requires a rule for it. (2) `launchable-model-inputs` and (3) `hammant-update-the-map` are two of the five claims routing.md says the slot rule `retrain-a-learned-selector` is written from, and `retrain-a-learned-selector` cites only the other three (`meta-retrain-weekly, meta-blog-retrain-regularly, develocity-model-updated-each-scan`). `hammant-update-the-map` covers a coverage-built impact map, which the rule's "learned model" wording leaves out. Fix: add `android-test-mapping-directory-rules` to the citation of `select-by-dependency-graph-not-paths-alone`, where it serves as the path- and directory-based selection the rule says is not enough. In `retrain-a-learned-selector`, cover a coverage-built impact map as well as a learned model ("retrain a learned selector, or regenerate a coverage-built impact map, at the `selector-retraining-cadence`"), and cite `launchable-model-inputs` and `hammant-update-the-map` too. Update its build-bar line, the review paragraph and the slot description to match.
- R1.2: `rules.md`, `fail-closed-when-unsure` and `shared-inputs-select-everything`: these two rules require the same practice and are left as separate rules. In both, a change whose effect on tests the selection cannot trace selects every test it may reach. Both rules are SHOULD, both cite `hammant-resource-files-unmapped`, and the resource-file case appears in both with different scope. `fail-closed-when-unsure` lists "a resource file it cannot map" as a case that selects every test. `shared-inputs-select-everything` says an input the build does not model selects "every test that may use that input". Fix: merge them into one SHOULD rule, `fail-closed-when-unsure`, and keep the shared-input case as its narrower carve-out (a change to a shared input it cannot trace, such as a lockfile or an input the build does not model, selects every test that may use that input). The narrower carve-out binds. The merged rule cites the union of both rules' claims. Add `"shared-inputs-select-everything": "fail-closed-when-unsure"` to renames.json and to artifact.json `rule_aliases`, drop the merged-away rule's build-bar line, and update the SHOULD list in `a-complete-review-must-establish.md`.
- R1.3: `rules.md`, `no-predictive-selection-alone-for-critical-systems`: the rule's name does not match its text. The word "alone" in the name suggests predictive selection is acceptable for a critical system when paired with something else. The text, and its claim `aws-no-predictive-exclusion-of-security-tests` ("relying on this approach for sensitive systems which are critical to your business"), say a team SHOULD NOT rely on it for such a system at all. Fix: rename the rule to `no-predictive-selection-for-critical-systems` and change its line in `a-build-must-establish.md` and `a-complete-review-must-establish.md` to match. The rule is new in this round, so renames.json needs no entry.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lost sentence, accounted for nowhere: "Following this guideline means keeping every MUST rule below, keeping each SHOULD rule or stating why a selection departs from it, and using each MAY rule where it helps."
- L2.2: Lost sentence, accounted for nowhere: "Coverage maps have blind spots too: Ekstazi, a JVM-level tracer, collected only 16.99% of the file dependencies an OS-level monitor found on the same projects (Celik et al., ESEC/FSE 2017, the authors comparing their own tool with an earlier one from their group), and in the Testar tool Hammant describes, a resource file the user does not list re-runs all tests."
- L2.3: Lost sentence, accounted for nowhere: "Nx's and Pants' lockfile defaults show how tools treat a shared input they cannot trace; Pants' documentation states it as a limit of its own tool, and the research holds the claim at reduced trust."
- L2.4: Lost sentence, accounted for nowhere: "A named branch, as GitLab's `compare_to` gives, is the departure the sources show where a pipeline has no natural base. bazel-diff hashes a source file's content, not its name or the commit metadata, so a file counts as changed only when its content did; that is worth using where names or commit metadata do not show what changed, and it is a MAY because the research shows it in bazel-diff alone."
- L2.5: Lost sentence, accounted for nowhere: "A fallback costs speed but never correctness, so it does not show in the test results; bazel-diff's log says which path each run took, which is how a team sees how often its selection fell back."
- L2.6: Lost sentence, accounted for nowhere: "At Meta it marked tests as impacted more often than necessary; at Google only 63K of 5.5 million affected test targets ever failed over 500K changes in a month (Memon et al., ICSE-SEIP 2017)."
- L2.7: Lost sentence, accounted for nowhere: "Ekstazi cut end-to-end test time by 32% on average and 54% on longer suites across 615 revisions of 32 Java projects (Gligoric et al., ISSTA 2015)."
- L2.8: Lost sentence, accounted for nowhere: "Four of the selecting sources keep a full run behind the subset: Microsoft recommends a periodic full run as the means to regulate selection, Launchable advises a later full run and keeping the nightly one, Develocity concedes that predictive selection trades comprehensiveness for speed and pairs it with a remaining-tests mode, and Mill's author runs a heuristic-free suite after merge."
- L2.9: Lost sentence, accounted for nowhere: "The build-graph tools and path filters read (Nx, Bazel, Pants, Turborepo, Target Determinator, bazel-diff, Gradle, GitHub Actions, GitLab) say nothing of a full run."
- L2.10: Lost sentence, accounted for nowhere: "Hammant mentions a nightly all-tests job only as something teams might choose and criticises it as delaying bad news; the research holds that claim at low trust."
- L2.11: Lost sentence, accounted for nowhere: "Apple's guidance is to run one target's tests while working and the full umbrella scheme before integrating."
- L2.12: Lost sentence, accounted for nowhere: "Android's TEST_MAPPING keeps presubmit and postsubmit groups apart in one mapping, so a mapped test can run after a change is submitted rather than before it; that is an option for tests a team keeps out of its pre-merge check, and it is a MAY because the research shows it in Android alone."
- L2.13: Lost sentence, accounted for nowhere: "Develocity, Nx and Target Determinator record or explain why each test or target was selected; Azure TIA reports its selection in the run's test summary and details, though the research does not establish what fields that report carries."
- L2.14: Lost sentence, accounted for nowhere: "Left to the owner: the cadence and place of the full run; whether predictive selection may gate a merge on its own; whether the four checks keep their strength; whether a test selected for a reason outside the diff counts as justified; which file classes a team may declare unable to affect tests, and who approves that list; and which shared inputs select everything."
- L2.15: Lost sentence, accounted for nowhere: "**diff-against-a-known-good-base**: A selection SHOULD compute what changed between two named revisions, taking as its base a known-good one such as the latest commit on the main branch whose CI run succeeded. (claims: nx-base-latest-successful-commit, gitlab-compare-to-base, target-determinator-changed-targets, turborepo-shallow-checkout-all-changed)"
- L2.16: Lost sentence, accounted for nowhere: "**decide-change-by-content**: A selection MAY decide that a source file changed from a hash of its content rather than from its name or the commit metadata. (claim: bazel-diff-content-hashes)"
- L2.17: Lost sentence, accounted for nowhere: "**validate-selection-against-full-runs**: Before relying on a selection, a team SHOULD compare it with full runs of the same changes and confirm that the full runs report no failure the selection missed. (claims: azure-tia-validate-against-all-tests, launchable-observation-mode, leong-selection-remains-open)"
- L2.18: Lost sentence, accounted for nowhere: "**path-skipped-required-checks-resolve**: Where a path filter can skip a workflow whose checks a pull request requires, the team SHOULD make sure those required checks still resolve, so a skipped workflow does not block the merge. (claims: gha-skipped-required-check-blocks, gha-paths-filter-any-match-runs)"
- L2.19: Lost sentence, accounted for nowhere: "Pants: `--changed-since` runs only the directly changed files unless `--changed-dependents` adds the targets that depend on them."
- L2.20: Lost sentence, accounted for nowhere: "GitLab's `rules:changes` is true for new-branch pipelines and pipelines with no push event unless `compare_to` names a base."
- L2.21: Lost sentence, accounted for nowhere: "This guideline does not yet settle which shared inputs select everything (lockfiles, build and CI configuration, toolchains, shared fixtures); the tools differ."
- L2.22: Lossless failure: "`fail-closed-is-stated`: each place the analysis was unsure is stated in the record, with the tests it might affect selected." (moved to ['intro', 'a-build-must-establish']): judged fail by independent judge (opus): Lost: the requirement, held at MUST, that each place the analysis was unsure is stated in the record; log-each-fallback (SHOULD) logs only whether a run fell back and the tests the fallback selected, and record-why-each-test-was-selected (SHOULD) records a reason per test, so neither keeps per-judgment statement of uncertainty nor the MUST strength; fail-closed-when-unsure carries the tests-selected half.
- L2.23: Lossless failure: "`validate-selection-against-full-runs`: the selection has been compared with full runs of the same changes, with no missed failure." (moved to ['validate-selection-against-full-runs', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Lost: 'with no missed failure'. validate-selection-against-full-runs and what-a-reviewer-looks-for require only that the failures be compared, not that the full runs show no failure the selection missed; no rule or part of the artifact carries that condition (measure-selection-recall-and-savings measures the share reported, not none missed).
- L2.24: Lossless failure: "Each MUST rule is kept, with no exception: `each-selection-justified-by-diff`, `every-changed-path-accounted-for`, `fail-closed-is-stated`, `reasoning-cites-diff-contents`.": judged fail by independent judge (opus): Says more: it requires, with no exception, the MUST rules every-changed-path-accounted-for, fail-closed-is-stated and reasoning-cites-diff-contents, which the prior quote of each-selection-justified-by-diff alone does not hold.
- L2.25: Lossless failure: "Add the tests that are new, changed, failing or flaky within a window the team states, keep a full run behind the subset, and record why each test was or was not selected, so the selection can be checked against full runs and measured on the team's own history." (moved to intro): judged fail by independent judge (opus): Lost from intro: that the selection is measured on the team's own history (intro now says only it is checked against full runs on that history). measure-selection-recall-and-savings carries the measuring; the team-stated window is carried by slots and by intro's 'setting each value in ## Slots'.
- L2.26: Lossless failure: "A *site* is a selected test or test target." (moved to select-by-dependency-graph-not-paths-alone): judged fail by independent judge (opus): Lost: the definition of 'site'; select-by-dependency-graph-not-paths-alone does not define it and no rule or part uses or defines the term. intro speaks of 'tests or test targets' but defines no site.
- L2.27: Lossless failure: "Google's churn rules out running every affected target per change, so TAP batches consecutive commits into milestones, cut as often as compute allows, and runs every target affected since the previous one; batching is an option for a team whose change rate rules out per-change runs, and it is a MAY because the research shows it at Google alone." (moved to rationale): judged fail by independent judge (opus): Lost from rationale: that milestones are cut as often as compute allows, which no rule or part carries, and that batching is an option for a team whose change rate rules out per-change runs, which batch-affected-runs carries in its condition.
- L2.28: Lossless failure: "Launchable and Meta retrain their learned models on recent results." (moved to retrain-a-learned-selector): judged fail by independent judge (opus): Lost: that Launchable retrains its learned model on recent results; retrain-a-learned-selector carries the practice and cites Meta's weekly retraining, and rationale says Launchable's model learns from test history, but no rule or part states that Launchable retrains.
- L2.29: Lossless failure: "No source gives a window or a cadence (Develocity says "recently", Azure TIA "previously" and Meta "regularly", none with a number), so the rules leave the window and the cadence to the team and ask that it state and record them.": judged fail by independent judge (opus): Says more: that no source gives a window or a cadence (Develocity 'recently', Azure 'previously', Meta 'regularly') and that the cadence is left to the team, which the prior quote of always-select-new-changed-and-failing-tests does not hold.
- L2.30: Lossless failure: "The four rules kept as the owner's text are kept at must-hold strength, which the research could not support.": judged fail by independent judge (opus): Says more: that the research could not support must-hold strength, and it speaks of four rules, while the prior quote of each-selection-justified-by-diff holds only that one rule at MUST.
- L2.31: Lossless failure: "No source speaks to judgments resting on commit messages or branch names, and path-based mapping (Nx inputs, GitHub Actions path filters, Android TEST_MAPPING) is the platform norm.": judged fail by independent judge (opus): Says more: research findings (no source on commit-message judgments; path-based mapping in Nx, GitHub Actions and Android is the platform norm) that the prior quote of reasoning-cites-diff-contents does not hold.
- L2.32: Lossless failure: "**shared-inputs-select-everything**: A change to an input that many tests share, and that the selection cannot trace to particular tests, SHOULD select every test that may use that input. (claims: nx-lockfile-affects-every-task, pants-lockfile-change-all-users, bazel-diff-hashes-all-inputs, hammant-resource-files-unmapped)" (moved to ['select-by-dependency-graph-not-paths-alone', 'selecting-tests-for-a-change', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Lost at SHOULD from the targets: select-by-dependency-graph-not-paths-alone does not say it, and selecting-tests-for-a-change (informative) and what-a-reviewer-looks-for only describe or check it. fail-closed-when-unsure carries the whole requirement at SHOULD.
- L2.33: Lossless failure: "Nx: a task is affected when the change touches one of its declared inputs; a `dependsOn` edge alone does not make a task affected, so declare inputs accurately." (moved to selecting-tests-for-a-change): judged fail by independent judge (opus): Lost: the instruction 'so declare inputs accurately'; step 4 keeps the dependsOn fact but drops it, and no rule or part of the artifact carries it.
- L2.34: Lossless failure: "Turborepo: `--affected` runs only the packages affected by changes on the current branch." (moved to ['select-by-dependency-graph-not-paths-alone', 'intro', 'diff-against-a-known-good-base']): judged fail by independent judge (opus): Lost from the targets: none of select-by-dependency-graph-not-paths-alone, intro or diff-against-a-known-good-base says Turborepo's --affected selects at package level for the branch's changes. selecting-tests-for-a-change step 4 carries it ('--affected selects every task of a package in which any file changed').
- L2.35: Lossless failure: "Keep a full run behind the subset, later in the pipeline or on a schedule: Azure TIA's configured periodic full run, Launchable's later and nightly full runs, Develocity's remaining-tests mode in nightly and pre-release stages, Mill's heuristic-free run after merge, Xcode's umbrella scheme before integrating." (moved to ['selecting-tests-for-a-change', 'run-the-full-suite-periodically']): judged fail by independent judge (opus): Lost: Mill's heuristic-free run after merge as an example of the full run; step 9 and run-the-full-suite-periodically drop Mill (run-the-full-suite-periodically keeps 'after merge' as a placement) and no rule or part names it.
- L2.36: Lossless failure: "Run the selected tests and then all tests and confirm the same failures (Azure TIA), or use Launchable's observation mode, which runs the full suite and records what the subset would have run." (moved to selecting-tests-for-a-change): judged fail by independent judge (opus): Weakened: 'confirm the same failures' became 'compare the failures', and Launchable's observation mode now records the subset's results apart rather than what the subset would have run; no rule or part requires confirming the full run shows no failure the selection missed (validate-selection-against-full-runs only compares).
- L2.37: Lossless failure: "A GitHub Actions workflow skipped by a `paths` filter does not report its checks, so a pull request that requires them stays blocked; a path filter also selects whole workflows by pattern with no knowledge of dependencies." (moved to ['rationale', 'what-a-reviewer-looks-for', 'references']): judged fail by independent judge (opus): Lost from the targets: that a path-skipped workflow does not report its checks so a requiring pull request stays blocked; rationale keeps the pattern-without-dependencies clause and what-a-reviewer-looks-for only checks the block cannot happen. selecting-tests-for-a-change (closing paragraph) and path-skipped-required-checks-resolve carry the blocking mechanism.
- L2.38: Lossless failure: "Checks that every change of unknown reach, and every change to a shared input the selection cannot trace, selected everything, and that each judgment the analysis was unsure of included the tests it might affect and said so." (moved to ['fail-closed-when-unsure', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Lost: the check that each unsure judgment 'said so'; what-a-reviewer-looks-for checks reasons per test and whether the run fell back, and record-why-each-test-was-selected and log-each-fallback carry those, but no rule or part requires stating each unsure judgment. fail-closed-when-unsure carries the tests-included half.
- L2.39: Lossless failure: "Checks that each selected test is justified by a path or hunk of the diff, that every changed path is attributed to selected tests or named as unattributable with the tests it might affect selected, that the reasoning cites the diff's contents, and that the tests added, changed, failed or flaky within the team's stated window were added.": judged fail by independent judge (opus): Says more: checks for every-changed-path-accounted-for, reasoning-cites-diff-contents and the added, changed, failed or flaky tests within the stated window, beyond the prior quote of each-selection-justified-by-diff.

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `rationale.md`, first paragraph, in the sentence restored for L2.31: "No source speaks to judgments resting on commit messages or branch names, and path-based mapping (Nx inputs, GitHub Actions path filters, Android TEST_MAPPING) is the platform norm, which is why the rule asks for the dependency graph rather than paths alone." This sentence lists Nx inputs as an example of path-based mapping, which contradicts `nx-selects-by-task-inputs` ("Nx selects a task when your change touches one of its inputs, not by the task hierarchy in the task graph"). It also contradicts the same paragraph, which says "Bazel, Nx, Pants and Turborepo all compute it from the build graph" and sets path filters apart from Nx ("Path filters select whole workflows by pattern ... Nx carries a change only through declared inputs"). And it contradicts `select-by-dependency-graph-not-paths-alone`, which cites `nx-selects-by-task-inputs` as evidence for selecting by the dependency graph. This is the only instance in the changed text. Fix: remove "Nx inputs" from the list of path-based mapping, so it reads "(GitHub Actions path filters, Android TEST_MAPPING directories)". Keep the rest of the sentence, so that L2.31 stays carried.

Disputes so far (disputes.md):

- L2.1: The draft holds no MUST rule, so "keeping every MUST rule below" has nothing to name: routing.md replaced the four MUST rules (each-selection-justified-by-diff, every-changed-path-accounted-for, fail-closed-is-stated, reasoning-cites-diff-contents) from claims research.md says support them "only at SHOULD"; the intro keeps the rest of the sentence (SHOULD kept or departure stated, MAY where it helps).
- L2.3: The first clause is restored in Rationale. The second is contradicted by the research: pants-lockfile-change-all-users has trust 78, basis "Build owner's documentation of its own behaviour; independent of Nx", not reduced trust, and its quote states the behaviour, not a limit of the tool.
- L2.6: Restored in Rationale except "over 500K changes in a month", which no claim holds: tap-affected-tests-rarely-fail gives 5.5 million affected tests "for a time period" (basis: February to March 2016) and no change count.
- L2.8: Restored for Microsoft, Launchable and Develocity, with AWS and Meta, which the research adds (aws-full-suite-runs-asynchronously, meta-stabilization-runs-all-tests). "Four" and "Mill's author runs a heuristic-free suite after merge" are not restored: no claim holds a Mill full run after merge (the Mill claims are mill-folder-based-selection-not-enough and mill-module-graph-granularity), and the selecting sources keeping a full run are now more than four.
- L2.10: Restored ("only as something teams might choose", "the research holds that claim at low trust", hammant-nightly-all-tests trust 56) except "criticises it as delaying bad news", which neither the claim nor its quote holds.
- L2.11: Restored with the research's words: apple-test-plans-subset-and-full says developers run "a subset test plan" while developing, not "one target's tests"; no claim holds the latter.
- L2.12: Restored except "it is a MAY because the research shows it in Android alone", which the research contradicts: map-a-separate-postsubmit-group also rests on leong-presubmit-and-postsubmit-stages (TAP), so Rationale says it is a MAY because both are Google's practice.
- L2.14: owner-list.md lists no real split and no open question, so nothing is left to the owner: the full run's place is in run-the-full-suite-periodically, predictive selection's reach in keep-security-tests-out-of-predictive-exclusion and no-predictive-selection-for-critical-systems, the four checks' strength was settled at SHOULD by routing.md (Replace), and shared inputs are settled by traceability in fail-closed-when-unsure.
- L2.19: Restored except the flag name `--changed-since`, which no claim holds: pants-changed-dependents says only that Pants "finds changed files from git" and that `--changed-dependents` adds direct or transitive dependents.
- L2.21: Settled by the routing, not open: R1.2 merged shared-inputs-select-everything into fail-closed-when-unsure, whose carve-out selects every test that may use any shared input the selection cannot trace; owner-list.md holds no open question, and no claim names build and CI configuration, toolchains or shared fixtures.
- L2.22: The statement is restored at SHOULD in log-each-fallback ("state in its record each place the analysis was unsure, with the tests it selected because of that fallback or doubt") and its build-bar line restored verbatim. The MUST strength is not: routing.md replaced fail-closed-is-stated from bazel-diff-fallback-logged and develocity-records-selection-reason, and research.md says the four prior MUST rules are supported "only at SHOULD".
- L2.24: routing.md replaced all four of those MUST rules (renames.json maps each to its survivor), and the survivors are listed in "A complete review must establish" among the SHOULD rules; a line requiring them at MUST "with no exception" would restore the prior strength the research refuted.
- L2.26: The term *site* belonged only to the replaced prior rules (each-selection-justified-by-diff-prior); no rule or part of the draft uses it, and no claim defines it, so a definition of an unused term would be uncovered text.
- L2.27: Restored, with the milestone timing in the words of tap-milestones-batch-commits (cut at a time heuristics choose, trading the delay to execute the work against data on the freshest change) in place of "as often as compute allows", which the claim does not say.
- L2.28: Restored for Meta (meta-retrain-weekly, meta-blog-retrain-regularly) and Develocity (develocity-model-updated-each-scan). "Launchable ... retrain" is not: launchable-model-inputs says what Launchable's model is trained on, and no claim says it is retrained.
- L2.29: Restored except "none with a number", which meta-retrain-weekly contradicts (Meta retrains weekly); Rationale says no source fixes a window or a cadence, as research.md does ("Meta retrains weekly and Develocity on every scan, so no source fixes either").
- L2.30: The rules are no longer kept at must-hold strength: routing.md replaced them. Rationale restores what holds now: the four MUST rules of the previous version, kept then as the owner's text, are replaced from the research at SHOULD, the strength research.md says it supports.
- L2.32: shared-inputs-select-everything was merged into fail-closed-when-unsure by round 1 finding R1.2 and recorded in renames.json; the merged rule carries the whole requirement at SHOULD as its carve-out ("a change to an input that many tests share and that the selection cannot trace to particular tests ... selects every test that may use that input"), as the judge's own note says.
- L2.35: Restored except Mill's heuristic-free run after merge, which no claim holds (see L2.8).
- L2.39: The window clause is in "What a reviewer looks for". The other three clauses check the replaced MUST rules each-selection-justified-by-diff, every-changed-path-accounted-for and reasoning-cites-diff-contents; routing.md replaced them, and research.md says no source requires a written justification per selected test or a written account of each changed path. The reviewer paragraph checks their replacements (record-why-each-test-was-selected, select-from-every-changed-file, fail-closed-when-unsure, select-by-dependency-graph-not-paths-alone).

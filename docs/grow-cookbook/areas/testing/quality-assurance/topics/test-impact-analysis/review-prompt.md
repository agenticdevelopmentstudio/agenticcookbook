You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/testing/quality-assurance/test-impact-analysis`.

This is round 3 of at most 4: a scoped re-review, not a
fresh one.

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

The findings still open, to rule on:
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

1. Rule on every open finding above, in `## Rulings`, one line each:
   `- <id>: fixed|disputed-accepted|routed|open — <reason>`.
   - `fixed`: the change resolves it.
   - `disputed-accepted`: the author disputed it in disputes.md and is
     right. A dispute you reject is `open`, with why.
   - `routed`: the finding belongs to a named sibling topic and was recorded
     in that sibling's write-brief.md if it has not passed stage 4, or in its
     integrate.md if it has. Name the sibling in the reason.
   - `open`: it still stands.
2. Raise a new finding only on text the diff shows changed this round, or for
   a factual error against a cited claim (name the claim). Nothing else is
   reviewed again.
3. Never ask to reverse a fix an earlier round asked for unless you cite the
   claim that makes that fix wrong.
A new finding names every instance of its class in the changed text. A rule
returned to its team (left out) and the choice on a real split are never
findings (criteria 5); an unmerged overlap and a merge above the lower
strength are.

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-impact-analysis, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-impact-analysis/review.md:
- `# Review: test-impact-analysis`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the /lint-artifact result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.

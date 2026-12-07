You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-07. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/review-1.md, /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/review-2.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/diff-3.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /private/tmp/claude-501/s/274344585119/scratchpad/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /private/tmp/claude-501/s/274344585119/scratchpad/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/testing/quality-assurance/test-failure-triage`.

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
- L2.1: Lossless failure: "`flake-cites-history-or-race`: each flake verdict cites outcome history on unchanged code or a race in the error." (moved to ['flake-cites-same-code-history', 'a-build-must-establish']): judged fail by independent judge (opus): flake-cites-same-code-history and its review-bar line keep same-code history, but lose the race in the error as an alternative basis; no rule or part carries it.
- L2.2: Lossless failure: "A **spec-rot** verdict is the stale-test disposition, and the *spec* is the failed test.": judged fail by independent judge (opus): It says more than the prior quote, which never defines spec-rot as the stale-test disposition or the spec as the failed test; stale-test-distinguished-by-intended-behavior-change and the how-to's Stale test line carry the stale-test disposition, and nothing carries spec as the failed test.
- L2.3: Lossless failure: "A *site* is a system the team tests, such as a web site or an app.": judged fail by independent judge (opus): It says more than the prior quote, which does not define a site as a system the team tests such as a web site or an app; no rule or part carries that definition.
- L2.4: Lossless failure: "A flake is defined by its history on unchanged code in every runner and CI system read: Playwright, Maven Surefire, Azure DevOps, CircleCI and Firebase Test Lab." (moved to ['rationale']): judged fail by independent judge (opus): The rationale keeps that a flake is defined by same-code history across runners, but drops Firebase Test Lab from the systems named; no rule or part of this artifact carries Firebase Test Lab as a source defining a flake by same-code history.
- L2.5: Lossless failure: "No source requires a stale-test verdict to carry the new assertion, and the name of that disposition is open.": judged fail by independent judge (opus): It says more than the prior quote, which requires the new assertion, while this reports that no source requires it and that the disposition's name is open; the rationale's research notes and disposition-from-fixed-set carry the latter in part, and no part says the name is open.
- L2.6: Lossless failure: "In published triage the triager acts on the verdict, filing bugs, disabling tests and reverting culprits, so whether triage changes nothing is open.": judged fail by independent judge (opus): It says more than the prior quote: that published triage acts on the verdict by filing bugs, disabling tests and reverting culprits, the opposite of the prior; disposition-decides-the-action and revert-the-culprit-first carry filing bugs and reverting, while disabling tests is carried by no rule or part.
- L2.7: Lossless failure: "Playwright, *Retries*, *Trace viewer* and *Annotations*: https://playwright.dev/docs/test-retries, https://playwright.dev/docs/trace-viewer, https://playwright.dev/docs/test-annotations" (moved to ['references']): judged fail by independent judge (opus): References keep Playwright's Retries and Trace viewer, but the Annotations page (https://playwright.dev/docs/test-annotations) is gone; no part of this artifact carries it.
- L2.8: Lossless failure: "Mozilla sheriffing: https://firefox-source-docs.mozilla.org/testing/sheriffed-intermittents/index.html, https://wiki.mozilla.org/Sheriffing/How_To/Intermittent_bugs, https://wiki.mozilla.org/Sheriffing/How_To/Treeherder" (moved to ['references']): judged fail by independent judge (opus): References keep the sheriffed-intermittents page and the Intermittent_bugs wiki page, but the wiki's Sheriffing/How_To/Treeherder page is gone; no part of this artifact carries it.
- L2.9: Lossless failure: "**flake-cites-history-or-race**: A flake verdict MUST cite the test's outcome history on unchanged code, such as a pass on retry or both a failure and a pass on the same revision, or a race visible in the error; that a failure seems intermittent is not a flake verdict. (claims: pg-ci-flaky-same-code-history, pg-playwright-flaky-status, pg-surefire-flaky-counted, bp-rerun-same-code-separates-flake, ks-luo-flaky-root-causes, ks-datadog-flaky-categories)" (moved to ['flake-cites-same-code-history']): judged fail by independent judge (opus): flake-cites-same-code-history keeps the MUST and the same-code history, but loses the alternative basis of a race visible in the error; no rule or part carries it (record-flake-cause-category's concurrency category is a MAY label, not a basis).
- L2.10: Lossless failure: "Xcode repeats a test until its first failure, until its first pass, or a fixed number of times. pytest-rerunfailures, Maven Surefire's `rerunFailingTestsCount` and Gradle's test-retry plugin rerun failures and report a test that passes on a rerun separately as flaky.": judged fail by independent judge (opus): The reason accounts for Xcode's retry mode, Surefire, pytest-rerunfailures and Gradle, but names no evidence for dropping Xcode's repeat-until-first-failure and fixed-count modes, which pg-apple-retry-on-failure's three repetition modes touch; no rule or part carries them.
- L2.11: Lossless failure: "**Flake**: the outcome differs on unchanged code; cite the history or the race." (moved to ['triaging-a-failed-test']): judged fail by independent judge (opus): The how-to's Flake line keeps that the outcome differs on unchanged code and to cite that history, but loses citing the race; no rule or part carries it.
- L2.12: Lossless failure: "Checks that each verdict's evidence states what was observed and where, apart from inference, with the log lines copied in; that a product-bug verdict names the actual and expected result and where it was seen; that a flake verdict cites same-revision history or a visible race; that an environment verdict cites a signal across unrelated tests or an infrastructure observation; and that a stale-test verdict rests on an intended behavior change and names what the test should assert now." (moved to ['what-a-reviewer-looks-for']): judged fail by independent judge (opus): The review focus loses that evidence states where it was observed (only bug-names-observed-misbehavior keeps it, for product bugs), that log lines are copied in (no rule requires it; gather-failure-artifacts-before-classifying only gathers them and examples.md only shows it informatively), and that a visible race supports a flake (no rule or part carries it).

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/review.md:
- `# Review: test-failure-triage`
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

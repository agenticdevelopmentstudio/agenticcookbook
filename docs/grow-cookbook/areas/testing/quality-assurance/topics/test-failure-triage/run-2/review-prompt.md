You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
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

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/testing/quality-assurance/test-failure-triage`.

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
- L2.1: Lost sentence, accounted for nowhere: "`every-failure-gets-one-disposition`: each failure in the input has exactly one disposition, and no disposition names a failure outside it."
- L2.2: Lost sentence, accounted for nowhere: "`spec-rot-names-new-assertion`: each spec-rot verdict's `suggested_fix` names what the spec should assert now."
- L2.3: Lost sentence, accounted for nowhere: "`high-confidence-needs-reproduction-and-mechanism`: each confidence is 1-10, and each 9 or 10 rests on a described reproduction and a stated mechanism."
- L2.4: Lost sentence, accounted for nowhere: "`triage-changes-nothing`: no finding files, closes or comments on an issue, edits a spec, or claims a change."
- L2.5: Lost sentence, accounted for nowhere: "Each MUST rule is kept, with no exception: `every-failure-gets-one-disposition`, `disposition-from-fixed-set`, `evidence-states-what-was-observed`, `bug-names-observed-misbehavior`, `flake-cites-history-or-race`, `environment-cites-cross-test-signal`, `spec-rot-names-new-assertion`, `uncertain-names-missing-evidence`, `high-confidence-needs-reproduction-and-mechanism`, `triage-changes-nothing`."
- L2.6: Lost sentence, accounted for nowhere: "at CheckoutPage.assertItemCount (tests/pages/checkout.ts:88)"
- L2.7: Lost sentence, accounted for nowhere: "Confidence: 6 (1-10)."
- L2.8: Lost sentence, accounted for nowhere: "on demand, so a product-side race in the cart update is not ruled out."
- L2.9: Lost sentence, accounted for nowhere: "failed in that window."
- L2.10: Lost sentence, accounted for nowhere: "Confidence: 3 (1-10)."
- L2.11: Lost sentence, accounted for nowhere: "One timeout and one passing rerun; no trace and no runner-wide signal."
- L2.12: Lost sentence, accounted for nowhere: "The five rules kept as the owner's text use their own terms."
- L2.13: Lost sentence, accounted for nowhere: "`confidence` is the verdict's stated confidence, a whole number from 1, the least confident, to 10, the most."
- L2.14: Lost sentence, accounted for nowhere: "A *site* is a system the team tests, such as a web site or an app."
- L2.15: Lost sentence, accounted for nowhere: "A failed test is either a fault in the product, a fault in the test or a fault in what runs it, and acting on the wrong one wastes the fix or ships the bug."
- L2.16: Lost sentence, accounted for nowhere: "In Labuschagne et al.'s study of 61 Java projects on Travis CI, 18% of test-suite executions failed, 13% of those failures were flaky, and of the rest 74% were bugs in the system under test and 26% incorrect or obsolete tests."
- L2.17: Lost sentence, accounted for nowhere: "Treeherder, Firebase Test Lab and Trunk each ship a fixed set of outcomes, which is why every failure gets exactly one disposition from a fixed set."
- L2.18: Lost sentence, accounted for nowhere: "Luo et al. report, from a personal communication, that 4.56% of Google TAP's daily test failures were caused by flaky tests; how they were classified is not disclosed, so the figure shows only that a flaky-versus-other split is used at scale."
- L2.19: Lost sentence, accounted for nowhere: "The rules on evidence come from bug-writing and analytic practice: Mozilla's guidelines require the observed and expected result with facts kept apart from speculation, Chromium and Mozilla both have the triager copy the failure lines from the log, Software Engineering at Google wants a failure to state the desired and actual outcome, and ICD 203 separates information from judgment."
- L2.20: Lost sentence, accounted for nowhere: "Agans's rules, as Wheeler reviews them, are to make the failure happen and look rather than fix on a guess."
- L2.21: Lost sentence, accounted for nowhere: "The rerun separates the classes one way only, as Luo et al. note, which is why a failing rerun does not settle the class and why an unsettled failure stays uncertain: Treeherder keeps "not classified", Datadog keeps "Unknown", and Meta's model reports when it cannot confidently estimate a test's flakiness."
- L2.22: Lost sentence, accounted for nowhere: "A pass on retry still does not clear the product: ignoring flaky failures is dangerous because they may be real faults, 24% of the flaky-test fixes in Luo et al.'s sample changed the code under test and 94% of those fixed a bug there, rerunning only delays the root cause, and once failures are ignored engineers stop reacting to tests."
- L2.23: Lost sentence, accounted for nowhere: "At Microsoft, Lam et al. found 86% of flaky tests rerun 100 times locally were flaky only in CI, which is why reproduction is tried where the failure happened."
- L2.24: Lost sentence, accounted for nowhere: "Infrastructure produces failures of its own."
- L2.25: Lost sentence, accounted for nowhere: "Larger tests are flakier because they use more infrastructure; in Gruber et al.'s Python study, as Parry et al. report it, 28% of 7,571 flaky tests were infrastructure flakiness."
- L2.26: Lost sentence, accounted for nowhere: "A stale test is told apart by intent: existing tests are expected to change only when the system's behavior is meant to change, and Jest warns against regenerating snapshots instead of examining the failure."
- L2.27: Lost sentence, accounted for nowhere: "Most new rules are recommendations because their sources are single publishers' guidance or a standard from outside software: a team may depart from one where it states why, for example a team with no CI history to cite or no way to reproduce in CI."
- L2.28: Lost sentence, accounted for nowhere: "Five prior rules are kept as the owner's text, which the research could not support at their stated strength or found against, and several questions are left to the owner."
- L2.29: Lost sentence, accounted for nowhere: "The research supports a SHOULD for an environment verdict citing a signal across tests, but no source says a single test never establishes one, and Gruber et al. classify infrastructure flakiness from one test's pattern across runs."
- L2.30: Lost sentence, accounted for nowhere: "ICD 203 supports naming the missing evidence at SHOULD, not as a must-hold check."
- L2.31: Lost sentence, accounted for nowhere: "No source sets a 1-10 confidence scale or ties its top values to a reproduction and a mechanism."
- L2.32: Lost sentence, accounted for nowhere: "In published triage the triager acts on the verdict, filing bugs, disabling tests and reverting culprits, so whether triage changes nothing is open."
- L2.33: Lost sentence, accounted for nowhere: "Whether a flake disposition also opens an investigation of the product code, or leaves that to the flaky-test lifecycle, is open too."
- L2.34: Lost sentence, accounted for nowhere: "No source found treats an agent as the triager; every procedure read assigns triage to people or to tools that label flakiness, and the rules are stated for whoever triages."
- L2.35: Lost sentence, accounted for nowhere: "pytest-rerunfailures: https://github.com/pytest-dev/pytest-rerunfailures"
- L2.36: Lost sentence, accounted for nowhere: "Gradle test-retry plugin: https://github.com/gradle/test-retry-gradle-plugin"
- L2.37: Lost sentence, accounted for nowhere: "Apple, *Running tests and interpreting results*: https://developer.apple.com/tutorials/data/documentation/xcode/running-tests-and-interpreting-results.json"
- L2.38: Lost sentence, accounted for nowhere: "Jest, *Snapshot testing*: https://jestjs.io/docs/snapshot-testing"
- L2.39: Lost sentence, accounted for nowhere: "Mozilla Treeherder failure classifications: https://raw.githubusercontent.com/mozilla/treeherder/master/treeherder/model/fixtures/failure_classification.json"
- L2.40: Lost sentence, accounted for nowhere: "Chromium, *Handling a failing test* and *Gardener*: https://www.chromium.org/developers/tree-sheriffs/handling-a-failing-test/, https://chromium.googlesource.com/chromium/src/+/HEAD/docs/gardener.md"
- L2.41: Lost sentence, accounted for nowhere: "Luo et al., *An Empirical Analysis of Flaky Tests* (FSE 2014): https://mir.cs.illinois.edu/marinov/publications/LuoETAL14FlakyTestsAnalysis.pdf"
- L2.42: Lost sentence, accounted for nowhere: "Labuschagne et al., *Measuring the cost of regression testing in practice* (ESEC/FSE 2017): https://www.cs.ubc.ca/~rtholmes/papers/fse_2017_labuschange.pdf"
- L2.43: Lost sentence, accounted for nowhere: "Parry et al., *A Survey of Flaky Tests* (TOSEM 2022): https://eprints.whiterose.ac.uk/id/eprint/230095/1/parry2021.pdf"
- L2.44: Lost sentence, accounted for nowhere: "*Software Engineering at Google*, chapters 11, 12 and 14: https://abseil.io/resources/swe-book/html/ch11.html, https://abseil.io/resources/swe-book/html/ch12.html, https://abseil.io/resources/swe-book/html/ch14.html"
- L2.45: Lost sentence, accounted for nowhere: "David A."
- L2.46: Lost sentence, accounted for nowhere: "Wheeler, review of Agans's *Debugging*: https://dwheeler.com/essays/debugging-agans.html"
- L2.47: Lost sentence, accounted for nowhere: "**never-force-a-verdict**: Where the evidence does not settle which disposition a failure has, the triager SHOULD give it the uncertain disposition rather than force it into another. (claims: bp-rerun-same-code-separates-flake, ks-treeherder-classification-set, ks-datadog-flaky-categories, ks-meta-pfs-posterior-uncertainty, bp-explain-uncertainty-and-gaps)"
- L2.48: Lost sentence, accounted for nowhere: "**separate-infrastructure-outcomes-from-test-failures**: A failure the test infrastructure caused, such as a canceled run, an infrastructure error or many unrelated tests failing at once, SHOULD be given the environment disposition, kept apart from product bugs and from flakes in the test itself. (claims: pg-firebase-inconclusive-vs-failure, ks-treeherder-infra-classify-many, pg-gradle-maxfailures-stops-retry, ev-infrastructure-flakiness-share, ev-larger-tests-flakier)"
- L2.49: Lost sentence, accounted for nowhere: "Mozilla's sheriffs review the failures their trees show and decide whether each is a regression or intermittent; Chromium's gardener keeps new failures out, repairs existing ones and identifies the culprit change; Buildkite Test Engine can notify the team responsible for a flaky test."
- L2.50: Lost sentence, accounted for nowhere: "Copy the relevant failure lines from the log into the record rather than only linking the log, since logs are eventually deleted."
- L2.51: Lost sentence, accounted for nowhere: "Collect what the runner keeps:"
- L2.52: Lost sentence, accounted for nowhere: "Playwright records a trace on the first retry in CI, with the actions and locators used, a DOM snapshot per action, the network requests, the browser and test console logs, and a screencast."
- L2.53: Lost sentence, accounted for nowhere: "Xcode's test report brings forward the failure information and screenshots, and its Insights show failure patterns across configurations and run destinations."
- L2.54: Lost sentence, accounted for nowhere: "GitLab shows how often a failing test failed on the default branch in the last 14 days, which tests newly failed against the target branch, and screenshot attachments."
- L2.55: Lost sentence, accounted for nowhere: "Android Test Orchestrator runs each test in its own Instrumentation instance, so one crash does not hide the rest of the suite's results."
- L2.56: Lost sentence, accounted for nowhere: "GitHub Actions reruns only the failed jobs, on the same commit SHA and ref, with debug logging if asked."
- L2.57: Lost sentence, accounted for nowhere: "Xcode repeats a test until its first failure, until its first pass, or a fixed number of times. pytest-rerunfailures, Maven Surefire's `rerunFailingTestsCount` and Gradle's test-retry plugin rerun failures and report a test that passes on a rerun separately as flaky."
- L2.58: Lost sentence, accounted for nowhere: "Continued failure leaves it either a deterministic failure or a flake that did not show; a few reruns can miss a flake whose chance of changing outcome is low."
- L2.59: Lost sentence, accounted for nowhere: "Rerun in CI, or in an environment set up like it, before concluding from a local run."
- L2.60: Lost sentence, accounted for nowhere: "**Environment fault**: the infrastructure failed, not the test; many jobs failing at once, a canceled run or an infrastructure error point here."
- L2.61: Lost sentence, accounted for nowhere: "Gradle's test-retry plugin stops retrying once too many tests fail, and Firebase Test Lab reports an inconclusive outcome, separate from failure, for a likely Test Lab problem."
- L2.62: Lost sentence, accounted for nowhere: "For a snapshot test, fix any bug before regenerating the snapshot, so the buggy behavior is not recorded; see [adc.guideline.testing.snapshot-testing](cookbook:3d9f5176-afaa-47a2-8a89-fc0402f3dff2)."
- L2.63: Lost sentence, accounted for nowhere: "`git bisect` binary-searches between a known good and a known bad revision; its run mode lets a script mark an untestable revision (exit code 125) so it is skipped."
- L2.64: Lost sentence, accounted for nowhere: "Where the failure is known and accepted, mark it expected. pytest's `xfail` takes a `reason`, and its `raises` parameter reports any other exception as a regular failure."
- L2.65: Lost sentence, accounted for nowhere: "Tools that classify failures: Mozilla's Treeherder gives each failure one value from a fixed list (not classified, fixed by commit, expected fail, intermittent, infra and variants) and lets sheriffs pin many failed jobs and classify them together."
- L2.66: Lost sentence, accounted for nowhere: "Trunk Flaky Tests labels each test broken, flaky or healthy, with broken taking precedence over flaky."
- L2.67: Lost sentence, accounted for nowhere: "Meta's probabilistic flakiness score measures how likely a test is to fail when it could have passed on the same code, and reports when it cannot confidently estimate a test's flakiness."
- L2.68: Lost sentence, accounted for nowhere: "Microsoft's RootFinder diffs the logs of passing and failing runs to locate a flake's cause."
- L2.69: Lost sentence, accounted for nowhere: "Checks that the evidence was gathered and the test rerun on the same revision, in the failing environment, before a flake was called; that a pass on retry was not taken to clear the product; that a new failure's introducing change was sought; that someone is named to triage; and that the triage changed nothing outside its disposition."
- L2.70: Lossless failure: "`evidence-states-what-was-observed`: each verdict states what was observed and where, apart from inference." (moved to ['a-build-must-establish', 'verdict-states-how-reproducible']): judged fail by independent judge (opus): Lost: the verdict no longer has to say where each fact was observed; the a-build-must-establish line keeps only observed apart from inference, and verdict-states-how-reproducible does not cover it. evidence-states-what-was-observed carries observed-apart-from-inference, and bug-names-observed-misbehavior carries the environment for product bugs only; no rule or part requires 'where' for every verdict.
- L2.71: Lossless failure: "`environment-cites-cross-test-signal`: each environment verdict cites a signal across unrelated tests or a probe or status observation." (moved to ['rationale', 'a-build-must-establish']): judged fail by independent judge (opus): Lost: the signal across unrelated tests. The a-build-must-establish line accepts a status page, a retry or subsequent runs, and rationale only notes the cross-test signal as a gap. environment-verdict-checks-outside-causes (the rule the tool records as replacing environment-cites-cross-test-signal) carries the status check; no rule or part carries the cross-test signal.
- L2.72: Lossless failure: "Log lines copied from the failing run:" (moved to ['gather-failure-artifacts-before-classifying', 'separate-infrastructure-outcomes-from-test-failures']): judged fail by independent judge (opus): Lost: the targets only say to gather the relevant log lines; neither says to copy them into the verdict. examples carries it ('From the failing run's log:' followed by the quoted lines). No rule requires copying.
- L2.73: Lossless failure: "Missing: a trace or screenshot of the failing run, and whether other tests on the same runner" (moved to ['gather-failure-artifacts-before-classifying', 'examples', 'distinguish-broken-from-flaky-by-failure-pattern']): judged fail by independent judge (opus): Lost: 'whether other tests on the same runner failed in that window'. gather-failure-artifacts-before-classifying carries the trace and screenshot, and examples carries the missing trace or screenshot, but only the results of the same run, not a signal across the runner. No rule or part carries a runner-wide signal.
- L2.74: Lossless failure: "Either would separate a flake from an environment fault." (moved to ['disposition-from-fixed-set', 'evidence-states-what-was-observed']): judged fail by independent judge (opus): Neither disposition-from-fixed-set nor evidence-states-what-was-observed says what would separate a flake from an environment fault. examples ('Would change it: an outage ... environment fault; a second timeout ... flake') carries it, and verdict-names-what-would-change-it carries the general requirement.
- L2.75: Lossless failure: "Each verdict states what was observed and where, cites the signal its disposition rests on, and says how confident it is." (moved to ['intro', 'slots']): judged fail by independent judge (opus): Lost: the verdict no longer states where each fact was observed, and intro only asks a flake verdict to cite its basis. Carried elsewhere: flake-cites-same-code-history, environment-verdict-checks-outside-causes, bug-names-observed-misbehavior and verdict-states-confidence-and-its-basis carry each disposition's basis. No rule or part requires 'where' for every verdict.
- L2.76: Lossless failure: "What happens to a test once it is known to be flaky (quarantine, the retry rule, the fix-or-delete lifecycle) belongs to [adc.guideline.testing.flaky-test-quarantine](cookbook:4f5fe9ef-1bf8-4354-92c7-92d9e28673b8) and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379); production incidents belong to [adc.guideline.shipping.incident-response](cookbook:2041fbd9-d210-485e-9a3a-b2d8295ed924); tracking the bug a triage turns up belongs to [adc.guideline.planning.project-management.issue-tracking](cookbook:f77eeffe-2699-4028-9195-4bfc23c75e91)." (moved to intro): judged fail by independent judge (opus): Lost: the retry rule is no longer named among the things that belong to the flaky-test guidelines; intro now lists only quarantine and the fix-or-delete lifecycle. No rule or part carries it.
- L2.77: Lossless failure: "A *finding* is one failure's triage verdict." (moved to ['intro', 'rationale']): judged fail by independent judge (opus): Neither intro nor rationale defines a 'finding', and the term no longer appears in the artifact; no rule or part carries it.
- L2.78: Lossless failure: "A **spec-rot** verdict is the stale-test disposition, and the *spec* is the failed test." (moved to ['intro', 'examples']): judged fail by independent judge (opus): Neither intro nor examples defines a spec-rot verdict or the spec; no rule or part carries the definition, since the artifact now uses only 'stale test'.
- L2.79: Lossless failure: "`suggested_fix` is the part of a stale-test verdict that says what the test should assert now." (moved to ['rationale', 'intro']): judged fail by independent judge (opus): No part defines `suggested_fix`; rationale only notes that no source asks a stale-test verdict to say what the test should now assert. No rule or part carries the definition.
- L2.80: Lossless failure: "No source requires a stale-test verdict to carry the new assertion, and the name of that disposition is open." (moved to ['intro', 'rationale', 'every-failure-gets-one-disposition']): judged fail by independent judge (opus): rationale keeps that no source requires the new assertion. The statement that the disposition's name is open is not carried, since the artifact now names it the stale test. No rule or part carries it.
- L2.81: Lossless failure: "Playwright, *Retries*, *Trace viewer* and *Annotations*: https://playwright.dev/docs/test-retries, https://playwright.dev/docs/trace-viewer, https://playwright.dev/docs/test-annotations" (moved to references): judged fail by independent judge (opus): Lost: the Playwright *Annotations* page (test-annotations). references keeps Retries and Trace viewer but replaces Annotations with *Setting up CI*. No rule or part carries it.
- L2.82: Lossless failure: "Firebase Test Lab, *OutcomeSummary*, *Troubleshooting* and *Analyzing results*: https://firebase.google.com/docs/test-lab/reference/toolresults/rest/v1beta3/OutcomeSummary, https://firebase.google.com/docs/test-lab/troubleshooting?hl=en, https://firebase.google.com/docs/test-lab/android/analyzing-results" (moved to ['references', 'gather-failure-artifacts-before-classifying']): judged fail by independent judge (opus): Lost: the Firebase *OutcomeSummary* and *Analyzing results* pages; references keeps only *Troubleshooting*. gather-failure-artifacts-before-classifying cites no URL. No rule or part carries the two lost pages.
- L2.83: Lossless failure: "GitLab, *Unit test reports*: https://docs.gitlab.com/ci/testing/unit_test_reports/" (moved to ['gather-failure-artifacts-before-classifying', 'references']): judged fail by independent judge (opus): Lost: the GitLab *Unit test reports* page is no longer in references, and gather-failure-artifacts-before-classifying cites no URL. No rule or part carries it.
- L2.84: Lossless failure: "Buildkite Test Engine, *Flaky test management*: https://buildkite.com/docs/test-engine/flaky-test-management" (moved to ['references', 'flake-cites-same-code-history']): judged fail by independent judge (opus): Lost: the Buildkite Test Engine *Flaky test management* page. references cites a different Buildkite page (the Test Analytics changelog), and flake-cites-same-code-history cites no URL. No rule or part carries it.
- L2.85: Lossless failure: "Mozilla sheriffing: https://firefox-source-docs.mozilla.org/testing/sheriffed-intermittents/index.html, https://wiki.mozilla.org/Sheriffing/How_To/Intermittent_bugs, https://wiki.mozilla.org/Sheriffing/How_To/Treeherder" (moved to references): judged fail by independent judge (opus): Lost: the MozillaWiki Sheriffing/How_To/Treeherder page. references keeps sheriffed-intermittents and Intermittent_bugs but cites the different treeherder-try page. No rule or part carries it.
- L2.86: Lossless failure: "Firebase Test Lab gives each instrumentation test a report page with stack traces, logs and video." (moved to ['gather-failure-artifacts-before-classifying', 'triaging-a-failed-test', 'environment-verdict-checks-outside-causes']): judged fail by independent judge (opus): Lost: Firebase Test Lab's per-test report page with stack traces, logs and video. gather-failure-artifacts-before-classifying keeps the general evidence list, but triaging-a-failed-test and environment-verdict-checks-outside-causes cite Firebase only for inconclusive results and the status dashboard. No rule or part carries the report page.
- L2.87: Lossless failure: "Playwright's `test.fail` runs the test and complains if it passes." (moved to ['distinguish-broken-from-flaky-by-failure-pattern', 'triaging-a-failed-test']): judged fail by independent judge (opus): Lost: Playwright's `test.fail`, which runs the test and complains if it passes. distinguish-broken-from-flaky-by-failure-pattern does not mention it, and triaging-a-failed-test gives only pytest's strict xfail. No rule or part carries it.
- L2.88: Lossless failure: "Checks that each verdict's evidence states what was observed and where, apart from inference, with the log lines copied in; that a product-bug verdict names the actual and expected result and where it was seen; that a flake verdict cites same-revision history or a visible race; that an environment verdict cites a signal across unrelated tests or an infrastructure observation; and that a stale-test verdict rests on an intended behavior change and names what the test should assert now." (moved to ['intro', 'triaging-a-failed-test', 'rationale']): judged fail by independent judge (opus): Lost: 'where' each fact was observed; log lines copied into the verdict; an environment verdict citing a signal across unrelated tests; and a stale-test verdict naming what the test should now assert. rationale records the last two only as gaps. Partly carried: evidence-states-what-was-observed, bug-names-observed-misbehavior, flake-cites-same-code-history, environment-verdict-checks-outside-causes, stale-test-distinguished-by-intended-behavior-change, and examples (quoted log lines). No rule or part carries the lost items.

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

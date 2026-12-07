# Write brief: test-failure-triage

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage (existing topic, its current text in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/renames.json,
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
- every-failure-gets-one-disposition: contradicted (claims: every-failure-gets-one-disposition-prior, bp-gitlab-issue-for-each-failure, bp-gitlab-categorize-failure, ks-gitlab-scoped-labels-exclusive, bp-firefox-new-failures-all)
- disposition-from-fixed-set: contradicted (claims: disposition-from-fixed-set-prior, bp-gitlab-failure-labels, bp-gitlab-categorize-failure, bp-gitlab-investigating-default-label, bp-gitlab-broken-test-definition, bp-istqb-anomaly-may-be-other, ks-gitlab-scoped-labels-exclusive)
- never-force-a-verdict: supported (claims: bp-gitlab-investigating-default-label, bp-firefox-assumed-intermittent, ev-google-2016-dismissed-as-flaky, bp-gitlab-e2e-sporadic-ambiguous, ev-meta-all-tests-flaky)
- evidence-states-what-was-observed: contradicted (claims: evidence-states-what-was-observed-prior, bp-mozilla-separate-facts, bp-icd203-distinguish-information-judgment, ev-google-2016-dismissed-as-flaky)
- bug-names-observed-misbehavior: contradicted (claims: bug-names-observed-misbehavior-prior, bp-mozilla-observed-expected, bp-gitlab-bug-expected-actual, bp-istqb-defect-report-contents)
- flake-cites-history-or-race: supported (claims: pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky, bp-gitlab-e2e-sporadic-ambiguous, ks-gitlab-unhealthy-categories, ev-luo-root-causes)
- environment-cites-cross-test-signal: contradicted (claims: environment-cites-cross-test-signal-prior, bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition)
- spec-rot-names-new-assertion: unsupported (claims: spec-rot-names-new-assertion-prior, bp-gitlab-stale-test-definition, bp-gitlab-mention-breaking-mr)
- uncertain-names-missing-evidence: contradicted (claims: uncertain-names-missing-evidence-prior, bp-icd203-explain-uncertainty, bp-icd203-indicators, bp-mozilla-occasional-needs-more)
- high-confidence-needs-reproduction-and-mechanism: slot (claims: high-confidence-needs-reproduction-and-mechanism-prior, bp-icd203-explain-uncertainty, bp-mozilla-reproducibility, ev-eck-reproduction-hard)
- triage-changes-nothing: contradicted (claims: triage-changes-nothing-prior, bp-gitlab-issue-for-each-failure, bp-gitlab-findings-in-issue-note, bp-gitlab-retry-system-failure, pg-azure-resolution-manual, bp-chromium-sheriff-revert, bp-mozilla-retrigger-backout, bp-gitlab-results-decide-action)
- gather-failure-artifacts-before-classifying: supported (claims: ks-playwright-trace-first-retry, pg-playwright-ci-artifacts, bp-gitlab-e2e-screenshot-exception, bp-gitlab-e2e-frequency, bp-firefox-failure-history, bp-istqb-defect-report-contents, ks-chromium-luci-analysis, pg-android-orchestrator-isolates-crashes)
- rerun-on-same-revision-before-calling-flake: supported (claims: bp-firefox-confirm-failure, pg-firebase-retry-reproducible, pg-github-rerun-same-sha, pg-azure-flaky-definition, ks-surefire-rerun-flaky, pg-apple-retry-on-failure)
- pass-on-retry-does-not-clear-a-bug: supported (claims: pg-apple-retry-hides-product-problems, ev-lam-rerun-hides-bug, ev-luo-hide-real-bugs, ev-google-2017-production-nondeterminism, ev-eck-not-just-tests, ev-parry-not-ignored, ev-google-2016-three-in-a-row, ev-google-2017-one-sixth-production)
- find-the-change-that-introduced-the-failure: supported (claims: ks-git-bisect, ks-facf-flake-aware-bisect, bp-gitlab-e2e-first-occurrence, bp-gitlab-diff-versions, bp-mozilla-retrigger-backout, bp-chromium-sheriff-revert)
- named-triage-rotation-owns-failures: supported (claims: bp-gitlab-triage-owned-by-team, bp-chromium-sheriff-role, bp-firefox-sheriffs-triage-owner)
- separate-infrastructure-outcomes-from-test-failures: supported (claims: pg-firebase-inconclusive-infra, bp-gitlab-infra-not-test-specific, bp-gitlab-environment-definition, pg-bazel-infra-failure-file, bp-firefox-new-failures-all, ev-google-2017-size-rates, ev-lam-build-rate)
- stale-test-distinguished-by-intended-behavior-change: supported (claims: bp-gitlab-stale-test-definition, bp-gitlab-categorize-failure, bp-istqb-anomaly-may-be-other)
- distinguish-broken-from-flaky-by-failure-pattern: supported (claims: ks-playwright-flaky-status, ks-datadog-broken-test, ks-trunk-broken-over-flaky, ks-circleci-deterministic, ev-luo-always-pass-or-fail, bp-gitlab-e2e-frequency, ev-parry-rerun-may-not-expose)
- reproduce-in-the-failing-environment: supported (claims: ev-lam-ci-only-flaky, pg-chromium-replicate-bot, bp-gitlab-e2e-live-environment, pg-apple-ci-temporary-retry, pg-firebase-retry-reproducible, ev-parry-rerun-may-not-expose)
- verdict-states-confidence-and-its-basis: supported (claims: bp-icd203-explain-uncertainty, ev-meta-all-tests-flaky, ks-facf-flake-aware-bisect)
- record-flake-cause-category: supported (claims: ks-datadog-flaky-categories, ks-gitlab-unhealthy-categories, ev-luo-root-causes)
- known-failure-marked-expected-with-reason: supported (claims: pg-pytest-xfail-reason, pg-pytest-xfail-dangerous)
- broken-test-kept-apart-from-product-bug: new (claims: bp-gitlab-broken-test-definition, bp-gitlab-failure-labels, bp-istqb-anomaly-may-be-other, pg-pytest-flaky-definition)
- verdict-states-how-reproducible: new (claims: bp-mozilla-reproducibility, bp-mozilla-occasional-needs-more, bp-gitlab-e2e-frequency, pg-firebase-retry-reproducible)
- verdict-names-what-would-change-it: new (claims: bp-icd203-indicators, bp-icd203-explain-uncertainty)
- revert-the-culprit-first: new (claims: bp-chromiumos-revert-first, bp-chromium-sheriff-revert, bp-mozilla-retrigger-backout)
- time-box-solo-investigation: new (claims: bp-gitlab-timebox)

Second-check corrections, refuted (criteria 3 applies to these claims):
- bp-gitlab-issue-for-each-failure: refuted (quote-found yes, supports-claim partly); trust 68 -> 48; a rule citing it cannot carry MUST
- bp-gitlab-failure-labels: refuted (quote-found yes, supports-claim partly); trust 70 -> 50; a rule citing it cannot carry MUST
- bp-gitlab-investigating-default-label: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST
- bp-istqb-anomaly-may-be-other: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST
- ev-google-2016-dismissed-as-flaky: refuted (quote-found source-unreachable, supports-claim no); trust 66 -> 26; a rule citing it cannot carry MUST
- bp-istqb-defect-report-contents: refuted (quote-found yes, supports-claim partly); trust 70 -> 50; a rule citing it cannot carry MUST
- pg-firebase-retry-reproducible: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- bp-gitlab-e2e-subsequent-runs: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST
- bp-gitlab-environment-definition: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST
- bp-icd203-explain-uncertainty: refuted (quote-found yes, supports-claim partly); trust 64 -> 44; a rule citing it cannot carry MUST
- bp-icd203-indicators: refuted (quote-found yes, supports-claim partly); trust 58 -> 38; a rule citing it cannot carry MUST
- bp-mozilla-retrigger-backout: refuted (quote-found yes, supports-claim no); trust 62 -> 22; a rule citing it cannot carry MUST
- pg-pytest-flaky-definition: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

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

- **every-failure-gets-one-disposition** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitLab's triager makes sure every failure has an issue, deciding for each whether it is new or already reported, before investigating each one further. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-issue-for-each-failure`)
  - from: GitLab's pipeline triage process has the triager categorize each failure into one of a named set of classes before acting on it: a stale test, a bug in the test, a bug in the application code or a flaky test. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-categorize-failure`)
  - from: GitLab's scoped labels are mutually exclusive: a work item cannot carry two labels with the same key, so a failure:: classification holds exactly one value at a time. (GitLab Inc. (GitLab Docs); claim `ks-gitlab-scoped-labels-exclusive`)
  - from: Treeherder's new-failure classification covers every kind of task and every failure, infrastructure failures included. (Mozilla (Firefox Source Docs); claim `bp-firefox-new-failures-all`)
- **disposition-from-fixed-set** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitLab records the classification as one scoped failure label from a fixed list that includes a stale test due to an application change, a bug in the test, a flaky test, a test-environment failure, a bug in the application and an external-dependency failure. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-failure-labels`)
  - from: GitLab's pipeline triage process has the triager categorize each failure into one of a named set of classes before acting on it: a stale test, a bug in the test, a bug in the application code or a flaky test. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-categorize-failure`)
  - from: GitLab starts every failure under an 'investigating' label, a classification that holds the failure open until the evidence settles one of the substantive classes. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-investigating-default-label`)
  - from: GitLab keeps a bug in the test code itself as its own class, apart from a bug in the application. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-broken-test-definition`)
  - from: The ISTQB Foundation syllabus says a reported anomaly may turn out to be a real defect or something else, such as a false-positive result or a change request, and that defect management analyzes and classifies each before deciding a response. (ISTQB; claim `bp-istqb-anomaly-may-be-other`)
  - from: GitLab's scoped labels are mutually exclusive: a work item cannot carry two labels with the same key, so a failure:: classification holds exactly one value at a time. (GitLab Inc. (GitLab Docs); claim `ks-gitlab-scoped-labels-exclusive`)
- **evidence-states-what-was-observed** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Mozilla's bug-writing guidelines tell the reporter to keep facts (observations) clearly apart from speculation. (Mozilla (bugzilla.mozilla.org); claim `bp-mozilla-separate-facts`)
  - from: US Intelligence Community Directive 203 sets as an analytic standard that products clearly distinguish statements of underlying information from statements of assumption or judgment. (ODNI (dni.gov); claim `bp-icd203-distinguish-information-judgment`)
  - from: Google reports that developers sometimes dismiss a failure as flaky only to find later that it was a legitimate failure caused by the code, and that legitimate failures in flaky tests are commonly ignored. (Google Testing Blog; claim `ev-google-2016-dismissed-as-flaky`)
- **bug-names-observed-misbehavior** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Mozilla asks a bug report to describe precisely the observed (actual) result and the expected result. (Mozilla (bugzilla.mozilla.org); claim `bp-mozilla-observed-expected`)
  - from: For a bug in the application GitLab asks the triager to record the steps to reproduce and the expected and actual behaviour. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-bug-expected-actual`)
  - from: ISTQB lists what a defect report typically includes: identification of the test object and environment, a description enabling reproduction with the relevant logs, dumps, screenshots or recordings, and the expected and actual results. (ISTQB; claim `bp-istqb-defect-report-contents`)
- **environment-cites-cross-test-signal** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitLab separates job failures caused by infrastructure or orchestration, which are not related to any specific test and can fail a job before tests run, from test failures. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-infra-not-test-specific`)
  - from: Firebase Test Lab's troubleshooting guide says to retry a test in Test Lab to verify a failure is reproducible, to check the status dashboard for known outages, and recommends its flaky-attempts option to detect flaky behaviour. (Google; claim `pg-firebase-retry-reproducible`)
  - from: GitLab checks the test's subsequent runs, and closes a one-off environment issue if it does not recur. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-e2e-subsequent-runs`)
  - from: GitLab's test-environment class covers failures caused by factors outside the test's scope, such as environments, deployments or upstream dependencies. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-environment-definition`)
- **uncertain-names-missing-evidence** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: ICD 203 asks a judgment to state and explain its uncertainty and the analyst's confidence in its basis, and to note the causes of uncertainty such as knowledge gaps. (ODNI (dni.gov); claim `bp-icd203-explain-uncertainty`)
  - from: ICD 203 asks a judgment to identify the indicators that would change its uncertainty or alter the judgment itself. (ODNI (dni.gov); claim `bp-icd203-indicators`)
  - from: Mozilla requires more information when a bug reproduces only occasionally and not after specific steps; an intermittent report without it is not useful. (Mozilla (bugzilla.mozilla.org); claim `bp-mozilla-occasional-needs-more`)
- **triage-changes-nothing** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: GitLab's triager makes sure every failure has an issue, deciding for each whether it is new or already reported, before investigating each one further. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-issue-for-each-failure`)
  - from: GitLab's triager writes the findings into the failure's issue, so triage in its published process does act on the tracker rather than only classify. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-findings-in-issue-note`)
  - from: For a system failure such as a Docker or runner failure, GitLab's triager retries the job. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-retry-system-failure`)
  - from: Azure DevOps leaves resolution of a flaky test to manual analysis: creating a bug, or marking and unmarking the test flaky. (Microsoft Learn; claim `pg-azure-resolution-manual`)
  - from: Chromium sheriffs identify the culprit change and revert it where they can. (Chromium (chromium.googlesource.com); claim `bp-chromium-sheriff-revert`)
  - from: For a new failure Mozilla's sheriffs retrigger the job until they find the culprit revision and back it out. (Mozilla (MozillaWiki); claim `bp-mozilla-retrigger-backout`)
  - from: In GitLab's process the investigation comes first and its result decides what is done about the failure: classification precedes and determines the action. (GitLab Inc. (GitLab Handbook); claim `bp-gitlab-results-decide-action`)

## Leave out

- **spec-rot-names-new-assertion** (unsupported): leave it out of the guideline; it returns to the team as its own policy through the area's team-return file.
  - prior text: "This MUST hold: A **spec-rot** verdict carries a non-empty `suggested_fix` naming what the spec should assert now. A suggested_fix that restates the failure, or says the spec needs updating without saying to what, is a fail."

## Slots

- **high-confidence-needs-reproduction-and-mechanism** (slot `confidence-scale`): declare `confidence-scale` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: ICD 203 asks a judgment to state and explain its uncertainty and the analyst's confidence in its basis, and to note the causes of uncertainty such as knowledge gaps. (ODNI (dni.gov); claim `bp-icd203-explain-uncertainty`)
  - from: Mozilla asks a report to say whether the bug reproduces at will, occasionally or not at all. (Mozilla (bugzilla.mozilla.org); claim `bp-mozilla-reproducibility`)
  - from: Eck et al. report that developers' main challenges with flaky tests are reproducing the flaky behaviour and identifying its cause. (ACM (arXiv preprint 1907.01466, ar5iv rendering); claim `ev-eck-reproduction-hard`)
  - the old value, which returns as the team's setting: "This MUST hold: `confidence` is 1-10. A 9 or 10 appears only where the evidence describes an actual reproduction *and* states the mechanism."

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `rules.md`, `flake-cites-same-code-history` (the guideline's only MUST), and its line in `a-build-must-establish.md`: the rule requires "the test's outcome history on unchanged code" and the build line "outcome history on unchanged code". Read literally, a verdict citing a history of nothing but failures on one revision meets that check. The cited claims define a flake by *differing* outcomes on unchanged code: a pass and a fail on the same commit (`pg-azure-flaky-definition`, `ks-circleci-flaky-same-commit`, `ks-buildkite-same-sha`, `ks-trunk-same-commit-detection`, `ks-develocity-flaky-single-build`, `ev-google-2016-flaky-rate`), and a pass after a failed first run (`ks-playwright-flaky-status`, `ks-surefire-rerun-flaky`). research.md holds the MUST on that definitional ground alone. The "such as" examples imply that reading, but they do not bind it, so the MUST does not give a clear PASS/FAIL (behavioral-requirements, must-be-independently-testable). Fix: make the rule require history on unchanged code that shows the test both failing and passing, such as a pass on retry or a failure and a pass on the same revision, and keep the strength, the intermittent clause and the citation as they are. Change the build line to "each flake verdict cites a failure and a pass of the test on unchanged code".
- R1.2: `a-build-must-establish.md`: four lines drop part of the rule they stand for, so a build can pass the line while it breaks the rule. All four instances:
    - `disposition-from-fixed-set`: the line keeps only "a bug in the test code is a class apart from a product bug". It drops what the rule says the set must cover: a product bug, a bug in the test, a stale test, a flake, an environment fault, and a value that holds the failure open while it is investigated.
    - `evidence-states-what-was-observed`: the line drops "the test object and environment", which the rule requires the verdict to state.
    - `bug-names-observed-misbehavior`: the line drops "the test object", leaving only the environment.
    - `verdict-states-how-reproducible`: the line drops "how often it has failed in its recent runs".
    Fix: add the missing part to each line.
- R1.3: `what-a-reviewer-looks-for.md`: two checks disagree with their rules.
    - Environment: the environment-verdict check lists "a status page, a retry in that environment or the runs that followed". `environment-verdict-checks-outside-causes` does not list a retry in that environment as evidence of an outside cause. A same-environment retry is the flake/reproducibility signal of `rerun-on-same-revision-before-calling-flake`. The check also omits the rule's first example, "a failure not related to any specific test".
    - Product bug: the product-bug check ("names the actual and expected result and where it was seen") omits the steps that reproduce it, which `bug-names-observed-misbehavior` requires.
    Fix: change the environment examples to the rule's (a failure not tied to one test, a status-dashboard outage, subsequent runs passing once the environment recovered), and add "and the steps that reproduce it" to the product-bug check.

Disputes so far (disputes.md):

- run-3 L3.1–L3.4: "a race visible in the error" as an alternative basis for a flake verdict is not restored; the four lossless.json entries are `moved` with `revised`. Every definition the research read makes a flake only differing outcomes on unchanged code (pg-azure-flaky-definition, ks-playwright-flaky-status, ks-surefire-rerun-flaky, ks-develocity-flaky-single-build, ks-trunk-same-commit-detection, ks-buildkite-same-sha, ks-circleci-flaky-same-commit, ev-google-2016-flaky-rate), and research.md holds the rule at MUST on that definitional ground alone. bp-gitlab-e2e-sporadic-ambiguous says a sporadic failure may be application instability such as a race condition, not test flakiness, and ev-google-2017-production-nondeterminism and ev-eck-not-just-tests place such causes in production code; ks-gitlab-unhealthy-categories, ks-datadog-flaky-categories and ev-luo-root-causes only name races or concurrency as a cause of a test already known to be flaky, which record-flake-cause-category carries at MAY. No claim makes a visible race a basis for a flake verdict, so the MUST rule cannot carry it.

## Lossless entries failed before round 2

Each lossless.json entry below fails before any review. Fix the draft so its targets carry the sentence, or change the entry in this same turn (another `to`, `follows` for a rule the routing returned or replaced, `revised` naming the claim ids for a research-backed partial change, or `dropped` naming the claim ids for a removal), with the reason in disputes.md.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is never added uncovered: it is a `revised` entry naming the claims that support the new wording, or a `dropped` entry whose reason names the claims that refute it or leave it unsupported.

- "Checks that each verdict's evidence states what was observed and where, apart from inference, with the log lines copied in; that a product-bug verdict names the actual and expected result and where it was seen; that a flake verdict cites same-revision history or a visible race; that an environment verdict cites a signal across unrelated tests or an infrastructure observation; and that a stale-test verdict rests on an intended behavior change and names what the test should assert now." (moved to ['what-a-reviewer-looks-for', 'evidence-states-what-was-observed']): judged fail by independent judge (opus): The evidence, product-bug, flake (revision supported by the named claims) and stale-test checks are kept, the new assertion by the prior of spec-rot-names-new-assertion; but the environment check is weakened: the old one accepted only a signal across unrelated tests or an infrastructure observation, while what-a-reviewer-looks-for now also accepts the test's own subsequent runs passing, a single-test signal. No rule or part of the artifact carries the narrower check (environment-verdict-checks-outside-causes and its build line carry the widened one); only the prior of environment-cites-cross-test-signal, which the routing replaced, does, and the entry does not follow it.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- round-2 lossless "Checks that each verdict's evidence states what was observed and where, apart from inference, …" (its environment check): the narrower "signal across unrelated tests or an infrastructure observation" is not restored; the entry now `follows` environment-cites-cross-test-signal as well as spec-rot-names-new-assertion, and its `revised` reason names the claims. The routing replaced environment-cites-cross-test-signal from bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs and bp-gitlab-environment-definition; research.md finds that no source requires a cross-test signal and names Firebase's status dashboard (pg-firebase-retry-reproducible) and GitLab's subsequent runs (bp-gitlab-e2e-subsequent-runs) as the checks a triager makes, so environment-verdict-checks-outside-causes and the reviewer check carry the research-backed wider check, and the narrower one left with the replaced rule's prior wording.

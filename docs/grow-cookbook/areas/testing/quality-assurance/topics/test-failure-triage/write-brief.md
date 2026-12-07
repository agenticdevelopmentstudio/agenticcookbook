# Write brief: test-failure-triage

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/current.md)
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

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, `flake-cites-history-or-race` (and its lines in `a-build-must-establish.md` and `a-complete-review-must-establish.md`): the MUST rule accepts "a race visible in the error" as enough for a flake verdict, without same-code history. Its claims do not support that branch. Every definition it cites (pg-azure-flaky-definition, ev-google-2016-flaky-rate, ks-circleci-flaky-same-commit, ks-buildkite-same-sha, ks-trunk-same-commit-detection, ks-develocity-flaky-single-build, ks-playwright-flaky-status, ks-surefire-rerun-flaky) defines a flake as a pass and a fail on the same code. research.md holds the rule at MUST only "on definitional grounds: without that same-code evidence, a failure is not a flake by any of these definitions". The guideline's own Rationale says the same. One cited claim argues against the race branch: bp-gitlab-e2e-sporadic-ambiguous says race conditions may be application instability rather than test flakiness. ks-gitlab-unhealthy-categories and ev-luo-root-causes name race and concurrency as flake *causes*, which is what `record-flake-cause-category` records, not evidence that a failure is a flake. No other rule has this problem: it is the only MUST. Fix: drop the race alternative so the MUST requires the test's outcome history on unchanged code (a pass on retry, or a failure and a pass on the same revision). A race seen in the error can then feed the cause category. Update the build-bar and review-bar lines to match. If you rename the rule (for example to `flake-cites-same-code-history`), add the old name to renames.json.
- R1.2: `rules.md`, `uncertain-names-missing-evidence` and `verdict-states-confidence-and-its-basis`: two separate rules require the same practice. Every verdict, uncertain ones included, SHOULD state "the gaps that limit" its confidence. Every uncertain verdict SHOULD also name "the knowledge gaps that keep it open". For an uncertain verdict these are the same gaps, and both rules rest on the same claim, bp-icd203-explain-uncertainty ("note the causes of uncertainty such as knowledge gaps"). No other pair of rules overlaps this way: `verdict-names-what-would-change-it` asks for indicators rather than gaps, and `gather-failure-artifacts-before-classifying` and `verdict-states-how-reproducible` ask for different acts. Fix: merge them into one SHOULD rule. The narrower uncertain case binds as a carve-out: an uncertain verdict names the gaps that keep it open, such as the further information an occasional failure needs (bp-mozilla-occasional-needs-more). Then update both bars and record the merged-away name in renames.json.
- R1.3: Informative parts state claims the second check refuted with `supports-claim: no`, or that are not in the research, as fact. Every instance:
    - `triaging-a-failed-test.md` step 8: "Chromium and Mozilla sheriffs revert or back out the culprit". bp-mozilla-retrigger-backout was refuted: its quote sits under filing a security bug and covers only intermittent security failures, not new failures in general.
    - `what-a-reviewer-looks-for.md`, "Forced verdicts": "the error Mozilla and Google both record". ev-google-2016-dismissed-as-flaky was refuted (source unreachable, supports-claim no), and the guideline's own Rationale says that claim was not supported.
    - `rationale.md`, "Why classify first": "GitLab's, Mozilla's and Chromium's, all begin by sorting a failure into one of a few named classes". No research claim shows Chromium classifying failures into named classes. Chromium's claims cover the sheriff role, reverting, replicating the bot, and LUCI clustering.
    Fix: credit the revert to Chromium alone (keep ChromiumOS's revert-first), credit the assumed-intermittent error to Mozilla alone (bp-firefox-assumed-intermittent), and drop Chromium from the classify-first sentence or name ISTQB, which the research does have.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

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

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: Signal across unrelated tests brought back with no claim behind it (source fidelity; criteria 2 and 5). To close the lossless items, this round restored the prior environment-cites-cross-test-signal wording and the old research's "many tests failing at once". Nothing in this research supports either. research.md says, under "Environment and infrastructure failures are kept apart": "No source requires that an environment verdict cite a signal across unrelated tests". What it supports at SHOULD is Firebase's status dashboard (pg-firebase-retry-reproducible) and GitLab's subsequent runs (bp-gitlab-e2e-subsequent-runs). The only claim with this wording is `environment-cites-cross-test-signal-prior`, and old text is never evidence. Every instance in the changed text:
    - `rules.md`, `separate-infrastructure-outcomes-from-test-failures`: "many unrelated tests failing at once". None of its seven claims says this. bp-gitlab-infra-not-test-specific says infrastructure failures are "not related to any specific test" and can fail a job before tests run. pg-bazel-infra-failure-file says infrastructure is not test-specific. pg-firebase-inconclusive-infra names canceled runs and infrastructure errors. bp-firefox-new-failures-all says classification covers infrastructure failures. ev-google-2017-size-rates and ev-lam-build-rate give flake rates.
    - `rules.md`, `environment-verdict-checks-outside-causes`: "failures of unrelated tests in the same window". None of its four claims (bp-gitlab-infra-not-test-specific, pg-firebase-retry-reproducible, bp-gitlab-e2e-subsequent-runs, bp-gitlab-environment-definition) names such a check.
    - `a-build-must-establish.md`: the lines for both rules ("many unrelated tests failing at once"; "a signal across unrelated tests").
    - `triaging-a-failed-test.md` step 7, **Environment fault**: "many unrelated tests failing at once, a canceled run or an infrastructure error point here". The canceled run and the infrastructure error are supported (pg-firebase-inconclusive-infra). The unrelated tests are not.
    - `what-a-reviewer-looks-for.md`, "What each verdict cites": "that an environment verdict cites a signal across unrelated tests or an infrastructure observation". This is the prior rule's check.
    - `rationale.md`, "Prior rules": "The research supports a SHOULD for an environment verdict citing a signal across tests". This contradicts research.md, quoted above.
    - `rationale.md`, "Gaps": the sentence was changed from "no source requires an environment verdict to cite a signal across unrelated tests" to "no source makes a signal across unrelated tests the only ground for an environment verdict". The new wording implies a source accepts the signal as one ground, and none does.
    Fix:
    - Drop "many unrelated tests failing at once" from the rule, its build line and step 7.
    - Drop "failures of unrelated tests in the same window" from `environment-verdict-checks-outside-causes` and its build line.
    - Make the reviewer check "an environment verdict cites a check outside the test, such as a status page, a retry in that environment or subsequent runs".
    - Make "Prior rules" say the research supports a SHOULD for an environment verdict citing a check outside the test, such as a status dashboard or subsequent runs, and that no source asks for a signal across unrelated tests.
    - Restore the Gaps sentence to "no source requires …".
    - Account for the lost text in disputes.md as in no claim (L2.29, L2.48, L2.60, L2.71, L2.88).
    - The uncertain example in Examples, which names other tests on the runner as what would change it, is an illustration of one verdict's own indicators and can stay.
- R3.2: Informative text changed this round states more than, or the reverse of, the research. Every instance:
    - `rationale.md`, "Why flaky is not harmless": "once failures are ignored developers trust test output less" reverses ev-eck-trust-erodes. The claim says flaky tests make developers trust test output less and *therefore* start disregarding it, potentially ignoring an actual failure. Fix: "flaky failures make developers trust test output less and start disregarding it, so a real failure can be ignored (Eck et al.)".
    - `triaging-a-failed-test.md` step 5: "a few reruns can miss a flake whose chance of changing outcome is low". ev-parry-rerun-may-not-expose says only that a rerun may fail for the same reason each time and never expose the flaky outcome. No claim ties the miss to a low probability or to the number of reruns. Fix: "a rerun can fail for the same reason each time and never expose the flaky outcome". Keep the first half ("Continued failure leaves it either a deterministic failure or a flake that did not show"), which the claim supports.
    - `rationale.md`, "Gaps": "Whether a flake disposition also opens an investigation of the product code, or leaves that to the flaky-test lifecycle, is open". The research records no such question (research.json `open_questions` is empty), and owner-list.md has no open questions, so the text declares an open question nobody routed.
    - `rationale.md`, "Gaps": "No source found treats an agent as the triager; every procedure read assigns triage to people or to tools that label flakiness". research.json's limitations record each absence they report ("the absence is recorded, not inferred"), and this one is not among them. Neither is research.md.
    Fix: reword the first two instances to their claims as above. Drop the two Gaps sentences and account for them (L2.33, L2.34, L2.58) in disputes.md as not in the research.

Disputes so far (disputes.md):

- L2.1: the first half is carried (every-failure-gets-one-disposition and its build line); "no disposition names a failure outside it" is the prior rule's text (every-failure-gets-one-disposition-prior), and no research claim covers it, so it cannot be added.
- L2.2: the bar line of spec-rot-names-new-assertion, a prior rule the routing returned unsupported; no claim asks a stale-test verdict to name what the test should assert now (Rationale, Gaps).
- L2.3: the bar line of high-confidence-needs-reproduction-and-mechanism, replaced by confidence-on-team-scale; no claim sets a 1-10 scale or ties 9 and 10 to reproduction and mechanism, so the scale is the `confidence-scale` slot.
- L2.4: the bar line of triage-changes-nothing, replaced by disposition-decides-the-action; the research found against it (bp-gitlab-findings-in-issue-note, bp-chromium-sheriff-revert, pg-azure-resolution-manual).
- L2.5: the MUST list of rules that were replaced, renamed or returned; only flake-cites-same-code-history carries MUST under the claims, and its line is in the review bar.
- L2.12: no rule is kept as the owner's text any more, so there are no such rules whose terms need defining.
- L2.14: "site" is a term only the replaced environment-cites-cross-test-signal used; no rule uses it and no claim defines it.
- L2.16: Labuschagne et al. is not in the research; no claim covers its figures.
- L2.17: carried reworded in Rationale ("Why classify first"); Treeherder's fixed outcome list beyond its classification of every new failure is not in any claim (bp-firefox-new-failures-all).
- L2.18: Luo et al.'s 4.56% Google TAP figure is not in the research; no claim covers it.
- L2.19: carried for Mozilla, ISTQB and ICD 203; "Chromium and Mozilla both have the triager copy the failure lines" and Software Engineering at Google are in no claim.
- L2.20: Agans's rules and Wheeler's review are not in the research.
- L2.21: carried with Parry et al. (ev-parry-rerun-may-not-expose), GitLab's investigating label, Datadog's unknown category and Meta; Luo et al. as its source and Treeherder's "not classified" are in no claim.
- L2.22: carried for a passing rerun hiding a bug (ev-lam-rerun-hides-bug, ev-luo-hide-real-bugs) and eroded trust (Eck et al.); the 24% and 94% fix figures and "rerunning only delays the root cause" are in no claim.
- L2.25: carried for Google's size rates (ev-google-2017-size-rates); "because they use more infrastructure" and Gruber et al.'s 28% are in no claim.
- L2.26: carried with GitLab's stale-test definition (bp-gitlab-stale-test-definition); the "expected to change only when behavior is meant to change" wording and Jest's snapshot warning are in no claim.
- L2.28: no rule is kept as the owner's text and no question is left to the owner; the Rationale's "Prior rules" paragraph says the prior rules were not kept and why.
- L2.29: carried in "Prior rules"; Gruber et al. is not in the research.
- L2.32: carried reworded in "Prior rules"; "disabling tests" is in no claim, and whether triage changes nothing is no longer open: the research found against it (bp-gitlab-findings-in-issue-note) and disposition-decides-the-action replaced it.
- L2.35: pytest-rerunfailures is not in the research.
- L2.36: Gradle's test-retry plugin is not in the research.
- L2.37: Apple's *Running tests and interpreting results* is not in the research; the Apple claims cite WWDC21.
- L2.38: Jest's *Snapshot testing* is not in the research.
- L2.39: the Treeherder failure_classification.json fixture is not in the research.
- L2.40: Chromium's *Handling a failing test* and *Gardener* pages are not in the research; the Chromium claims cite sheriff.md, breakages-and-flakes and gtest_flake_tips.
- L2.41: the research read Luo et al. at the vanderbilt URL, which References keeps; the mir.cs.illinois.edu URL was not read.
- L2.42: Labuschagne et al. is not in the research.
- L2.43: the research read Parry et al. at o-parry.github.io as TOSEM 2021, which References keeps; the eprints URL and the 2022 dating were not read.
- L2.44: Software Engineering at Google is not in the research.
- L2.45: Agans's *Debugging* (Wheeler's review) is not in the research.
- L2.46: the second half of the same Wheeler reference as L2.45; not in the research.
- L2.47: the rule keeps this sentence, ending in a full stop before its citation; the old claim ids (bp-rerun-same-code-separates-flake and the rest) are not in this research and cannot be cited.
- L2.48: the rule keeps the canceled run, the infrastructure error and many unrelated tests failing at once; the old claim ids (pg-firebase-inconclusive-vs-failure and the rest) are not in this research and cannot be cited.
- L2.49: carried for Mozilla's sheriffs (bp-firefox-sheriffs-triage-owner) and Chromium's culprit identification (bp-chromium-sheriff-revert) in how-to step 1; Chromium's gardener and Buildkite Test Engine notifying a team are in no claim.
- L2.50: carried as "Copy the relevant log lines into the record" (bp-istqb-defect-report-contents); "since logs are eventually deleted" is in no claim.
- L2.52: carried for the trace's log, source, network, errors and console (ks-playwright-trace-first-retry); locators, a DOM snapshot per action and a screencast are in no claim.
- L2.53: Xcode's test report and Insights are in no claim.
- L2.54: carried for GitLab's frequency and screenshot (bp-gitlab-e2e-frequency, bp-gitlab-e2e-screenshot-exception); the 14-day default-branch view and the newly-failed list against the target branch are in no claim.
- L2.56: carried for the same SHA and ref with debug logging (pg-github-rerun-same-sha); "only the failed jobs" is in no claim.
- L2.57: carried for Xcode's repetition modes and retry on failure (pg-apple-retry-on-failure) and Surefire's flaky count (ks-surefire-rerun-flaky); the until-first-failure and fixed-count modes, pytest-rerunfailures and Gradle's test-retry plugin are in no claim.
- L2.61: carried for Firebase's inconclusive outcome (pg-firebase-inconclusive-infra); Gradle's test-retry plugin stopping on too many failures is in no claim.
- L2.62: Jest snapshot regeneration and the snapshot-testing guideline are in no claim of this research.
- L2.63: carried in how-to step 8 as binary search with exit code 125 skipping an untestable commit (ks-git-bisect); "known good and known bad" and the run mode's script are in no claim.
- L2.64: carried for marking a known failure expected with a `reason` (pg-pytest-xfail-reason); the `raises` parameter is in no claim.
- L2.65: carried as Treeherder classifying every new failure (bp-firefox-new-failures-all); its value list and pinning many jobs to classify together are in no claim.
- L2.66: carried as broken taking precedence over flaky (ks-trunk-broken-over-flaky); the "healthy" label is in no claim.
- L2.67: carried as Meta asking how flaky a test is and its model not saying where a failure came from (ev-meta-all-tests-flaky); the score's definition and its reporting of an unconfident estimate are in no claim.
- L2.68: RootFinder diffing passing and failing logs is in no claim; the Lam et al. claims cover CI-only flakiness, hidden bugs and build rates.
- L2.69: carried in What a reviewer looks for; "the triage changed nothing outside its disposition" is the replaced triage-changes-nothing, which the research found against, so it reads "each action taken followed from the disposition".
- L2.77: "finding" is a term only the replaced prior rules used; no rule uses it.
- L2.78: "spec-rot" and "spec" are terms only the returned spec-rot-names-new-assertion used; the disposition is the stale test (bp-gitlab-stale-test-definition).
- L2.79: `suggested_fix` belongs only to the returned spec-rot-names-new-assertion, which no claim supports.
- L2.80: the first half is carried in Rationale, Gaps; the disposition's name is no longer open, since the research names it the stale test (bp-gitlab-stale-test-definition, bp-gitlab-failure-labels).
- L2.81: Playwright's trace-viewer and *Annotations* pages are not in the research; References keeps the trace-viewer-intro and Setting up CI pages the claims cite.
- L2.82: Firebase's *OutcomeSummary* and *Analyzing results* pages are not in the research; References keeps *Troubleshooting*, which the claims cite.
- L2.83: GitLab's *Unit test reports* page is not in the research.
- L2.84: Buildkite Test Engine's *Flaky test management* page is not in the research; ks-buildkite-same-sha cites the Test Analytics changelog, which References keeps.
- L2.85: carried for sheriffed-intermittents and Intermittent_bugs; the MozillaWiki Sheriffing/How_To/Treeherder page is not in the research.
- L2.86: Firebase Test Lab's per-test report page with stack traces, logs and video is in no claim.
- L2.87: Playwright's `test.fail` is in no claim.
- L2.88: carried in What a reviewer looks for, with "where" and copied log lines now in evidence-states-what-was-observed (bp-istqb-defect-report-contents) and the cross-test signal in environment-verdict-checks-outside-causes; "or a visible race" was removed from the flake MUST in round 1 (R1.1), and "names what the test should assert now" is in no claim.

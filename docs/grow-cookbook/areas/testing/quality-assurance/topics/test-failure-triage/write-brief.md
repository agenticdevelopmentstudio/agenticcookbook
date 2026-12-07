# Write brief: test-failure-triage

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/test-failure-triage/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/test-failure-triage/routing.md (what the rules settled; below).
cookr, run exactly as: /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/.venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>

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

- R1.1: `rules.md`, `broken-test-kept-apart-from-product-bug` against `disposition-from-fixed-set`: an unmerged overlap (criteria 5). `disposition-from-fixed-set` already requires a fixed set whose classes cover "a product bug, a bug in the test, …", and with `every-failure-gets-one-disposition` (one class at a time) that already keeps a bug in the test apart from a product bug. `broken-test-kept-apart-from-product-bug` requires the same practice again: a failure caused by the test code gets "a disposition of its own, kept apart from a bug in the application". Both cite `bp-gitlab-broken-test-definition`, `bp-gitlab-failure-labels` and `bp-istqb-anomaly-may-be-other`, and the research marked it `new` only because the old set had no such class ("The listed set of dispositions has no such class"). The rewritten set now includes that class. I checked every other pair that touches a disposition: `stale-test-distinguished-by-intended-behavior-change`, `separate-infrastructure-outcomes-from-test-failures`, `never-force-a-verdict` and `distinguish-broken-from-flaky-by-failure-pattern` each add a condition for when their class applies, so they are not duplicates. This pair is the only instance. Fix: merge `broken-test-kept-apart-from-product-bug` into `disposition-from-fixed-set` at SHOULD (both are SHOULD), for example by saying the set keeps a bug in the test code apart from a bug in the application. Keep the union of their citations. Add `"broken-test-kept-apart-from-product-bug": "disposition-from-fixed-set"` to renames.json and to `rule_aliases`. Remove its lines from `## A complete review must establish` and `## A build must establish`.
- R1.2: `rationale.md`, paragraph 1, the sentence "Treeherder, Firebase Test Lab and Trunk each ship a fixed set of outcomes, which is why every failure gets exactly one disposition from a fixed set.": this is the prior rationale's text, carried over word for word from current.md. It rested on the prior claim `ks-treeherder-classification-set`, which is not in this topic's research. No claim in research.json says Treeherder ships a fixed outcome set; its claims are `bp-firefox-regression-or-intermittent` and `bp-firefox-new-failures-all`. Firebase's claim (`pg-firebase-inconclusive-infra`) and Trunk's (`ks-trunk-broken-over-flaky`) are about other things. The sentence also states as settled ("which is why every failure gets exactly one disposition") two rules the research supports only at SHOULD (source fidelity). It is the only rationale sentence with no research behind it. Fix: delete it, or rest the point on the claims the paragraph already cites (GitLab's scoped label from a fixed list, `ks-gitlab-scoped-labels-exclusive`) without saying the practice is required.
- R1.3: `intro.md`, last line "A *finding* is one failure's triage verdict.": this definition is left over from the old text. It defined a term that only the retired owner's-text rules used (`triage-changes-nothing`: "No finding files…"). No rule or bar part uses "finding" now. The one remaining use, in how-to step 10 ("write the findings into the failure's issue"), means the triager's investigation notes, not the verdict, so the leftover definition contradicts it (completeness, cross-recipe consistency). Fix: delete the line.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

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

## Lost sentences in the draft before round 3

Each sentence below was in the topic at the base and is in the draft nowhere, and lossless.json accounts for none of them. Account for every one before the draft goes to review: carry it into a rule or part, or record it in lossless.json (a `moved` or `follows` entry, or, for a deliberate drop, a `dropped` entry whose reason names its evidence).

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is a `dropped` entry whose reason names the claims that refute it or leave it unsupported, never added uncovered.

- "This guideline covers how any team that tests a product triages a failed automated test: who triages it, what evidence is gathered first, which disposition the failure is given, what separates each disposition from the others, and how the verdict states its evidence and its confidence."

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L2.1: The lost part, "or a race in the error" as an alternative basis for a flake verdict, has no claim that can cover it. research.md holds the rule at MUST only on definitional grounds: every runner and CI vendor read defines a flake as a pass and a fail on the same code (pg-azure-flaky-definition, ks-playwright-flaky-status, ks-surefire-rerun-flaky, ks-develocity-flaky-single-build, ks-trunk-same-commit-detection, ks-buildkite-same-sha, ks-circleci-flaky-same-commit), and "without that same-code evidence, a failure is not a flake by any of these definitions". bp-gitlab-e2e-sporadic-ambiguous refutes a race as a basis: "Sporadic failures could mean test flakiness OR application instability (race conditions, timing issues)", so a race in the error may be a product bug. ks-gitlab-unhealthy-categories and ev-luo-root-causes only name races or concurrency as a cause category, which record-flake-cause-category carries at MAY. Adding the race to `flake-cites-same-code-history` would put an uncovered alternative into a MUST rule; the how-to's Flake line now says why a race does not stand in for same-code history.
- L2.9: The same lost part as L2.1, "or a race visible in the error", in the prior rule's full text; disputed on the same evidence (research.md's definitional MUST resting on same-code history alone, and bp-gitlab-e2e-sporadic-ambiguous, which says a sporadic race may be application instability). Everything else in the sentence is carried by `flake-cites-same-code-history`.
- L2.11: The same lost part as L2.1, "cite ... the race", in the how-to's Flake line; disputed on the same evidence. The how-to's Flake line now names the race and says, from bp-gitlab-e2e-sporadic-ambiguous, that it does not stand in for the same-code history.
- L2.12: Only its "or a visible race" part is disputed, on the evidence given for L2.1 (research.md's definitional MUST on same-code history; bp-gitlab-e2e-sporadic-ambiguous). The other two losses are restored: `evidence-states-what-was-observed` now requires a verdict to state what was observed and where, with the relevant log lines copied in, adding bp-istqb-defect-report-contents (test object and environment, relevant logs) to its citations at SHOULD, and the review focus and its build line say the same.

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "`flake-cites-history-or-race`: each flake verdict cites outcome history on unchanged code or a race in the error." (moved to ['flake-cites-same-code-history', 'a-build-must-establish']): judged fail by independent judge (opus): flake-cites-same-code-history and its build line keep that each flake verdict cites outcome history on unchanged code, but lose a race in the error as an alternative basis; no rule or part carries it as a basis (the how-to's Flake line now says a visible race does not stand in for that history).
- L3.2: Lossless failure: "**flake-cites-history-or-race**: A flake verdict MUST cite the test's outcome history on unchanged code, such as a pass on retry or both a failure and a pass on the same revision, or a race visible in the error; that a failure seems intermittent is not a flake verdict. (claims: pg-ci-flaky-same-code-history, pg-playwright-flaky-status, pg-surefire-flaky-counted, bp-rerun-same-code-separates-flake, ks-luo-flaky-root-causes, ks-datadog-flaky-categories)" (moved to ['flake-cites-same-code-history']): judged fail by independent judge (opus): flake-cites-same-code-history keeps the MUST, the same-code history and its examples and that seeming intermittent is not a flake verdict, but loses a race visible in the error as an alternative basis; no rule or part carries it (the how-to's Flake line says a race does not stand in for that history, and record-flake-cause-category's concurrency is a MAY label, not a basis).
- L3.3: Lossless failure: "**Flake**: the outcome differs on unchanged code; cite the history or the race." (moved to ['triaging-a-failed-test']): judged fail by independent judge (opus): The how-to's Flake line keeps that the outcome differs on unchanged code and to cite that history, but loses citing the race as an alternative basis; no rule or part carries it (the line now says a visible race does not stand in for that history).
- L3.4: Lossless failure: "Checks that each verdict's evidence states what was observed and where, apart from inference, with the log lines copied in; that a product-bug verdict names the actual and expected result and where it was seen; that a flake verdict cites same-revision history or a visible race; that an environment verdict cites a signal across unrelated tests or an infrastructure observation; and that a stale-test verdict rests on an intended behavior change and names what the test should assert now." (moved to ['what-a-reviewer-looks-for', 'evidence-states-what-was-observed']): judged fail by independent judge (opus): what-a-reviewer-looks-for keeps the evidence, product-bug, environment (as a check outside the test) and stale-test checks, and the prior quote of spec-rot-names-new-assertion carries naming the new assertion, but the flake check loses a visible race as an alternative basis; no rule or part carries it (the reviewer part now says a flake must not rest on a race alone).

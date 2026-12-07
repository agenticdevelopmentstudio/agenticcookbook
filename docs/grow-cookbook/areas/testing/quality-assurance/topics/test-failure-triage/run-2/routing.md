# Routing: test-failure-triage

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

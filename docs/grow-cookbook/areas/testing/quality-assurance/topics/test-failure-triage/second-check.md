## bp-gitlab-issue-for-each-failure
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: WebFetch on the rendered handbook page returned only navigation, so I checked the page's handbook source markdown. The quote is there word for word, but it only says every failure gets an issue and its status is communicated. The "new or already reported, before investigating" part comes from a different sentence ("identify whether each one is new or old"), not from this quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 68 -> 48; a rule citing it cannot carry MUST

## bp-gitlab-categorize-failure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word, with the same four classes. I checked it against the page's handbook source because the rendered page came back as navigation only.

## ks-gitlab-scoped-labels-exclusive
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word. The page also says adding a label with the same key replaces the old one, which backs the "exactly one value" inference.

## bp-firefox-new-failures-all
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word. The page treats NEW as an annotation in the failure summary rather than strictly a classification, though it ties into the "new failure not classified" classification value.

## bp-gitlab-failure-labels
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is only the stale-test label line. The page does list failure::stale-test, broken-test, flaky-test, test-environment, bug and external-dependency, plus investigating, but the quote does not back the full list or the one-label-per-failure claim.
- correction: refuted (quote-found yes, supports-claim partly); trust 70 -> 50; a rule citing it cannot carry MUST

## bp-gitlab-investigating-default-label
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The source says only "Default label to apply at the start of investigation." The claim's "holds the failure open until the evidence settles one of the substantive classes" is the researcher's own reading, not what the source says.
- correction: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

## bp-gitlab-broken-test-definition
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word under the bug-in-the-test (failure::broken-test) class.

## bp-istqb-anomaly-may-be-other
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is word for word (Section 5.5). The claim's "analyzes and classifies each before deciding a response" comes from a later sentence in the same paragraph ("log the reported anomalies, analyze and classify them, decide on a suitable response"), not from the quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

## bp-mozilla-separate-facts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word.

## bp-icd203-distinguish-information-judgment
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word under analytic standard (3). The URL redirects through odni.gov to archive.dni.gov/files/documents/ICD/ICD-203.pdf.

## ev-google-2016-dismissed-as-flaky
- quote-found: source-unreachable
- supports-claim: no
- citation 1: unreachable
- result: refuted
- note: The page loaded, but both the plain and mobile (?m=1) fetches returned only the title and reader comments, with no article body, so I could not check the quote. The comments mention ignoring failures, but the article's own claim that legitimate failures are "commonly ignored" could not be checked either.
- correction: refuted (quote-found source-unreachable, supports-claim no); trust 66 -> 26; a rule citing it cannot carry MUST

## bp-mozilla-observed-expected
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word; the page bolds parts of it.

## bp-gitlab-bug-expected-actual
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the bug-in-the-application section (checked against the handbook source).

## bp-istqb-defect-report-contents
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only the "Expected results and actual results" item. The syllabus does also list the test object and test environment, and a description for reproduction with logs, dumps, screenshots or recordings, but the quote does not carry those items.
- correction: refuted (quote-found yes, supports-claim partly); trust 70 -> 50; a rule citing it cannot carry MUST

## bp-gitlab-infra-not-test-specific
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are word for word.

## pg-firebase-retry-reproducible
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote backs only the retry step. The status-dashboard check ("Check for known outages in the Firebase status dashboard") and the --num-flaky-test-attempts recommendation are elsewhere on the page and are not in the quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

## bp-gitlab-e2e-subsequent-runs
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is only a bold step heading (step 8), and the text under it says a later pass may mean the test or environment is flaky. "Close the issue if it does not recur" comes from a separate triage-actions table row ("Monitor and close issue if does not re-occur"), not from this quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 62 -> 42; a rule citing it cannot carry MUST

## bp-gitlab-environment-definition
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote does not name the examples; they are in the next sentence ("environments, deployment hang-ups, or upstream dependencies within GitLab's control"). The claim also drops the quote's limit "within a test environment under GitLab's control".
- correction: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

## bp-icd203-explain-uncertainty
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote is word for word under standard (2). "Note causes of uncertainty such as knowledge gaps" comes from a later sentence in the same standard, not from the quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 64 -> 44; a rule citing it cannot carry MUST

## bp-icd203-indicators
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only indicators that would alter levels of uncertainty. Indicators that "would alter judgments" is a separate sentence under standard (3).
- correction: refuted (quote-found yes, supports-claim partly); trust 58 -> 38; a rule citing it cannot carry MUST

## bp-mozilla-occasional-needs-more
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word, and its "must" matches the claim's "requires".

## bp-mozilla-reproducibility
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word, in the page's table.

## ev-eck-reproduction-hard
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the abstract of Eck, Palomba, Castelluccio and Bacchelli, "Understanding Flaky Tests: The Developer's Perspective" (ESEC/FSE '19).

## bp-gitlab-findings-in-issue-note
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word. Nearby sections use the variants "in a note in the failure issue" and "in a note in the bug issue about the failure".

## bp-gitlab-retry-system-failure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word.

## pg-azure-resolution-manual
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the benefits list.

## bp-chromium-sheriff-revert
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word. The next sentence says that when a revert is not feasible, sheriffs assign the bugs to owners.

## bp-mozilla-retrigger-backout
- quote-found: yes
- supports-claim: no
- citation 1: holds-quote
- result: refuted
- note: The quote is word for word, but it sits under "How to file a security bug". It applies to intermittent security failures (such as ASan), where the sheriff can choose a backout instead of filing a bug, not to new failures in general.
- correction: refuted (quote-found yes, supports-claim no); trust 62 -> 22; a rule citing it cannot carry MUST

## bp-gitlab-results-decide-action
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are word for word.

## pg-pytest-flaky-definition
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote backs only the system-state part, where the source says "Broadly speaking, a flaky test indicates...". The definition ("A 'flaky' test is one that exhibits intermittent or sporadic failure, that seems to have non-deterministic behaviour") is a separate sentence that is not in the quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

## bp-gitlab-e2e-frequency
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word under "Failure patterns" in step 3 (checked against the handbook source because the rendered page returned navigation only).

## bp-chromiumos-revert-first
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word, in bold. The surrounding text says a revert is "the preferred way to solve the breakage" and "a revert is always preferred over a forward fix".

## bp-gitlab-timebox
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word. The next sentence says "After that point, or whenever you feel out of ideas, we recommend asking for help", and the quote's "on your own" already implies working before help.

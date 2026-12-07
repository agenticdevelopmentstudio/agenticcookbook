
This section is informative; the two bars below hold the checklist, and this part covers the calls that take judgement.

- **Forced verdicts:** a flake or environment verdict resting on a failure that "looks intermittent", with no same-code history, status check or subsequent runs behind it, is the error Mozilla records: a real regression assumed intermittent.
- **Retry as clearance:** a verdict that closes a failure because it passed on retry, with nothing said about the product code, falls under `pass-on-retry-does-not-clear-a-bug`.
- **Test bug or product bug:** look at where the fault lies in the evidence; a wrong assertion or uncontrolled state in the test is a bug in the test, and a change the team meant to make is a stale test, not a product bug.
- **Observation and inference:** look for inferences written as observations, such as a cause stated as a fact with no log line, trace or rerun behind it.
- **Confidence:** compare each confidence with the team's `confidence-scale` and with what the verdict says it rests on and lacks.
- **What each verdict cites:** checks that each verdict's evidence states what was observed and where, apart from inference, with the log lines copied in; that a product-bug verdict names the actual and expected result and where it was seen; that a flake verdict cites same-revision history; that an environment verdict cites a signal across unrelated tests or an infrastructure observation; and that a stale-test verdict rests on an intended behavior change.
- **The steps before a verdict:** checks that the evidence was gathered and the test rerun on the same revision, in the failing environment, before a flake was called; that a pass on retry was not taken to clear the product; that a new failure's introducing change was sought; that someone is named to triage; and that each action taken followed from the disposition.


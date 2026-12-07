# Review: exploratory-testing-charters

## Findings

none

## Checked

- The changed review focus (`what-a-reviewer-looks-for.md`) now checks "how good the testing was, what was not tested and why the testing was good enough". This matches `clean-session-reports-coverage-and-gaps`, whose claims `ev-framing-tell-story` ("why what you did was good enough") and `ev-going-how-good` carry both parts.
- The changed rationale sentence on the new-charter rule matches `off-charter-ideas-become-new-charters`. The rule cites `ks-hend-temptations-new-charters` and `bp-gov-ideas-further-testing` ("note down ideas for further testing", GOV.UK), and its supported verdict names both.
- The changed rationale sentence on the documentation rule matches `treat-documentation-as-unconfirmed`. The rule cites `ev-bolton-docs-rumour` and `ks-htsm-challenge-claims` ("Challenge every claim"), and its supported verdict names both.
- The "unless obvious" carve-outs on the expected result and the steps follow the research. `bp-rst-steps-if-not-obvious` ("Provide steps to reproduce if those steps are not obvious") is named by `finding-gives-steps-to-reproduce`'s own verdict. `bp-rst-indicate-oracles` and `bp-rst-pedantic` are named by the contradicted verdict for `anomaly-carries-all-four-parts`. `report-anomaly-where-observed-expected` cites both. Under criterion 5, the merge binds the narrower carve-out.
- research.json has no claim that names curios. Its HTSM claims (`ks-htsm-patterns`, `-product-elements`, `-time`, `-challenge-claims`, `-cover-what-matters`) do not cover reporting, so neither can be carried.
- The verdict for `finding-gives-steps-to-reproduce` names no Microsoft claim. `ks-azure-action-log` backs `record-sessions-with-a-session-tool`. The verdict for `session-is-time-boxed` names `bp-gov-timebox-focus` and no Lyndsay claim. `ks-lyndsay-session-10-120` backs the session length only.
- `lossless.json` has the revised moved entries the disputes describe.
- `cookr validate` passed (reported by lint).

## Rulings

- L2.1: disputed-accepted — `bp-rst-indicate-oracles` and `bp-rst-pedantic` support leaving out an obvious expectation, and the contradicted `anomaly-carries-all-four-parts` was replaced from them. The merged rule binds the narrower carve-out. `pg-ctfl-defect-report-expected-actual` lists expected results only as typical report content.
- L2.2: disputed-accepted — `bp-rst-steps-if-not-obvious`, named by the rule's own supported verdict, makes the steps conditional on their not being obvious. The narrower carve-out binds.
- L2.3: disputed-accepted — the intro's carve-outs follow `bp-rst-steps-if-not-obvious`, `bp-rst-indicate-oracles` and `bp-rst-pedantic`, as in L2.1 and L2.2. The rest of the sentence is carried.
- L2.4: disputed-accepted — research.json holds no HTSM reporting claim and no curios claim, so neither can be carried. The rest is carried on the `ev-framing`/`ev-going` claims.
- L2.5: disputed-accepted — the steps rule's verdict names no Microsoft claim, and the time-box rule's verdict names GOV.UK, not Lyndsay. Naming them would misstate the sources.
- L2.6: fixed — the rationale now states the new-charter rule's sources (Hendrickson and GOV.UK) and the documentation rule's sources (Bolton and HTSM), matching the rules' current citations.
- L2.7: disputed-accepted — as L2.1.
- L2.8: disputed-accepted — as L2.2.
- L2.9: disputed-accepted — how-to step 8's carve-outs follow `bp-rst-indicate-oracles`, `bp-rst-pedantic` and `bp-rst-steps-if-not-obvious`, as in L2.1 and L2.2.
- L2.10: disputed-accepted — as L2.2.
- L2.11: fixed — the review focus again checks why the testing was good enough.

## Lint

/lint-artifact on `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters` (v1.0.1, run with cookr as the prompt gives it; `cookr validate` passed):
- Shared checks FM-01 to FM-13 and FM-11a: all pass.
- Guideline checks GF-01 to GF-04: all pass. GF-04 passes because guideline-formatting does not require a `## Compliance` section, and the review-bar and build-bar parts are present.
- Named guideline-formatting rules: all pass. They cover roled parts, scope and conformance before `## Rules`, informative parts marked, named rules citing research, both slots named by their rules, references marked informative, and Change History newest first with one dated row per version.
- Summary: Pass 31, Warn 0, Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass

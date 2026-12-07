# Review: exploratory-testing-charters

## Findings

- `rules.md`, rule `finding-gives-steps-to-reproduce`: the rule cites `bp-rst-steps-if-not-obvious` ("A report gives steps to reproduce when they are not obvious") but requires steps from every finding with no condition, so it does not follow from that claim at the strength it states. The routing names this claim for the replacement of the contradicted `anomaly-carries-all-four-parts`, and research.md gives "steps only if those steps are not obvious" as one reason that rule was contradicted. Its sibling rules keep their carve-outs: `finding-states-its-oracle` has "unless the problem is obvious" and `report-anomaly-where-what-expected-repeatable` has "except where that expectation is common knowledge". This is the only rule that drops the condition of a claim it cites. The matching lines repeat the unconditional wording: the `a-build-must-establish.md` line for `finding-gives-steps-to-reproduce`, step 8 of `running-a-chartered-session.md` ("the steps and data"), and the `what-a-reviewer-looks-for.md` Findings bullet ("steps too thin for someone else to reproduce"). Fix: add the carve-out to the rule, for example "A finding SHOULD give the steps that led to the problem, unless they are obvious, each described …", and carry the same condition into the build-bar line and step 8. The other way to fix it is to remove `bp-rst-steps-if-not-obvious` from the rule's citation.

## Checked

- Every one of the 40 named rules ends with exactly one `(claim: …)` or `(claims: …)` citation. Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim. I checked this with a script.
- Strength: the guideline has no MUST. Every SHOULD, SHOULD NOT and MAY is at or below the weakest claim it cites. The refuted claim `pg-ta-expected-results-noted` is cited by no rule, and the Rationale says why. No claim is listed under "citation dropped".
- Every `supported` and `new` verdict has a rule under its own name or under the name renames.json maps it to. Every claim those verdicts name is cited by some rule.
- Replace: each contradicted rule is rewritten from the claims routing.md names and keeps none of its prior wording.
  - `charter-names-scope-cap-focus-and-exclusions` is folded into the MAY slot rule `charter-may-carry-optional-contents`, with its fields moved to the `charter-optional-fields` slot. This matches research.md's MAY verdict.
  - `findings-stay-inside-charter` becomes `divert-to-important-off-charter-problem` at MAY, with `off-charter-work-logged-as-opportunity` at SHOULD.
  - `anomaly-carries-all-four-parts` becomes `report-anomaly-where-what-expected-repeatable` at SHOULD, keeping the common-knowledge carve-out.
  - `clean-pass-reports-coverage` is folded into `clean-session-reports-coverage-and-gaps` at SHOULD.
- Leave out: `session-has-hard-step-cap` and `stay-on-charter-origin` are absent, as routed, and the Rationale records that they return to the team.
- Slots: `charter-optional-fields` and `session-time-box-length` are declared in `## Slots` in the `` - `name`: … `` form. Each states its permitted set or range. Each is named by its rule, and neither rule fixes a value.
- Real splits and open questions: the owner list has none, and the text settles no split.
- Merges: renames.json maps each of the six merged-away or renamed names to a survivor that exists, at the lower strength. `charter-may-name-actor-purpose-setup-priority-and-references` (MAY, new) goes into the MAY slot rule. artifact.json `rule_aliases` matches renames.json. I found no unmerged overlap. `report-anomaly-where-what-expected-repeatable` and `no-vacuous-expected-result` are complementary: one requires the expectation, the other forbids a vacuous one, and both are SHOULD and worded alike. `repeatability-states-retry` covers whether reproduction was tried, while `report-anomaly-…` covers how often it reproduced.
- `## A build must establish` has exactly one line per named rule, 40 of them, and names nothing else. `cookr roles check` is ok, with 40 rules, no findings, and four skills compiled. `## A complete review must establish` lists every SHOULD, SHOULD NOT and MAY rule, plus both slot rules.
- Structure: intro, Rules, Slots, a how-to, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References and Change History. Every part has its role, and the informative parts are marked as informative.
- Frontmatter: `summary` is 150 characters and describes the new text. `tags` fit the content and `platforms` is `[]`. `related` holds the three UUIDs the intro links to (e2e-test-authoring, test-failure-triage and issue-tracking), and `references` matches the References section. Version, modified date and history are left for stage 5.
- Examples are consistent with the rules and slots. The example finding shows title, where, observed, expected, oracle, steps, evidence, environment, repeatability and other sightings. The example report shows coverage, gaps, how good the testing was, and the split between on-charter and opportunity time.

## Lint

lint-artifact v2.0.2 on `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters`, guideline type, checked against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`:

- FM-01 to FM-13 and FM-11a: PASS. This covers frontmatter, UUID, index entry, type, semver, required fields, license, copyright, dates, summary, H1, links resolving, Change History and the absence of placeholders.
- GF-01 to GF-03: PASS. This covers the summary after the H1, the structured guidance, and the RFC 2119 keywords.
- GF-04: WARN. There is no `## Compliance` section; the review-focus, review-bar and build-bar parts stand in for it.
- Summary: Pass 17 | Warn 1 | Fail 0. RESULT: CLEAN.
- `cookr validate` reports no finding for this artifact. The cookbook-wide failures it reports belong to the sibling topic `test-impact-analysis`, not this one.

lint: clean

verdict: fail

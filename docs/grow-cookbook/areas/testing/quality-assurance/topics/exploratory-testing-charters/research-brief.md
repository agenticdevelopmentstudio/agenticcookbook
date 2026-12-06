# Research brief: exploratory-testing-charters

- **Area:** `testing/quality-assurance`
- **Topic:** `exploratory-testing-charters` (existing topic, integrated once; this is a whole-topic re-run under the rules: every rule its `rules.md` holds now is verified)
- **Artifact:** `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** How-to / troubleshooting (intent Do; domain exploratory testing; method practitioner sources and published method guides).
- **Research bar:** How-to / troubleshooting, no escalation (owner approval 2026-11-24, Owner question 1). Any metric claim (a session length or a defect yield backed by a study) takes the *Statistical* bar of `cookbook/guidelines/researching/process/research-methodology-and-sources`.

## The topic

How exploratory testing is planned, run and reported so it finds what scripted tests miss and its results can be acted on: what a charter holds (mission, target areas, resources, the information sought, what to leave alone) and how one is written, how a session is bounded (time or step cap) and debriefed under session-based test management, and what each finding records (where it was seen, what was seen, what was expected, whether and how it repeats).

The cookbook states general practice for any team that tests a product, not myagenticteams-qa-team's: the adh `e2e/` and `e2e/live/` layout, the `@smoke` tag, the LoginCard selectors and the `page.route` mocks of adh sites, the hub path for exploratory reports and charters, the JSON output contracts (fenced blocks, fingerprints, field names the team's runner parses), the team's step budgets and the site registry stay in the team and are not researched (owner ruling, 2026-11-21). No finding, claim or rule names any of them.

**Not this topic's:**

- Scripted end-to-end specs are the sibling topic `e2e-test-authoring`'s; classifying a failed scripted test is `test-failure-triage`'s. This topic cites them where a finding becomes a spec or a triaged failure.
- Project issue tracking (what an issue records once a finding is filed) is `cookbook/guidelines/planning/project-management/issue-tracking`'s; cited, not restated.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the standards bodies and method owners: ISO/IEC/IEEE 29119 (its exploratory and experience-based testing parts), the ISTQB Foundation and Advanced syllabi, and the method's own authors and their sites (James Bach and Jonathan Bach on session-based test management, Michael Bolton, Elisabeth Hendrickson's *Explore It!*, Cem Kaner). Apple, Android and Windows have no bearing on this topic beyond any published guidance on exploratory testing of their apps; if none, say so in one line. Where a standard is paywalled, use its owner's own public summary or excerpt and say so in the claim's trust basis.

## Research questions (from the area plan, verbatim)

1. Best practice: how should exploratory testing be planned, run and reported so it finds what scripted tests miss and its results can be acted on?
2. Known solutions: how do session-based test management, charter templates (Elisabeth Hendrickson's "Explore ... with ... to discover ..."), test tours and heuristics such as SFDIPOT compare?
3. Platform guidelines: what do ISO/IEC/IEEE 29119 and the ISTQB syllabus say about exploratory and experience-based testing, and what do the method owners (James Bach, Jonathan Bach, Michael Bolton, Elisabeth Hendrickson) publish on charters and sessions?
4. The expert's view: what do exploratory testers say teams get wrong (exploring with no charter, no notes, reports that cannot be reproduced, treating it as ad hoc clicking), and what to do instead?
5. **Charter structure**: find the fields the method owners give a charter, and state what a charter holds and how one is written.
6. **Exploratory session time-boxing**: find how session-based test management bounds and debriefs a session, and state how a session is bounded (time or step cap) and what its debrief records.
7. **Exploratory anomaly reports**: find what the method owners and bug-report guidance require of a finding, and state the fields an exploratory finding records (where, what was seen, what was expected, whether it repeats).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (specifications, standards, the tool and platform owners' own
  documentation, the published studies themselves) come before secondary ones (practitioner articles, books);
  use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- This is a whole-topic re-run. The research verifies every rule the artifact holds now, listed below, each
  quoted **verbatim** from `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (only each rule's
  trailing citation list of the earlier research, `(claims: ...)`, is left off: those claim ids are not
  evidence and are replaced by this research). Each rule is a claim to check, never a source. Never restate
  or summarize a rule. The artifact's other parts (how-to, examples, review and build bars) restate these
  rules by name and hold no rule of their own. The earlier `research/` in the artifact folder is replaced by
  this research: never cite it, never copy a claim from it unchecked.
- Settle every verdict by `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`, in order:
  rule 2 (strength: `supported` only at the rule's stated keyword, MUST needing a source that requires it;
  `contradicted` when the sources support a lower strength or find against the rule, research.md saying
  which strength they support; `unsupported` only when no source speaks to the practice at all), rule 4
  (a value no source fixes, such as a number, cadence, scale or vocabulary: a `slot` verdict naming the
  kebab-case slot), then a real split only when all three of its conditions hold. No claim, finding, rule
  name or new rule carries a team's words: no team or specialist names, no team-specific setting.
- A rule the research does not support at its stated strength, or leaves to a slot, is recorded as its own
  `<rule-name>-prior` claim, `source_type` `prior cookbook text`, its one citation `title`
  `exploratory-testing-charters (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above owes at least one `new` verdict, unless a listed rule already covers it.
- `open_questions` holds exactly the `split` verdicts' questions, one each, and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/testing/quality-assurance/exploratory-testing-charters/rules.md` at `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, under the rules part's own subheading. The names are the artifact's own and are fixed from here on.


### What exploration looks for

1. **look-for-what-specs-cannot-anticipate** (SHOULD): "An exploratory session SHOULD aim at what the specification and the scripted tests do not cover, such as hidden behaviours, interactions between features and untested areas."
2. **treat-documentation-as-unconfirmed** (SHOULD): "A tester SHOULD treat what documentation says about the product as unconfirmed until the product itself has been tried."
3. **exploration-designs-runs-and-learns-together** (SHOULD): "Within a session the tester SHOULD design each next test from what the tests already run have shown about the product, rather than run a list of tests fixed before the session."
4. **use-product-element-heuristics-and-tours** (MAY): "A tester MAY choose what a session covers with a coverage heuristic, such as the product elements structure, function, data, interfaces, platform, operations and time, or with a tour, such as the landmark tour that visits the features drawing users in a shuffled order."

### Charters

5. **charter-states-target-resources-and-information-sought** (SHOULD): "A charter SHOULD state the target the session explores, the resources it brings to the target, and the information it seeks."
6. **charter-names-scope-cap-focus-and-exclusions** (SHOULD): "A charter SHOULD state the session's scope, its planned duration as the time the team is prepared to spend rather than an estimate or a step count, its focus areas in priority order with the features users rely on most ranked highest, and the areas the session leaves out of scope."
7. **charter-may-carry-optional-contents** (MAY): "A charter MAY also carry exit criteria, test ideas or techniques, entry criteria, the test environment, and limitations stating what the product must never do."
8. **charter-gives-direction-not-tests** (SHOULD): "A charter SHOULD give the session a direction without specifying the individual tests or test actions to run."
9. **charter-target-is-finishable** (SHOULD): "A charter SHOULD be focused enough that the tester can tell when its target has been explored."
10. **split-large-areas-into-focused-charters** (SHOULD): "An area too large for one charter SHOULD be covered by several charters, each focused on one area or one kind of problem."
11. **charters-framed-with-stakeholders** (SHOULD): "Charters SHOULD be framed with the stakeholders who will act on what the sessions find, aimed at the questions those stakeholders find most valuable."
12. **charter-set-kept-open** (SHOULD): "A team SHOULD treat its set of charters as incomplete and add to it as sessions raise new questions."

### Sessions

13. **session-is-time-boxed** (SHOULD): "A session SHOULD run as one uninterrupted block of chartered testing within a time box set before it starts."
14. **session-length-within-reported-range** (MAY): "A team MAY set a session's time box anywhere from about 10 to about 120 minutes, the range practitioners report."
15. **session-has-hard-step-cap** (MUST): "This MUST hold: Hard cap: 25 browser steps per pass."
16. **stay-on-charter-origin** (MUST): "This MUST hold: Stay on the site's own origin."
17. **abort-a-session-that-gets-nowhere** (MAY): "A tester who cannot make progress on a session's charter MAY abort the session and run a different one."
18. **session-is-debriefed** (SHOULD): "Each session SHOULD be followed by a short debrief between the tester and those who will use its results, covering what happened, what was achieved, what got in the way, what still needs doing, and how the tester feels about the work."
19. **dispatch-sessions-as-todo-charters** (MAY): "A team MAY dispatch a session as a to-do session sheet that carries its charter and leaves every other section for the tester to fill."

### Session records and off-charter work

20. **session-sheet-keeps-bugs-issues-and-notes** (SHOULD): "A session sheet SHOULD keep bugs (concerns about the product's quality), issues (questions or problems about the testing or the project) and notes (test ideas, risks, observations and anything else) in separate sections."
21. **session-sheet-records-steps-and-discoveries** (MAY): "A session sheet MAY record the steps the tester followed and the discoveries made."
22. **record-sessions-with-a-session-tool** (MAY): "A team MAY run sessions in a tool that files bugs from the session, records the actions that led to each, and exports a session report."
23. **off-charter-work-logged-as-opportunity** (SHOULD): "A session's record SHOULD report the time spent testing outside the charter as opportunity time, apart from the time spent on charter."
24. **off-charter-ideas-become-new-charters** (SHOULD): "An area that tempts the tester away from the charter SHOULD be noted as a charter for a later session."
25. **findings-stay-inside-charter** (MUST): "This MUST hold: Findings stay inside the charter's ranked focus areas and respect its "leave alone" rules; an anomaly in an excluded area is reported as out-of-charter rather than raised as a finding."

### What a finding records

26. **report-anomaly-where-what-expected-repeatable** (SHOULD): "Each finding SHOULD record where in the product it was seen, what was observed, what was expected instead, and how repeatable it was."
27. **anomaly-carries-all-four-parts** (MUST): "This MUST hold: Every reported anomaly carries all four parts: where (URL or path), what was seen, what was expected instead, and how repeatable it appeared. An anomaly missing the expectation is a fail — without it there is no claim of wrongness."
28. **finding-gives-steps-to-reproduce** (SHOULD): "A finding SHOULD give the steps that led to the problem, each described in enough detail for someone else to reproduce it, with any logs, screenshots or recordings captured."
29. **finding-records-environment** (SHOULD): "A finding SHOULD identify the test object and the environment it was tested in, such as the hardware, operating system and browser."
30. **repeatability-states-retry** (SHOULD): "A finding SHOULD state whether reproduction was tried and with what steps, and whether the problem reproduced at will, occasionally or not at all."
31. **occasional-finding-carries-more-information** (SHOULD): "A finding that reproduces only occasionally SHOULD carry more information than its steps, such as the other times it was seen and how often it appeared."
32. **one-problem-per-finding** (SHOULD): "Each finding SHOULD report one problem, with problems seen together reported as separate findings."

### How a finding is grounded

33. **finding-is-observed-not-inferred** (SHOULD, SHOULD NOT): "A finding SHOULD rest on behaviour observed in the product itself, with what was observed kept apart from any inference or speculation about it, and SHOULD NOT rest on an opinion or a document's statement alone."
34. **finding-states-its-oracle** (SHOULD): "A finding SHOULD say why the observed behaviour is a problem, naming its oracle, such as the specification, example, tool, preference or principle the product is inconsistent with, unless the problem is obvious."
35. **no-vacuous-expected-result** (SHOULD NOT): "A finding SHOULD NOT carry a vacuous or common-knowledge expected result, such as "the product should give the correct result" or "the product doesn't crash"."
36. **oracle-strength-may-be-stated** (MAY): "A finding MAY say how strong its oracle is, from authoritative to merely suggestive of a problem."
37. **check-for-duplicate-before-filing** (MAY): "Before filing a finding as a bug, the tester MAY search the existing bugs for one with a similar title."
38. **time-box-puzzling-bug-investigation** (MAY): "A tester MAY investigate a puzzling bug for no more than about ten minutes before checking in with a developer about it."

### Reporting a session

39. **clean-session-reports-coverage-and-gaps** (SHOULD): "A session's report SHOULD state, whether or not it found problems, what was covered and how the product was configured, operated and observed, what was not tested, and why the testing done was good enough."
40. **no-anomalies-said-plainly** (SHOULD): "A session that found no problem SHOULD say so explicitly in its report rather than return an empty result."
41. **clean-pass-reports-coverage** (MUST): "This MUST hold: A pass that found nothing says so plainly and reports the areas actually covered. Padding a clean pass with severity-free observations is a fail, and so is a silent empty result."

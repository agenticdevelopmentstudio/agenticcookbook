# Research brief: test-impact-analysis

- **Area:** `testing/quality-assurance`
- **Topic:** `test-impact-analysis` (existing topic, integrated once; this is a whole-topic re-run under the rules: every rule its `rules.md` holds now is verified)
- **Artifact:** `cookbook/guidelines/testing/quality-assurance/test-impact-analysis`
- **Base commit:** `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (`base.txt`)
- **Research type:** Technology / software (intent Decide; domain change-based test selection; method tool documentation, published industry studies and practitioner sources).
- **Research bar:** Technology / software, no escalation (owner approval 2026-11-24, Owner question 1). Any figure on selection recall, missed failures or time saved takes the *Statistical* bar of `cookbook/guidelines/researching/process/research-methodology-and-sources`: name the study, its sample, its measure and its result, and score it on that bar.

## The topic

How a team chooses which tests (or test targets) to run for a change so the run stays fast without missing a test the change breaks: the selection methods (build-graph affected-target queries, coverage-based mapping, path filters, predictive selection), how selection fails safe when a change cannot be mapped (a change of unknown reach selects everything), which changes always select everything (build config, dependencies, shared code), the periodic full run, and what evidence a selection decision records so it can be checked.

The cookbook states general practice for any team that tests a product, not myagenticteams-qa-team's: the adh `e2e/` and `e2e/live/` layout, the `@smoke` tag, the LoginCard selectors and the `page.route` mocks of adh sites, the hub path for exploratory reports and charters, the JSON output contracts (fenced blocks, fingerprints, field names the team's runner parses), the team's step budgets and the site registry stay in the team and are not researched (owner ruling, 2026-11-21). No finding, claim or rule names any of them.

**Not this topic's:**

- Excluding quarantined tests from the gating job is `cookbook/guidelines/testing/flaky-test-quarantine`'s (`must-exclude-quarantined-tests-from-gate`): selection by tag, not by change. Cited, not restated.
- How many tests a suite holds at each level is `cookbook/guidelines/planning/testing/test-pyramid`'s; how a failed selected test is classified is the sibling topic `test-failure-triage`'s.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the platforms are the build systems and CI owners that document change-based selection: Bazel (`bazel query rdeps`, target determinators), Nx and Turborepo (`affected`), Gradle (build cache, test selection plugins), Pants and Buck2, GitHub Actions path filters, GitLab `rules:changes`, Azure DevOps Test Impact Analysis (Microsoft), and the published selection systems (Meta's predictive test selection, Google's TAP, Launchable). Apple and Android have no bearing beyond what Xcode test plans and Gradle say on running a subset; say so in one line if nothing bears.

## Research questions (from the area plan, verbatim)

1. Best practice: how should a team choose which tests to run for a change so the run stays fast without missing a test the change breaks?
2. Known solutions: how do Bazel's and Nx's affected-target queries, Microsoft's Test Impact Analysis, Launchable, Meta's and Google's published predictive test selection, and coverage-based selection compare, and what does each miss?
3. Platform guidelines: what do the build and CI owners' guides (Bazel, Nx, Gradle, GitHub Actions path filters, Azure DevOps Test Impact Analysis) say about selecting tests by change and when to run everything?
4. The expert's view: what do build and test engineers say teams get wrong with test selection (trusting path filters alone, skipping tests on config or dependency changes, no periodic full run), and what to do instead?
5. **Fail-closed impact analysis**: find how selection tools behave when a change cannot be mapped to tests, and state the rule that a change of unknown reach selects every target; each figure on selection recall or saved time takes the *Statistical* bar.
6. **Impact analysis evidence**: find what selection tools record for each choice, and state what a test-selection decision cites (the changed files, the mapping that linked them to each target) so it can be checked.

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (specifications, standards, the tool and platform owners' own
  documentation, the published studies themselves) come before secondary ones (practitioner articles, books);
  use a secondary source only for what no primary source covers, and say so in the claim's trust basis.
- Score each claim 0-100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying the principles `cite-the-claim-not-the-document`, `independence-before-corroboration`,
  `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- This is a whole-topic re-run. The research verifies every rule the artifact holds now, listed below, each
  quoted **verbatim** from `cookbook/guidelines/testing/quality-assurance/test-impact-analysis/rules.md` at the cookbook base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8` (only each rule's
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
  `test-impact-analysis (rules.md)`, `author` `Agentic Developer Cookbook`, `publisher` `agenticcookbook`, `date` `n.d.`,
  `url` `git:f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/testing/quality-assurance/test-impact-analysis/rules.md`.
- Find what the topic is missing: practice the research finds that no rule covers. Give each a `new` verdict
  naming the kebab-case rule stage 3 will write and the strength its sources support. Each bold-named research
  question above owes at least one `new` verdict, unless a listed rule already covers it.
- `open_questions` holds exactly the `split` verdicts' questions, one each, and nothing else.

## The rules to verify

Each rule is quoted verbatim from `cookbook/guidelines/testing/quality-assurance/test-impact-analysis/rules.md` at `f7736c6943a7d03f4426f4cf02638d12b705ddf8`, under the rules part's own subheading. The names are the artifact's own and are fixed from here on.

1. **fail-closed-when-unsure** (SHOULD): "A selection that is unsure which tests a changed path can affect SHOULD include every test the path might affect, and every test when it cannot determine a change's reach at all, such as for a commit or a file type it cannot map, a checkout too shallow to diff, a diff that times out or a pipeline with no push to diff."
2. **each-selection-justified-by-diff** (MUST): "This MUST hold: Every included site is justified in the prose by a named path or hunk from the commit range. A site in the list with no stated reason is a fail."
3. **every-changed-path-accounted-for** (MUST): "This MUST hold: Every residue path handed to the analysis is accounted for: either attributed to sites, or named as unattributable with its candidate sites included anyway. A residue path that goes unmentioned is a fail."
4. **fail-closed-is-stated** (MUST): "This MUST hold: Fail-closed is visible in the output: where the analysis was unsure, the prose says so and the sites are included. An answer that narrows the list on a judgment call it does not state is a fail."
5. **reasoning-cites-diff-contents** (MUST): "This MUST hold: The reasoning cites the diff. A judgment resting only on commit messages, branch names, or file names without their contents is a fail."
6. **shared-inputs-select-everything** (SHOULD): "A change to an input that many tests share, and that the selection cannot trace to particular tests, SHOULD select every test that may use that input."
7. **select-by-dependency-graph-not-paths-alone** (SHOULD): "A selection SHOULD choose the tests that directly or indirectly depend on what changed, from the build's declared dependencies and inputs or from coverage recorded while the tests ran, rather than from path patterns alone."
8. **diff-against-a-known-good-base** (SHOULD): "A selection SHOULD compute what changed between two named revisions, taking as its base a known-good one such as the latest commit on the main branch whose CI run succeeded."
9. **select-from-every-changed-file** (SHOULD): "The list of changed files a selection works from SHOULD include every file that actually changed."
10. **decide-change-by-content** (MAY): "A selection MAY decide that a source file changed from a hash of its content rather than from its name or the commit metadata."
11. **always-select-new-changed-and-failing-tests** (SHOULD): "A selection SHOULD always include the tests that were added, changed, failed or flaky within a window the team states and records, whatever the change-based analysis selects."
12. **run-the-full-suite-periodically** (SHOULD): "A team that runs a selected subset SHOULD also run the full suite at some later point in its pipeline or on a schedule, such as before integrating, after merge, nightly or before release, so that every test is eventually run."
13. **batch-affected-runs** (MAY): "Where running every affected test for each change is infeasible, a team MAY batch consecutive changes and run together every test affected by the changes since the previous batch."
14. **map-a-separate-postsubmit-group** (MAY): "A team that maps changed paths to tests MAY map, besides the group that runs before a change is submitted, a separate group that runs after it is submitted."
15. **validate-selection-against-full-runs** (SHOULD): "Before relying on a selection, a team SHOULD compare it with full runs of the same changes and confirm that the full runs report no failure the selection missed."
16. **retrain-a-learned-selector** (SHOULD): "A team that selects tests with a learned model SHOULD retrain it, on a cadence the team states and records, on the test results of changes submitted since it was last trained."
17. **record-why-each-test-was-selected** (SHOULD): "A selection SHOULD record which tests it selected and which it did not, with the reason for each."
18. **log-each-fallback** (SHOULD): "A selection SHOULD log, for each run, whether it selected incrementally or fell back to a full computation."
19. **measure-selection-recall-and-savings** (SHOULD): "A team SHOULD measure, on its own change history, the share of test failures and faulty changes its selection still reports and the testing time or cost it saves."
20. **path-skipped-required-checks-resolve** (SHOULD): "Where a path filter can skip a workflow whose checks a pull request requires, the team SHOULD make sure those required checks still resolve, so a skipped workflow does not block the merge."

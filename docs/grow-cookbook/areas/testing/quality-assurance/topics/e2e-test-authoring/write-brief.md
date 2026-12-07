# Write brief: e2e-test-authoring

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/renames.json,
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
- write-deterministic-specs: supported (claims: pg-android-nondeterministic-is-flaky, ev-fowler-nondeterminism-useless, bp-pw-no-wait-for-timeout, bp-pw-tests-isolated, ev-google-nonhermetic-not-deterministic)
- e2e-wait-on-conditions-not-time: supported (claims: bp-pw-no-wait-for-timeout, ev-fowler-no-bare-sleeps, bp-cy-no-arbitrary-wait, ks-wdio-no-pause, ks-se-sleep-fails, pg-android-avoid-sleep)
- e2e-wait-for-a-condition: supported (claims: ks-pw-auto-wait-actionability, bp-pw-web-first-assertions-wait, bp-cy-wait-on-explicit-condition, pg-apple-wait-for-existence, pg-android-compose-wait-until, pg-android-uiautomator-built-in-wait, ev-fowler-no-bare-sleeps)
- e2e-register-long-running-work: supported (claims: pg-android-must-register-idling-resource, pg-android-espresso-unaware-of-other-async)
- e2e-no-mixed-waits: supported (claims: ks-se-no-mixed-waits)
- e2e-control-the-clock: supported (claims: ks-pw-clock-api, ev-fowler-wrap-the-clock)
- e2e-isolate-test-state: supported (claims: bp-pw-tests-isolated, bp-cy-run-independently, ks-se-any-order, ev-fowler-any-sequence)
- e2e-fresh-browser-session-per-test: supported (claims: ks-pw-browser-context-per-test, ks-cy-isolation-resets-context, ks-se-new-driver-per-test, ks-se-clean-known-state, bp-pw-tests-isolated)
- e2e-no-shared-test-data: supported (claims: ks-se-no-shared-data, bp-pw-tests-isolated)
- e2e-control-database-data: supported (claims: bp-pw-control-database-data, bp-cy-reseed-database)
- e2e-reset-state-before-each-test: supported (claims: bp-cy-clean-state-before, bp-cy-reseed-database, ks-se-clean-known-state, ev-fowler-rebuild-state)
- e2e-set-up-state-programmatically: supported (claims: bp-cy-programmatic-login, ks-se-state-via-api, ks-pw-api-login)
- e2e-fixtures-give-only-what-test-needs: supported (claims: ks-pw-fixtures-only-what-needed, ks-cy-fixture-repeatable)
- e2e-retries-surface-flakiness: supported (claims: ks-pw-retries-categorize-flaky, ks-cy-retries-detect-flakiness, ks-pw-no-retries-by-default)
- e2e-fix-flaky-tests: supported (claims: pg-android-fix-flaky-tests, ks-wdio-do-not-raise-rerun, ev-fowler-quarantine-then-fix)
- e2e-trace-on-ci-failure: supported (claims: bp-pw-trace-viewer-for-ci, bp-pw-trace-on-first-retry)
- e2e-test-what-the-user-sees: supported (claims: bp-pw-verify-end-user-behaviour, ev-tl-resemble-how-software-is-used, pg-apple-ui-test-as-a-person)
- e2e-locators-user-facing-first: supported (claims: bp-pw-user-facing-attributes, pg-pw-role-locators-like-assistive-tech, ks-tl-byrole-top-preference, pg-aria-accessibility-tree, bp-cy-contains-when-content-matters, ks-pw-no-css-xpath, ev-kcd-byrole-number-one)
- e2e-locate-by-test-id: supported (claims: ks-pw-test-id-resilient, bp-cy-data-attributes, pg-apple-accessibility-identifier, pg-ms-automationid-unique-among-siblings)
- e2e-compose-finders-over-semantics-tree: supported (claims: pg-android-compose-finders)
- e2e-scope-automation-id-by-container: supported (claims: pg-ms-automationid-needs-container)
- e2e-avoid-dom-structure-locators: supported (claims: ks-pw-no-css-xpath, bp-pw-dom-structure-fails, ks-wdio-resilient-selectors, ks-wdio-styling-selector-never, bp-cy-no-css-attribute-targets, ev-fowler-direct-html-is-brittle)
- e2e-prefer-unique-id-to-css-to-xpath: supported (claims: ks-se-id-preferred, ks-se-css-over-xpath)
- hermetic-specs-mock-the-api: supported (claims: bp-pw-network-api-guarantee-response, ks-pw-mock-network-har, ks-wdio-mock-responses, ks-se-mock-external-services)
- e2e-do-not-test-what-you-do-not-control: supported (claims: bp-pw-only-test-what-you-control, bp-cy-only-test-sites-you-control, ks-se-no-third-party-logins)
- e2e-hermetic-by-default-live-for-critical-paths: supported (claims: ks-cy-stub-the-rest, ks-cy-critical-paths-true-e2e, ks-cy-unstubbed-is-true-e2e, ev-google-nonhermetic-not-deterministic, ev-fowler-real-system-nondeterminism)
- e2e-live-environment-held-stable: supported (claims: bp-pw-control-database-data)
- e2e-select-live-specs-by-tag-or-project: supported (claims: ks-pw-tags-filter, ks-pw-projects-environments, ks-pw-env-var-switches-target)
- e2e-gate-live-specs-needing-secrets: supported (claims: pg-gh-fork-gets-no-secrets)
- no-credentials-or-real-user-data: supported (claims: pg-asvs-no-secrets-in-source, bp-cy-no-hardcoded-secrets, ks-pw-secrets-from-outside)
- e2e-credentials-from-environment: supported (claims: ks-pw-secrets-from-outside, bp-cy-secrets-in-ci-store, bp-cy-env-for-sensitive-values)
- e2e-env-file-git-ignored: supported (claims: ks-cy-env-json-gitignore, bp-cy-gitignore-secret-files)
- e2e-stored-auth-state-git-ignored: supported (claims: ks-pw-auth-dir-gitignore, ks-pw-auth-state-sensitive)
- e2e-secrets-kept-from-browser: supported (claims: bp-cy-no-hardcoded-secrets, bp-cy-env-for-sensitive-values)
- e2e-secrets-out-of-ci-logs: supported (claims: pg-gh-mask-sensitive-values, pg-gh-review-logs-for-secrets, pg-owasp-secrets-never-logged, ks-cy-assertions-log-values)
- e2e-no-secrets-in-session-id: supported (claims: ks-cy-session-id-no-secrets)
- e2e-synthetic-data-not-real-user-data: supported (claims: pg-ico-synthetic-data, ev-tw-production-data-hold, ev-tw-test-systems-less-protected)
- e2e-dedicated-test-accounts: supported (claims: ks-pw-account-per-worker, ks-pw-auth-state-sensitive, ks-se-no-third-party-logins)
- e2e-account-per-worker: supported (claims: ks-pw-account-per-worker, ks-pw-different-accounts-when-state-changes)
- e2e-standard-test-secrets: supported (claims: pg-owasp-standard-test-secrets)
- e2e-separate-production-secrets: supported (claims: pg-owasp-separate-production-secrets)
- e2e-page-objects-hold-no-assertions: supported (claims: ks-se-pom-no-assertions, ks-se-pom-page-loaded-check, ev-fowler-no-assertions-in-page-objects, ks-pw-pom-higher-level-api)
- e2e-do-not-repeat-lower-level-assertions: supported (claims: ev-vocke-no-repeat-lower-level, ev-vocke-push-tests-down)
- e2e-focus-on-what-lower-levels-miss: supported (claims: ev-google-larger-tests-cover-what-unit-tests-cannot, ev-vocke-push-tests-down)
- rationale-cites-assertion-source: supported (claims: pg-istqb-traceability)
- rationale-names-what-makes-assertion-correct: contradicted (claims: rationale-names-what-makes-assertion-correct-prior, pg-istqb-traceability)
- e2e-link-assertion-source-in-annotation: supported (claims: ks-pw-annotations-in-report)
- e2e-role-locator-with-accessible-name: new (claims: ks-pw-role-with-accessible-name, ev-kcd-byrole-number-one)
- e2e-no-positional-locators: new (claims: ks-pw-no-positional-locators)
- e2e-test-id-only-when-role-or-text-cannot-locate: new (claims: ks-tl-testid-last, ks-pw-test-id-when-no-role-or-text, bp-cy-contains-when-content-matters)
- e2e-use-retrying-assertions: new (claims: ks-wdio-no-manual-assertions, bp-pw-web-first-assertions-wait)
- e2e-lint-for-fixed-waits: new (claims: bp-cy-lint-fixed-waits)
- e2e-multiple-assertions-per-test: new (claims: bp-cy-multiple-assertions)
- e2e-ci-artifacts-treated-as-sensitive: new (claims: bp-pw-ci-artifacts-sensitive, ks-cy-assertions-log-values)
- e2e-one-secret-per-value: new (claims: pg-gh-no-structured-secrets)
- e2e-detect-secrets-before-commit: new (claims: pg-owasp-secrets-detection-before-commit)

Second-check corrections, refuted (criteria 3 applies to these claims):
- pg-istqb-traceability: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST
- ev-kcd-byrole-number-one: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- bp-cy-multiple-assertions: refuted (quote-found yes, supports-claim partly); trust 68 -> 48; a rule citing it cannot carry MUST
- bp-pw-ci-artifacts-sensitive: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- ks-cy-assertions-log-values: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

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

- **rationale-names-what-makes-assertion-correct** (contradicted): write it from the research claims below, at the strength research.md says they support; never the prior text.
  - from: Traceability between the test basis (requirements and other source documents) and test cases is established and maintained so coverage can be evaluated. (ISTQB; claim `pg-istqb-traceability`)

## Leave out

none

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R1.1: `rules.md`, strength rule (criteria 2 and 3: a rule stands at the strength of the weakest claim it cites; `strength-follows-evidence`: mandating sources give MUST). Two MUST NOT rules cite claims in recommending words, below a mandate: **e2e-wait-on-conditions-not-time** cites `bp-cy-no-arbitrary-wait` ("Anti-Pattern: Waiting for arbitrary time periods") and `ks-wdio-no-pause` ("using this is a bad idea"); **e2e-no-secrets-in-source** cites `bp-cy-no-hardcoded-secrets` ("Anti-Pattern: Hardcoding secrets in test files"). The rationale's "Those four are why the fixed-wait rule is a MUST NOT" counts an anti-pattern and a "bad idea" as prohibitions, while the same paragraph moves Selenium and Android to the SHOULD because they "recommend rather than forbid". One SHOULD rule has the same fault one step down: **e2e-synthetic-data-not-real-user-data** cites `pg-ico-synthetic-data` ("You should consider synthetic data"), and the guideline itself treats "consider" as MAY everywhere else (`e2e-detect-secrets-before-commit`, `e2e-separate-production-secrets`, and the `.env` claim behind `e2e-select-live-specs-by-tag-or-project`). Every other rule was checked and does not outrun its claims. Fix: keep each rule's strength and cite only claims that carry it. Cite `e2e-wait-on-conditions-not-time` as `(claims: bp-pw-no-wait-for-timeout, ev-fowler-no-bare-sleeps)` and move `bp-cy-no-arbitrary-wait` and `ks-wdio-no-pause` to the SHOULD `e2e-wait-for-a-condition`. Cite `e2e-no-secrets-in-source` as `(claim: pg-asvs-no-secrets-in-source)`; `bp-cy-no-hardcoded-secrets` is still cited by `e2e-secrets-kept-from-browser`. Drop `pg-ico-synthetic-data` from `e2e-synthetic-data-not-real-user-data`, which stays SHOULD on the two Thoughtworks claims. Update the rationale's sentences on these citations to match. (Lowering the three rules instead would also satisfy the strength rule.)
- R1.2: `rules.md`, **e2e-locators-user-facing-first** and **e2e-test-id-only-when-role-or-text-cannot-locate** (criterion 5, merge). Both rules require the same practice: a user-facing locator is chosen over a test id. The first rule now says a user-facing attribute is preferred "to every other kind of locator", which test ids are. The second rule states the same order and adds a narrower carve-out: a test id is used "where a change to its text should not fail the test" (`bp-cy-contains-when-content-matters`, `ks-pw-test-id-resilient`). As written, the two contradict each other: a spec that follows the carve-out and uses a test id where text could locate the element breaks `e2e-locators-user-facing-first`. Fix: merge them into one SHOULD rule under `e2e-locators-user-facing-first`. The merged rule prefers a user-facing attribute, role first, and allows a test id only where role or text cannot locate the element or where a change to its text ought not to fail the test, so the narrower carve-out binds. Its citation is the union of both rules' claims. Add `"e2e-test-id-only-when-role-or-text-cannot-locate": "e2e-locators-user-facing-first"` to `renames.json`. Remove the merged-away name from `a-build-must-establish.md` and `a-complete-review-must-establish.md` and from the rationale, and rewrite the build-bar line for `e2e-locators-user-facing-first` to include the carve-out.
- R1.3: `rationale.md`, the secrets paragraph and the traceability paragraph (completeness/consistency). Old rule names in the prose have been rewritten to their survivors, which leaves two sentences that make no sense. The first says "The rule was named `e2e-no-secrets-in-source`; ... so it is renamed `e2e-no-secrets-in-source`". The second says "The rule `rationale-cites-assertion-source`, which made it one, was contradicted by the research, and its replacement ... requires the same practice as `rationale-cites-assertion-source`". `draft.md` has the right names here (`no-credentials-or-real-user-data`, `rationale-names-what-makes-assertion-correct`), so the `rule_aliases` rewrite produced this on import. Fix: in both sentences, stop naming the old rule. Say that the secrets rule covers secrets only, with real user data left to `e2e-synthetic-data-not-real-user-data`, and that the contradicted MUST on traceability was replaced from the ISTQB claim and is one rule with `rationale-cites-assertion-source` at SHOULD. `renames.json` and `rule_aliases` already record the old names.
- R1.4: `intro.md` and `what-a-reviewer-looks-for.md` (behavioral-requirements, cross-part consistency). These parts state SHOULD NOT rules as absolute. `intro.md` says "never by the DOM structure", and `what-a-reviewer-looks-for.md` says "never by the DOM structure, a styling class or a position". Both describe `e2e-avoid-dom-structure-locators` and `e2e-no-positional-locators`, which are SHOULD NOT and which `e2e-prefer-unique-id-to-css-to-xpath` expects a spec to depart from when it falls back to a structural locator. Fix: replace "never" with "avoiding" or "not … unless a stated departure applies" in both places. The "never" for fixed waits and for secrets in source matches their MUST NOT and stays.
- R1.5: `rules.md`, **e2e-page-objects-hold-no-assertions** (behavioral-requirements `must-not-bundle-behaviors-into-one-requirement`; build bar). The rule bundles two behaviours into one rule. Page objects "give a higher-level API to its page, holding the page's selectors" (`ks-pw-pom-higher-level-api`), and they also make no assertion except a page-loaded check. Its build-bar line establishes only the second behaviour, so the first is a requirement no bar checks. Fix: drop the higher-level-API clause and `ks-pw-pom-higher-level-api` from the rule, since the rationale already gives that as why page objects exist. Alternatively, make it a separate named rule with its own build-bar and review-bar lines.
- R1.6: `artifact.json`, `meta.summary` (criterion 6). The summary is 162 characters, over the 160 limit. Fix: shorten it, for example "E2E specs that test what users see: role-first locators, condition waits, isolated state, a mostly stubbed network, secrets out of source and logs." (148 characters).

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 2

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L2.1: Lost sentence, accounted for nowhere: "`e2e-isolate-test-state`: each test passes when run alone and relies on no state another test left."
- L2.2: Lost sentence, accounted for nowhere: "`hermetic-specs-mock-the-api`: each hermetic spec stubs its network responses through the tool's interception API or a test double."
- L2.3: Lost sentence, accounted for nowhere: "It does not cover whether E2E runs at all and which journeys it covers, which belong to the testing workflow; which E2E tool a TypeScript project uses, which belongs to comprehensive unit testing; how many E2E tests a suite holds, which belongs to the test pyramid; the properties every good test has, which belong to properties of good tests; preventing flaky tests of every kind, which belongs to flaky test prevention; contracts between services, which belong to contract testing; preview environments, which belong to ephemeral preview environments; quarantining a flaky test, which belongs to flaky test quarantine; or classifying a failed test, which belongs to test failure triage."
- L2.4: Lost sentence, accounted for nowhere: "Playwright's API reference says never to wait for timeout, because tests that wait for time are inherently flaky, and Fowler says never to use bare sleeps; those two sources are why the fixed-wait rule is a MUST NOT."
- L2.5: Lost sentence, accounted for nowhere: "Espresso is the one platform that requires a mechanism: its documentation says each long-running operation it does not know of must be registered as an idling resource, which is why that rule alone among the waiting rules is a MUST."
- L2.6: Lost sentence, accounted for nowhere: "Playwright, Cypress, Selenium and Fowler all ask for isolation in recommending words ("should", "do not"), and the claims on browser contexts and fixtures were refuted in part, so the isolation rules are SHOULD. [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c) states isolation and determinism as MUST, and [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379) states as MUST NOT that tests share mutable state, depend on execution order or have their flakiness ignored; this guideline's research supports SHOULD for the E2E forms of those rules (`write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`), and does not settle which strength the cookbook holds."
- L2.7: Lost sentence, accounted for nowhere: "Recording a trace for CI failures is Playwright's best-practice advice, a recommendation from one tool owner, so it is a SHOULD."
- L2.8: Lost sentence, accounted for nowhere: "The locator rules are SHOULD, or MAY, for reasons that differ by rule."
- L2.9: Lost sentence, accounted for nowhere: "`e2e-test-what-the-user-sees`, `e2e-avoid-dom-structure-locators`, `e2e-prefer-unique-id-to-css-to-xpath` and `e2e-scope-automation-id-by-container` cite no claim the second check refuted; they are SHOULD because their sources recommend rather than require: Playwright says tests "should verify" what the end user sees and calls CSS and XPath "not recommended" because the DOM changes, Fowler and Kent C."
- L2.10: Lost sentence, accounted for nowhere: "Role locators find elements by their explicit and implicit accessibility attributes, in Playwright's `getByRole`, and Testing Library makes its role queries the top preference for just about everything; WAI-ARIA is cited only for what the accessibility tree and the accessible name are."
- L2.11: Lost sentence, accounted for nowhere: "`e2e-locate-by-test-id` is a MAY: it cites `pg-apple-accessibility-identifier`, refuted in part, and the sources disagree on where test ids rank, Playwright calling them the most resilient way of testing and Testing Library recommending them only where no role or text match fits."
- L2.12: Lost sentence, accounted for nowhere: "Which comes first is the owner's decision, so the rules prefer user-facing attributes and test ids alike to structural locators and rank neither above the other."
- L2.13: Lost sentence, accounted for nowhere: "`e2e-compose-finders-over-semantics-tree` is a MAY because Android's documentation describes Compose's finders without prescribing them, and its claim was refuted in part."
- L2.14: Lost sentence, accounted for nowhere: "It calls real-server tests great for the critical paths of an application and helpful around the happy path of a feature, and it lists, as a downside of stubbing, that there is no guarantee the stubbed responses match the actual data the server sends."
- L2.15: Lost sentence, accounted for nowhere: "That rule is a SHOULD because Cypress writes "typically" and two of its claims were refuted in part; how many real-server specs a suite keeps belongs to the test pyramid and to the owner."
- L2.16: Lost sentence, accounted for nowhere: "GitHub Actions passes no secrets, other than `GITHUB_TOKEN`, to the runner when a workflow is triggered from a forked repository, which is the reason a suite on GitHub Actions may gate a live spec that needs them; the claim covers GitHub Actions only."
- L2.17: Lost sentence, accounted for nowhere: "Keeping credentials out of the repository is a MUST because OWASP ASVS 2.10.4 requires that passwords, secrets and API keys not be included in source code or stored in source repositories; fixtures, comments and mocked responses are all in the repository."
- L2.18: Lost sentence, accounted for nowhere: "The rule keeps its prior name, `no-credentials-or-real-user-data`, because rule names stay stable, but its real-user-data half is now `e2e-synthetic-data-not-real-user-data`, at SHOULD: it rests on the ICO's data-minimisation guidance, which does not name testing, and on Thoughtworks' Hold on production data in test environments, not on a test-specific requirement."
- L2.19: Lost sentence, accounted for nowhere: "Playwright and Cypress pass secrets in from environment variables and git-ignore stored auth state and env files, in recommending words, so those rules are SHOULD; GitHub's advice to be careful that secrets are not printed in a workflow's log, and Cypress's to keep sensitive data out of a `cy.session` id because its Command Log shows that id, are recommendations too."
- L2.20: Lost sentence, accounted for nowhere: "OWASP's Secrets Management Cheat Sheet lists creating standard test secrets, used universally across the organisation, among its general approaches to detecting secrets, community guidance that is not a test requirement, so that rule is a MAY."
- L2.21: Lost sentence, accounted for nowhere: "Its advice to separate production and development secrets says only "consider", so that rule is a MAY too."
- L2.22: Lost sentence, accounted for nowhere: "Page objects that make no assertions come from Selenium, which says they never should, and from Fowler, who states it as his preference and accepts assertions that check a page's invariants; the rule keeps that exception, and it is a SHOULD because Fowler's claim was refuted in part."
- L2.23: Lost sentence, accounted for nowhere: "The rule `rationale-names-what-makes-assertion-correct` keeps its prior text, which makes an untraced rationale a fail; no source makes it one, and whether it stays a MUST or becomes a SHOULD is the owner's decision."
- L2.24: Lost sentence, accounted for nowhere: "Several other questions are the owner's and are left open here: whether a test id may be a first-choice locator, since Playwright calls test ids the most resilient way of testing while Testing Library recommends them only when no role or text match fits; whether hermetic is the default for every spec and how many live specs a suite keeps; how live specs are selected and gated; whether CI retries are allowed for E2E specs and how many; whether keeping real user data out of a change is a MUST; and whether page objects are recommended, allowed or left to the team, since Cypress lists sharing page objects as an anti-pattern while Selenium and Playwright's fixture guide build on them."
- L2.25: Lost sentence, accounted for nowhere: "OWASP, *Application Security Verification Standard 4.0.3*, requirement 2.10.4, and *Secrets Management Cheat Sheet*: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x11-V2-Authentication.md, https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"
- L2.26: Lost sentence, accounted for nowhere: "**e2e-locators-user-facing-first**: A spec SHOULD locate an element by a user-facing attribute, such as its role and accessible name, its label or its text, or by an explicit contract, such as a test id, in preference to a locator that depends on the DOM structure. (claims: pg-pw-prioritize-user-facing, pg-pw-getbyrole, pg-tl-byrole-top, pg-pw-testid-resilient, ks-wdio-role-selector, pg-aria-accessibility-tree, pg-aria-accessible-name, pg-pw-css-xpath-not-recommended)"
- L2.27: Lost sentence, accounted for nowhere: "**e2e-locate-by-test-id**: A spec MAY locate an element by a test id: a `data-*` attribute on the web, UIKit's `accessibilityIdentifier` or an AutomationId in Windows UI Automation. (claims: pg-pw-testid-resilient, pg-tl-testid-last, ks-cy-data-attributes, pg-apple-accessibility-identifier, pg-ms-automationid)"
- L2.28: Lost sentence, accounted for nowhere: "**hermetic-specs-mock-the-api**: A hermetic spec SHOULD guarantee the responses it needs by stubbing the network through the test tool's interception API, such as route mocks or HAR replay, or through a test double. (claims: bp-pw-use-network-api, ks-pw-mock-api, ks-pw-har-replay, ks-cy-stub-majority, ks-se-eliminate-external-services, pg-android-espresso-intents-hermetic, ev-fowler-test-double-remote)"
- L2.29: Lost sentence, accounted for nowhere: "**no-credentials-or-real-user-data**: A change to E2E specs MUST NOT contain credentials, tokens or API keys: not in fixtures, not in comments, not in mocked responses. (claim: bp-asvs-no-secrets-in-repo)"
- L2.30: Lost sentence, accounted for nowhere: "**e2e-account-per-worker**: Tests that change server-side state SHOULD use one test account per parallel worker. (claim: ks-pw-account-per-worker)"
- L2.31: Lost sentence, accounted for nowhere: "**e2e-do-not-repeat-lower-level-assertions**: An E2E spec SHOULD NOT re-test the conditional logic and edge cases that lower-level tests already cover. (claim: ev-vocke-no-retest-lower-level)"
- L2.32: Lost sentence, accounted for nowhere: "A rationale that argues the assertion is sensible, without citing what makes it correct, is a fail. (claim: rationale-names-what-makes-assertion-correct-prior)"
- L2.33: Lost sentence, accounted for nowhere: "Checks that locators use a user-facing attribute or a test id rather than the DOM structure, with no ranking between the two, that an AutomationId is scoped by its container, and that no locator is a CSS or XPath path through the DOM."
- L2.34: Lost sentence, accounted for nowhere: "Checks that hermetic specs stub the network through the tool's interception API or a test double, that no spec exercises a third party the team does not control, that the suite stubs the network in the main alongside true end-to-end specs against the real server, that live specs run against a stable environment, and that on GitHub Actions a live spec needing secrets is gated from fork-triggered workflows where the team does so."
- L2.35: Lost sentence, accounted for nowhere: "Testing Library's `find*` queries wait for an element that may not be there yet."
- L2.36: Lost sentence, accounted for nowhere: "Playwright's `page.route` and `routeFromHAR`, Cypress's `cy.intercept` stubs, Espresso-Intents and a test double for remote services all guarantee the response the spec needs."
- L2.37: Lossless failure: "`e2e-synthetic-data-not-real-user-data`: fixtures, comments and mocked responses hold synthetic data, not real user data." (moved to rationale): judged fail by independent judge (opus): rationale does not state the requirement, and comments are lost from its scope: rule e2e-synthetic-data-not-real-user-data, a-build-must-establish and writing-a-spec carry synthetic data for fixtures and mocked responses only; only what-a-reviewer-looks-for's unscoped 'data is synthetic' could reach comments.
- L2.38: Lossless failure: "`rationale-names-what-makes-assertion-correct`: each new assertion's rationale names the feature doc, plan or commit it derives from." (moved to ['what-a-reviewer-looks-for', 'writing-a-spec', 'rationale']): judged fail by independent judge (opus): Weakened from MUST to SHOULD and the commit is lost as a source: rationale-cites-assertion-source (SHOULD, test basis), writing-a-spec (feature doc or plan) and what-a-reviewer-looks-for carry the rest; no rule or part carries it at MUST or names a commit.
- L2.39: Lossless failure: "Each MUST and MUST NOT rule is kept, with no exception: `e2e-wait-on-conditions-not-time`: no spec waits a fixed time for the application to be ready; `e2e-register-long-running-work`: a suite that uses Espresso registers each long-running operation Espresso does not know of as an idling resource; `no-credentials-or-real-user-data`: the change holds no credentials, tokens or API keys in its fixtures, comments or mocked responses; `rationale-names-what-makes-assertion-correct`: each new assertion's rationale names the feature doc, plan or commit it derives from." (moved to ['what-a-reviewer-looks-for', 'a-complete-review-must-establish']): judged fail by independent judge (opus): The MUST on rationale-names-what-makes-assertion-correct is lost: a-complete-review-must-establish lists only three MUST items and the rule now sits in rationale-cites-assertion-source at SHOULD; no rule or part keeps it a MUST.
- L2.40: Lossless failure: "The same wait, written against the rules and then kept:" (moved to ['e2e-lint-for-fixed-waits', 'e2e-live-environment-held-stable', 'write-deterministic-specs']): judged fail by independent judge (opus): The three rules named carry nothing of this lead-in to the examples table; examples carries it ('The same steps, written against the rules and then kept:').
- L2.41: Lossless failure: "Non-deterministic tests are useless, in Fowler's words, and E2E tests are where non-determinism shows: Vocke calls them notoriously flaky." (moved to ['rationale', 'what-a-reviewer-looks-for', 'references']): judged fail by independent judge (opus): Vocke's point that E2E tests are notoriously flaky, where non-determinism shows, is lost; rationale keeps only Fowler's and Android's words, and no rule or part carries it.
- L2.42: Lossless failure: "Android, Selenium, WebdriverIO and Cypress reject sleeps too, but in recommending words, and several of the claims behind the rule on what to wait on instead (Playwright's web-first assertions, Cypress's arbitrary-wait anti-pattern, WebdriverIO's pauses and Apple's `waitForExistence(timeout:)`) were refuted in part by the second check, so that rule is a SHOULD." (moved to ['rationale', 'writing-a-spec', 'e2e-wait-for-a-condition']): judged fail by independent judge (opus): rationale keeps that Android, Selenium, WebdriverIO and Cypress recommend rather than forbid, but drops the second check's partial refutation of the wait-on-condition claims as a reason for SHOULD; no rule or part carries it.
- L2.43: Lossless failure: "Controlling the clock is a SHOULD because Playwright's claim was refuted in part and Fowler's wrap-the-clock advice is a practitioner's." (moved to ['rationale', 'what-a-reviewer-looks-for', 'e2e-set-up-state-programmatically']): judged fail by independent judge (opus): Nothing says why controlling the clock is a SHOULD (Playwright's claim refuted in part, Fowler's advice a practitioner's); no rule or part carries this reason.
- L2.44: Lossless failure: "Isolation lets each test run alone; Selenium adds that a new driver per test makes parallel runs simpler, and Playwright runs tests in parallel by default." (moved to ['rationale', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): rationale keeps that isolation lets each test run alone, but loses Selenium's point that a new driver per test makes parallel runs simpler and that Playwright runs tests in parallel by default; no rule or part carries it.
- L2.45: Lossless failure: "Retries are offered by Playwright and Android, and both treat a test that passes on retry as flaky rather than passed; Android adds that flaky tests are always fixed." (moved to ['rationale', 'e2e-fix-flaky-tests']): judged fail by independent judge (opus): Android treating a test that passes on retry as flaky is lost; rationale attributes that only to Playwright (and Cypress detecting flakiness), and no rule or part carries Android's part.
- L2.46: Lossless failure: "Dodds say tests that manipulate HTML elements or query by selector are brittle and lose confidence, Selenium calls a well-written CSS selector "the preferred method" where unique IDs are unavailable, and Microsoft says an AutomationId "typically needs container and scope information to be useful", being unique only among its siblings." (moved to ['rationale', 'a-complete-review-must-establish']): judged fail by independent judge (opus): Dodds's claim that querying by selector is brittle and loses confidence is lost (rationale now credits only Fowler with brittleness), as is Selenium's 'preferred method' wording on CSS where unique IDs are unavailable; Microsoft's point is kept. No rule or part carries the Dodds claim.
- L2.47: Lossless failure: "`e2e-locators-user-facing-first` rests on Playwright's recommendation to prioritise user-facing attributes and explicit contracts, a recommendation in its own words; it also cites `ks-wdio-role-selector`, `pg-aria-accessibility-tree` and `pg-aria-accessible-name`, which the second check refuted in part, so it could not be a MUST in any case." (moved to ['rationale', 'e2e-locators-user-facing-first', 'a-complete-review-must-establish']): judged fail by independent judge (opus): rationale keeps Playwright's user-facing priority and that the rule could not be a MUST, but loses the reason given: ks-wdio-role-selector and the ARIA claims refuted in part, and 'explicit contracts'; no rule or part carries it.
- L2.48: Lossless failure: "WebdriverIO's selector guide notes that a role plus a name keeps matching when class names, test ids or the DOM structure change." (moved to ['rationale', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): WebdriverIO's note that a role plus a name keeps matching when class names, test ids or the DOM structure change is lost; rationale and writing-a-spec only say WebdriverIO wants selectors resilient to DOM changes. No rule or part carries it.
- L2.49: Lossless failure: "Stubbing the network is how Playwright, Cypress, Selenium, Android and Fowler make a spec deterministic against servers it does not control." (moved to rationale): judged fail by independent judge (opus): rationale credits stubbing to Playwright, WebdriverIO and Selenium; Android (Espresso-Intents) as a source is lost and determinism is restated as independence. No rule or part carries Android's part.
- L2.50: Lossless failure: "Signing in as test accounts rests on Playwright's authentication guide, which speaks of the test account a stored state could impersonate and of one testing account per parallel worker for tests that modify server-side state; the per-worker claim was refuted in part, so both rules are SHOULD." (moved to rationale): judged fail by independent judge (opus): rationale keeps that test accounts come from Playwright's authentication guide, but loses the impersonation point and the reason both rules are SHOULD (the per-worker claim refuted in part); no rule or part carries them.
- L2.51: Lossless failure: "Not repeating lower-level assertions in E2E comes from Vocke's practical test pyramid, a practitioner source, so those rules are SHOULD; how many E2E tests a suite holds belongs to the test pyramid." (moved to ['rationale', 'a-complete-review-must-establish']): judged fail by independent judge (opus): The reason the rule is SHOULD (Vocke is a practitioner source) is lost; rationale keeps only the sources, and intro keeps that suite size belongs to the test pyramid. No rule or part carries the reason.
- L2.52: Lossless failure: "Android Developers, *Big test stability*, *Espresso idling resources*, *Espresso*, *Testing APIs (Compose)* and *UI Automator*: https://developer.android.com/training/testing/instrumented-tests/stability, https://developer.android.com/training/testing/espresso/idling-resource, https://developer.android.com/training/testing/espresso, https://developer.android.com/develop/ui/compose/testing/apis, https://developer.android.com/training/testing/other-components/ui-automator" (moved to references): judged fail by independent judge (opus): The Android *Espresso* page (https://developer.android.com/training/testing/espresso) is lost; the other four are kept. No rule or part, nor the artifact's reference list, carries it.
- L2.53: Lossless failure: "**e2e-secrets-kept-from-browser**: A spec SHOULD NOT hand a secret to the browser as a configuration value. (claim: ks-cy-env-values-exposed)" (moved to ['rationale', 'e2e-do-not-test-what-you-do-not-control']): judged fail by independent judge (opus): Neither target states the requirement: rationale only mentions 'the SHOULD on keeping secrets from the browser' and e2e-do-not-test-what-you-do-not-control is unrelated. Rule e2e-secrets-kept-from-browser carries it (with a-build-must-establish and what-a-reviewer-looks-for).
- L2.54: Lossless failure: "**e2e-synthetic-data-not-real-user-data**: The fixtures, comments and mocked responses of a change to E2E specs SHOULD hold synthetic or fake data in place of real user data. (claims: bp-ico-synthetic-minimisation, ev-thoughtworks-prod-data, ev-thoughtworks-weak-test-security)" (moved to ['rationale', 'e2e-synthetic-data-not-real-user-data']): judged fail by independent judge (opus): Comments are lost from the scope: rule e2e-synthetic-data-not-real-user-data now covers only fixtures and mocked responses (as do a-build-must-establish and writing-a-spec); only what-a-reviewer-looks-for's unscoped 'data is synthetic' could reach comments.
- L2.55: Lossless failure: "Above all, checks that the change contains no credentials, tokens or API keys anywhere, fixtures, comments and mocked responses included; that secrets come from outside the source and are kept from the CI log, from `cy.session` ids and from the browser; that env files and stored auth state are git-ignored; that data is synthetic and specs sign in as test accounts; and that each new assertion's rationale names the feature doc, plan or commit it derives from." (moved to what-a-reviewer-looks-for): judged fail by independent judge (opus): The commit is lost as a source an assertion's rationale may name, and the rationale check is moved out of 'Above all'; what-a-reviewer-looks-for keeps the rest. No rule or part names a commit.
- L2.56: Lossless failure: "Start from the behaviour the user sees, and from the feature doc or plan that says what it should be." (moved to ['rationale', 'e2e-reset-state-before-each-test', 'examples']): judged fail by independent judge (opus): None of the targets says it; writing-a-spec carries it (step 1: start from the behaviour the user sees and from the feature doc or plan).
- L2.57: Lossless failure: "In Playwright that is `getByRole` with a name, `getByLabel`, `getByText` or `getByTestId`; in Testing Library the `*ByRole` queries." (moved to writing-a-spec): judged fail by independent judge (opus): getByLabel is lost as a Playwright user-facing locator (getByTestId by name too, though test ids are still described); no rule or part carries getByLabel.
- L2.58: Lossless failure: "Which of user-facing attributes and test ids comes first is left to the owner." (moved to ['rationale', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): The statement that the order of user-facing attributes and test ids is left to the owner is gone, replaced by a role-first ranking; no rule or part carries it.
- L2.59: Lossless failure: "**Playwright** auto-waits before actions, has web-first assertions that wait for their condition, gives each test its own storage and cookies, runs tests in parallel by default, mocks HTTP and HTTPS and replays HAR files matched strictly on URL and method, controls the clock, tags tests, splits tests into projects with filters and their own settings, reports a test that passed only on retry as flaky, and records traces." (moved to ['writing-a-spec', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Lost from the Playwright line: runs tests in parallel by default, mocks HTTP and HTTPS, HAR files matched strictly on URL and method, and projects with filters; no rule or part carries them.
- L2.60: Lossless failure: "**WebdriverIO** notes that a role plus a name keeps matching when class names, test ids or the DOM structure change, calls fixed pauses a bad idea, and retries its assertions." (moved to ['what-a-reviewer-looks-for', 'rationale']): judged fail by independent judge (opus): WebdriverIO's note that a role plus a name keeps matching when class names, test ids or the DOM structure change is lost; no rule or part carries it.
- L2.61: Lossless failure: "**Android** Espresso synchronises with the UI through idling resources, Espresso-Intents stubs intents for hermetic testing, Compose finders select nodes in the semantics tree, and UI Automator resets an app by clearing its data." (moved to ['writing-a-spec', 'what-a-reviewer-looks-for']): judged fail by independent judge (opus): Lost: Espresso-Intents stubs intents for hermetic testing, and UI Automator resets an app by clearing its data; no rule or part carries either.

## Round 3 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R3.1: `rationale.md`, isolation paragraph, sentence "Playwright, Cypress, Selenium and Fowler all ask for isolation in recommending words ("should", "do not"), so the isolation rules are SHOULD." This misstates `ks-se-no-shared-data`, which is cited by `e2e-no-shared-test-data` and reads "We must ensure that the tests are isolated from one another. Do not share test data." Selenium's isolation claim is worded as "must", not as a recommendation. That is the only instance in the changed text. The SHOULD strengths are still right, because each isolation rule also cites a claim worded "should" (`bp-pw-tests-isolated`, `bp-cy-run-independently`, `ks-se-any-order`), and a rule is at the strength of the weakest claim it cites. Fix: give that as the reason. For example: "Playwright, Cypress and Fowler ask for isolation in recommending words; Selenium writes "must", but each isolation rule also cites a "should" claim, so the isolation rules are SHOULD."

Disputes so far (disputes.md):

- L2.2: its test-double wording is covered by no claim in research.json; the rest of the sentence is restored
- L2.6: its "refuted in part" clause is false: no browser-context or fixture claim was refuted by the second check (refuted: pg-istqb-traceability, ev-kcd-byrole-number-one, bp-cy-multiple-assertions, bp-pw-ci-artifacts-sensitive, ks-cy-assertions-log-values); the SHOULD wording and sibling-guideline sentence are restored
- L2.9: the Dodds selector-brittleness part has no claim; ev-kcd-byrole-number-one says only that *ByRole is the number-one query; the rest is restored
- L2.46: same as L2.9, Dodds part dropped for lack of a claim
- L2.10: "explicit and implicit accessibility attributes" is covered by no claim; the rest is restored
- L2.11: pg-apple-accessibility-identifier was not refuted, and the test-id ranking was settled by merge R1.2 into e2e-locators-user-facing-first (owner list: none); the reconciling sentence is restored
- L2.12: "no ranking / owner decides" contradicts merge R1.2, and the owner list holds no split
- L2.33: same as L2.12
- L2.58: same as L2.12
- L2.13: its refuted clause is false (pg-android-compose-finders was not refuted); the MAY reason is restored
- L2.14: "happy path" and the downside of stubbing are covered by no claim
- L2.15: the refuted and owner-decides parts are false (owner list: none); the "typically" SHOULD reason is restored
- L2.17: ASVS 4.0.3 2.10.4 is not in research; pg-asvs-no-secrets-in-source (ASVS 5.0 13.3.1) carries e2e-no-secrets-in-source
- L2.25: same as L2.17
- L2.18: the rule is renamed per renames.json (no-credentials-or-real-user-data -> e2e-no-secrets-in-source) and the ICO source was dropped per R1.1
- L2.23: rationale-names-what-makes-assertion-correct was contradicted and replaced per routing; a -prior claim is never evidence, and pg-istqb-traceability, refuted, cannot carry MUST
- L2.32: same as L2.23
- L2.38: same as L2.23; a commit is not the test basis pg-istqb-traceability names
- L2.39: same as L2.23
- L2.24: the owner list is none, so no owner-decides sentence stands
- L2.26: its cited claim ids are absent from research.json; the practice is carried by current rules, and its extra words (test double) have no claim
- L2.27: same as L2.26 (Espresso-Intents has no claim)
- L2.28: same as L2.26 (conditional logic has no claim)
- L2.31: same as L2.26
- L2.29: carried by e2e-no-secrets-in-source and e2e-secrets-kept-from-browser; its claim ids are absent from research.json
- L2.53: same as L2.29
- L2.35: find* queries are covered by no claim
- L2.36: Espresso-Intents and test doubles are covered by no claim
- L2.40: the table holds wait, locator and secret rows, so "steps" is correct as written
- L2.41: Vocke's "notoriously flaky" is covered by no claim
- L2.42: its refuted clause is false: the cited claims were not refuted by the second check
- L2.44: "by default" (Playwright parallelism) is covered by no claim; the rest is restored
- L2.45: pg-android-fix-flaky-tests does not say a pass on retry marks a test flaky
- L2.48: WebdriverIO role+name has no claim (ks-wdio-role-selector is absent from research.json)
- L2.60: same as L2.48
- L2.49: the Android part is covered by no claim; the rest is restored with Cypress added (ks-cy-stub-the-rest)
- L2.50: its refuted part is false: ks-pw-account-per-worker and ks-pw-auth-state-sensitive were not refuted; the rest is restored
- L2.52: Espresso's main page is not a research source
- L2.57: getByLabel is covered by no claim
- L2.59: "by default" and HAR strict matching are covered by no claim
- L2.61: Espresso-Intents and UI Automator clearing app data are covered by no claim

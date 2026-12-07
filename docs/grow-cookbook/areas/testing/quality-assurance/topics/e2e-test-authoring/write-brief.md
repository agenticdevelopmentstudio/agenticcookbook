# Write brief: e2e-test-authoring

Today is 2026-12-07.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring (existing topic, its current text in docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/routing.md (what the rules settled; below).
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

- R1.1: `rules.md` (criterion 2, source fidelity): two claims that supported verdicts name are cited by no rule, so they are left without a rule. Every instance:
    - `pg-ico-synthetic-data` (verdict `e2e-synthetic-data-not-real-user-data`, supported; trust 74, not refuted). research.md (Platform guidelines, "Security standards and regulators") records it as holding `e2e-synthetic-data-not-real-user-data` together with the Thoughtworks Radar. The rule cites only `ev-tw-production-data-hold, ev-tw-test-systems-less-protected`, and `rationale.md` says that the ICO's "consider" reaches only a MAY, so the SHOULD does not rest on it. That contradicts the research's own account of the claim. Fix: add `pg-ico-synthetic-data` to the rule's citation and drop that rationale sentence. If the author holds that the claim supports only MAY, the strength rule would then pull the rule to MAY, so dispute this finding instead.
    - `ks-pw-pom-higher-level-api` (verdict `e2e-page-objects-hold-no-assertions`, supported; trust 80): "page objects give a higher-level API and keep selectors in one place". No rule states this practice. `rationale.md` calls it "background to the rule, not part of it". Fix: either cite it in `e2e-page-objects-hold-no-assertions`, whose "Where a suite uses page objects" premise it grounds, or add a MAY rule such as `e2e-page-objects-keep-selectors-in-one-place` ("A suite MAY use page objects to give its specs a higher-level API and keep each selector in one place. (claim: ks-pw-pom-higher-level-api)"). A new rule also needs its `a-build-must-establish.md` line, its entry in the MAY list of `a-complete-review-must-establish.md`, and an updated rationale sentence.
- R1.2: `a-build-must-establish.md`, line `e2e-sensitive-files-git-ignored`: the line adds "and stored authentication state lives in a git-ignored directory". The rule only requires that a file holding secrets or stored authentication state be git-ignored, and says nothing about a directory. A build that git-ignores the auth-state file itself keeps the rule but fails this line. Fix: say "each local file holding secrets or stored authentication state is git-ignored".
- R1.3: Sibling topics, routed by the orchestrator and not this topic's to fix (criterion 7; cookbook-compliance `must-not-contradict-applicable-guidelines`, cross-recipe-consistency). This guideline's research supports only SHOULD for the E2E forms of isolation, determinism and fixing flaky tests: `write-deterministic-specs`, `e2e-isolate-test-state`, `e2e-no-shared-test-data` and `e2e-fix-flaky-tests`. Two siblings state the same practices as MUST or MUST NOT with no research citation:
    - `adc.guideline.testing.properties-of-good-tests` (e5af9ba5-f484-40c3-9738-470090f5241c): `must-be-isolated`, `must-be-composable`, `must-be-deterministic`.
    - `adc.guideline.testing.flaky-test-prevention` (05d00147-5c49-42d8-bdbd-cf8fd7dc2379): `must-not-share-mutable-state`, `must-not-depend-on-execution-order`, `must-not-ignore-flaky-tests`, `must-treat-intermittent-failure-as-p1`.
    A spec can depart from this guideline's SHOULD as permitted and still break the sibling's MUST. This guideline's rationale already discloses the gap. Fix, in those siblings: re-check those rules' strength against research when they are grown under `/grow-cookbook`.

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: `writing-a-spec.md`, step 7 (text changed this round): "Playwright keeps stored authentication state in a `playwright/.auth` directory added to `.gitignore`" states as Playwright's behaviour what claim `ks-pw-auth-dir-gitignore` records only as a recommendation that the user carries out ("We recommend to create playwright/.auth directory and add it to your .gitignore."). Playwright neither creates that directory nor ignores it. This is the only instance in the changed text. Fix: "Playwright recommends creating a `playwright/.auth` directory for stored authentication state and adding it to `.gitignore`."

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "The rule `rationale-names-what-makes-assertion-correct` keeps its prior text, which makes an untraced rationale a fail; no source makes it one, and whether it stays a MUST or becomes a SHOULD is the owner's decision.": judged fail by independent judge (opus): Beyond the prior quote it says no source makes an untraced rationale a fail (rationale carries that) and that MUST versus SHOULD is the owner's decision (nothing carries it).

## Round 4 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

Disputes so far (disputes.md):

- L3.1: The sentence is not to be restored, because it states no practice: it records the guideline's own process, that a rule "keeps its prior text" and that its strength is "the owner's decision". This run answered both. research.json gives `rationale-names-what-makes-assertion-correct` the verdict `contradicted`, so the routing (Replace) rewrote it from `pg-istqb-traceability` as `rationale-cites-assertion-source` instead of keeping the prior text, and no rule may keep its prior wording or cite `rationale-names-what-makes-assertion-correct-prior`. The owner list has no real split and no open question, so the strength is settled by research (rule 2 of `rule-ownership-and-strength`): `pg-istqb-traceability` was refuted in part by the second check, so it cannot carry MUST, and the rule stands at SHOULD. No claim says the strength is the owner's, so putting that clause into a rule would add words no cited claim covers. Its one practice-shaped clause, that no source makes an untraced rationale a fail, is already in rationale. The judge failed the old `follows` entry because nothing carries the owner clause, and that is correct: nothing should carry it. The entry is now a `dropped` entry, with this process evidence as its reason.

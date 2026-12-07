You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/testing/quality-assurance/e2e-test-authoring`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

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

The findings still open, to rule on:
- R1.1: `rules.md`, strength rule (criteria 2 and 3: a rule stands at the strength of the weakest claim it cites; `strength-follows-evidence`: mandating sources give MUST). Two MUST NOT rules cite claims in recommending words, below a mandate: **e2e-wait-on-conditions-not-time** cites `bp-cy-no-arbitrary-wait` ("Anti-Pattern: Waiting for arbitrary time periods") and `ks-wdio-no-pause` ("using this is a bad idea"); **e2e-no-secrets-in-source** cites `bp-cy-no-hardcoded-secrets` ("Anti-Pattern: Hardcoding secrets in test files"). The rationale's "Those four are why the fixed-wait rule is a MUST NOT" counts an anti-pattern and a "bad idea" as prohibitions, while the same paragraph moves Selenium and Android to the SHOULD because they "recommend rather than forbid". One SHOULD rule has the same fault one step down: **e2e-synthetic-data-not-real-user-data** cites `pg-ico-synthetic-data` ("You should consider synthetic data"), and the guideline itself treats "consider" as MAY everywhere else (`e2e-detect-secrets-before-commit`, `e2e-separate-production-secrets`, and the `.env` claim behind `e2e-select-live-specs-by-tag-or-project`). Every other rule was checked and does not outrun its claims. Fix: keep each rule's strength and cite only claims that carry it. Cite `e2e-wait-on-conditions-not-time` as `(claims: bp-pw-no-wait-for-timeout, ev-fowler-no-bare-sleeps)` and move `bp-cy-no-arbitrary-wait` and `ks-wdio-no-pause` to the SHOULD `e2e-wait-for-a-condition`. Cite `e2e-no-secrets-in-source` as `(claim: pg-asvs-no-secrets-in-source)`; `bp-cy-no-hardcoded-secrets` is still cited by `e2e-secrets-kept-from-browser`. Drop `pg-ico-synthetic-data` from `e2e-synthetic-data-not-real-user-data`, which stays SHOULD on the two Thoughtworks claims. Update the rationale's sentences on these citations to match. (Lowering the three rules instead would also satisfy the strength rule.)
- R1.2: `rules.md`, **e2e-locators-user-facing-first** and **e2e-test-id-only-when-role-or-text-cannot-locate** (criterion 5, merge). Both rules require the same practice: a user-facing locator is chosen over a test id. The first rule now says a user-facing attribute is preferred "to every other kind of locator", which test ids are. The second rule states the same order and adds a narrower carve-out: a test id is used "where a change to its text should not fail the test" (`bp-cy-contains-when-content-matters`, `ks-pw-test-id-resilient`). As written, the two contradict each other: a spec that follows the carve-out and uses a test id where text could locate the element breaks `e2e-locators-user-facing-first`. Fix: merge them into one SHOULD rule under `e2e-locators-user-facing-first`. The merged rule prefers a user-facing attribute, role first, and allows a test id only where role or text cannot locate the element or where a change to its text ought not to fail the test, so the narrower carve-out binds. Its citation is the union of both rules' claims. Add `"e2e-test-id-only-when-role-or-text-cannot-locate": "e2e-locators-user-facing-first"` to `renames.json`. Remove the merged-away name from `a-build-must-establish.md` and `a-complete-review-must-establish.md` and from the rationale, and rewrite the build-bar line for `e2e-locators-user-facing-first` to include the carve-out.
- R1.3: `rationale.md`, the secrets paragraph and the traceability paragraph (completeness/consistency). Old rule names in the prose have been rewritten to their survivors, which leaves two sentences that make no sense. The first says "The rule was named `e2e-no-secrets-in-source`; ... so it is renamed `e2e-no-secrets-in-source`". The second says "The rule `rationale-cites-assertion-source`, which made it one, was contradicted by the research, and its replacement ... requires the same practice as `rationale-cites-assertion-source`". `draft.md` has the right names here (`no-credentials-or-real-user-data`, `rationale-names-what-makes-assertion-correct`), so the `rule_aliases` rewrite produced this on import. Fix: in both sentences, stop naming the old rule. Say that the secrets rule covers secrets only, with real user data left to `e2e-synthetic-data-not-real-user-data`, and that the contradicted MUST on traceability was replaced from the ISTQB claim and is one rule with `rationale-cites-assertion-source` at SHOULD. `renames.json` and `rule_aliases` already record the old names.
- R1.4: `intro.md` and `what-a-reviewer-looks-for.md` (behavioral-requirements, cross-part consistency). These parts state SHOULD NOT rules as absolute. `intro.md` says "never by the DOM structure", and `what-a-reviewer-looks-for.md` says "never by the DOM structure, a styling class or a position". Both describe `e2e-avoid-dom-structure-locators` and `e2e-no-positional-locators`, which are SHOULD NOT and which `e2e-prefer-unique-id-to-css-to-xpath` expects a spec to depart from when it falls back to a structural locator. Fix: replace "never" with "avoiding" or "not … unless a stated departure applies" in both places. The "never" for fixed waits and for secrets in source matches their MUST NOT and stays.
- R1.5: `rules.md`, **e2e-page-objects-hold-no-assertions** (behavioral-requirements `must-not-bundle-behaviors-into-one-requirement`; build bar). The rule bundles two behaviours into one rule. Page objects "give a higher-level API to its page, holding the page's selectors" (`ks-pw-pom-higher-level-api`), and they also make no assertion except a page-loaded check. Its build-bar line establishes only the second behaviour, so the first is a requirement no bar checks. Fix: drop the higher-level-API clause and `ks-pw-pom-higher-level-api` from the rule, since the rationale already gives that as why page objects exist. Alternatively, make it a separate named rule with its own build-bar and review-bar lines.
- R1.6: `artifact.json`, `meta.summary` (criterion 6). The summary is 162 characters, over the 160 limit. Fix: shorten it, for example "E2E specs that test what users see: role-first locators, condition waits, isolated state, a mostly stubbed network, secrets out of source and logs." (148 characters).

1. Rule on every open finding above, in `## Rulings`, one line each:
   `- <id>: fixed|disputed-accepted|routed|open — <reason>`.
   - `fixed`: the change resolves it.
   - `disputed-accepted`: the author disputed it in disputes.md and is
     right. A dispute you reject is `open`, with why.
   - `routed`: the finding belongs to a named sibling topic and was recorded
     in that sibling's write-brief.md if it has not passed stage 4, or in its
     integrate.md if it has. Name the sibling in the reason.
   - `open`: it still stands.
2. Raise a new finding only on text the diff shows changed this round, or for
   a factual error against a cited claim (name the claim). Nothing else is
   reviewed again.
3. Never ask to reverse a fix an earlier round asked for unless you cite the
   claim that makes that fix wrong.
A new finding names every instance of its class in the changed text. A rule
returned to its team (left out) and the choice on a real split are never
findings (criteria 5); an unmerged overlap and a merge above the lower
strength are.

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/testing/quality-assurance/e2e-test-authoring, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/testing/quality-assurance/topics/e2e-test-authoring/review.md:
- `# Review: e2e-test-authoring`
- `## Findings`: new findings only, one top-level `- ` bullet each: the file,
  the rule or line, what is wrong (every instance), and the fix. Write `none`
  if there are none.
- `## Checked`: what you checked and found right, one bullet each.
- `## Rulings`: one line per open finding, as above.
- `## Lint`: the /lint-artifact result, then, as the section's last line,
  exactly `lint: clean` (no lint error) or `lint: fail <n>` (n lint errors).
  A script reads only that line; without it the round counts as a lint
  failure.
- last, a line of its own, exactly `verdict: pass` or `verdict: fail`.
  `fail` when a new finding, a ruling of `open`, or a lint error stands.
Reply with the verdict line only.

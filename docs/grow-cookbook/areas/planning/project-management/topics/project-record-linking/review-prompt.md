You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-06. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/project-record-linking/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/project-record-linking/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/owner-list.md.
What the rules settled: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/routing.md; renames and merges:
/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/renames.json (absent when there are none).
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/diff-2.md (the diff from the previous draft).

Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`: for example
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles check cookbook/guidelines/planning/project-management/project-record-linking`.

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
- R1.1: **F1 (source fidelity, criterion 3): the informative text asserts the part of `ks-jira-key-names-target` the second check refuted.** The second check refuted the claim because the source never says the key's letters are the project key ("the 'project key and number' part of the claim goes beyond the quote"). The draft still states that part as fact in three places: `linking-project-records.md` step 1 ("Jira keys are a project prefix, a hyphen and a number, such as ABC-123"); step 3 ("a Jira key already carries its project's prefix"); and `rationale.md` paragraph 3 ("as a Jira key carries its project's prefix"). The same refuted part is the only Jira support `link-across-projects-qualifies-target` has, so the rule follows from `ks-github-cross-repo-reference` alone. The SHOULD can stand, because the research gives the rule as new at SHOULD. Fix: describe a Jira key only as the confirmed quote does ("two or more uppercase letters, a hyphen and the issue number", quoted in commits). Drop the project-prefix statements from step 1, step 3 and rationale paragraph 3. In the rationale, say that the cross-project rule rests on GitHub's `owner/repo#n` syntax, and either drop `ks-jira-key-names-target` from that rule's citation or keep it while noting the refuted part.
- R1.2: **F2 (source fidelity, write brief "write from these alone", criterion 4): the informative parts are built partly from the earlier research and the prior text, not from this research.** research.md and research.json never mention an "earlier research". The draft quotes its findings, sources and open questions on 11 lines across `linking-project-records.md`, `rationale.md` and `references.md`, and in several places they contradict this research. Every instance:
    - `linking-project-records.md` step 1: MADR as a numbering source.
    - Step 5: "nobody is notified".
    - Step 7: Doorstop reports "cycles". No claim holds this. The step also cites "the earlier research's open questions" and says the severity is "left open here" and then "now the team's `dangling-link-severity`" in the same step, which contradicts itself.
    - Step 8: the matrix "becomes large and confusing".
    - The tool comparison: the Jira bullet's "reserved keys" and the GitLab bullet's "asks for confirmation before a blocked item is closed".
    - `rationale.md` paragraph 1: "the trainers' summary, MADR and the reserved historical keys", and "that nobody is told".
    - Paragraph 2: "the API page and the computed back links are the earlier research's".
    - Paragraph 4: "Three claims were weakened by the second check and carry no MUST", which refers to `ks-two-way-link-shown-both-ways` and `ev-missing-links-impede` among others. This research's second check refuted exactly two claims and weakened no others, so the sentence misstates this research's second check. The paragraph then gives "the earlier research['s] reasons", including "Marking changed links suspect rests on one vendor's documentation", which contradicts `ks-suspect-links` (three publishers) one sentence earlier.
    - Paragraph 5: the earlier research's list of unread sources and its seven owner questions. The topic's owner-list.md has no open questions.
    - `references.md` intro: it says the PRINCE2 Wiki's risk register page is not cited by this research, but research.json lists https://prince2.wiki/management-products/risk-register/ among its sources.
    - `references.md` entries, and `artifact.json` `meta.references`, for sources this research does not hold: https://adr.github.io/madr/, https://www.prince2.com/uk/blog/the-risk-register-what-to-include-and-what-to-avoid, https://ferdinebi.github.io/software-engineering-with-ai/delivery/project-management/risk-issue-management/, https://docs.github.com/en/rest/issues/issue-dependencies, https://support.atlassian.com/migration/kb/migration-of-jiras-historical-keys-for-issues-and-projects/ and https://sphinx-needs.readthedocs.io/en/latest/configuration.html. This research cites the `stable` page.
    Fix: rewrite the how-to, the tool comparison, the rationale and the references from research.md and research.json alone. Remove every "earlier research" sentence and every fact only the earlier research held. State the second check as it is: two claims refuted, `ks-jira-key-names-target` and `bp-bidirectional-traceability`, and none weakened. State that owner-list.md has no open questions. Make `meta.references` and references.md list exactly this research's sources.
- R1.3: **F3 (cross-recipe consistency, criterion 7 for the sibling facts): the intro misstates four sibling rules.** `intro.md` paragraph 2 says the sibling rules make the supersession link and the blocker link "a MUST", and that this guideline is only "the baseline" where a sibling "requires one of these links at a stronger level". Every rule it names is a SHOULD in the sibling's current `rules.md`:
    - `acknowledge-contradicted-decisions` in decision-records.
    - `blocked-task-references-blocker` in task-breakdown.
    - `blocked-dependency-linked-to-affected-work` in dependency-tracking.
    - `blocked-milestone-has-issue-or-concern` in milestone-scheduling.
    `acknowledge-contradicted-decisions` is also not decision-records' supersession-link rule. That rule is `supersession-links-both-ways`, alongside `keep-superseded-records-in-log`, which covers keeping a superseded record. Fix: drop the "stronger level / MUST" framing. Say that these sibling rules cover the same links for their own kinds of record at SHOULD, and that the narrower sibling rule binds for its kind. Name decision-records' `supersession-links-both-ways` and `keep-superseded-records-in-log` instead of `acknowledge-contradicted-decisions`. No sibling needs to change.
- R1.4: **F4 (criterion 5 merge / behavioral requirements): `check-links-for-dangling-targets` and `dangling-link-report-level` both require the same practice, reporting each dangling link, and conflict over it.** `check-links-for-dangling-targets` says "each such link SHOULD be reported". `dangling-link-report-level` reports the same link "at the level the team sets", and `slots.md` lets `dangling-link-severity` take "a warning the team switches off for the link types it allows to dangle", a setting under which such a link is not reported. So the two rules overlap on reporting, and the slot's third value breaks the first rule. The same overlap carries into `a-build-must-establish.md`, which has a line for each, and into `what-a-reviewer-looks-for.md` ("every dangling link found was reported" / "reported at the level the team set"). Fix: limit `check-links-for-dangling-targets` to running the check (`ks-dangling-link-checks`, `pg-deleted-record-breaks-links`) and leave reporting wholly to `dangling-link-report-level`, which is the narrower carve-out and binds. Alternatively, merge the two into one SHOULD rule that names the slot, with the merged-away name recorded in renames.json. Either way, align the build-bar and reviewer lines.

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

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/project-record-linking, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/review.md:
- `# Review: project-record-linking`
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

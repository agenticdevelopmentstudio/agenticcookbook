# Write brief: project-record-linking

Today is 2026-12-06.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/project-record-linking (existing topic, its current text in docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/current.md)
Research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/project-record-linking/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/routing.md (what the rules settled; below).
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/planning/project-management/topics/project-record-linking/renames.json,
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
- record-has-unique-stable-id: supported (claims: bp-unique-id-to-reference, pg-prince2-unique-ids, ks-jira-key-names-target)
- id-never-reused-or-renamed: supported (claims: bp-ids-never-reused, bp-identifier-does-not-change, pg-moved-records-keep-old-names, ev-stable-id-survives-key-change)
- identifier-carries-no-status: supported (claims: bp-identifier-carries-no-status)
- link-names-target-by-id: supported (claims: ks-github-autolink-backlink, ks-jira-key-names-target, ks-github-duplicate-of, ks-doorstop-child-links-parent)
- typed-links-with-both-readings: supported (claims: ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-sphinx-needs-incoming-outgoing, ks-adr-tools-reverse-link)
- two-way-link-recorded-once-shown-both-ways: supported (claims: ks-two-way-link-shown-both-ways, ks-jira-typed-links-two-descriptions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-github-autolink-backlink, ks-sphinx-needs-incoming-outgoing, bp-bidirectional-traceability)
- link-instead-of-copy: supported (claims: pg-github-single-source-and-links)
- blocked-record-names-its-blocker: supported (claims: pg-github-define-blockers, ks-github-dependencies, ks-linear-relations, ks-gitlab-bidirectional-links, ks-jira-typed-links-two-descriptions)
- child-record-carries-parent-link: supported (claims: ks-github-sub-issues, ks-github-milestones, ks-github-closing-keywords, ks-doorstop-child-links-parent)
- superseding-record-links-both-ways: supported (claims: bp-supersede-and-link-both, ks-adr-tools-reverse-link, bp-keep-old-record-mark-superseded)
- realised-risk-links-to-its-issue: supported (claims: bp-risk-becomes-issue-linked, pg-prince2-risk-transfer-annotated, pg-prince2-integrated-register)
- close-or-supersede-never-delete: supported (claims: pg-deleted-record-breaks-links, bp-keep-old-record-mark-superseded, pg-prince2-closed-not-removed, ks-linear-relations, ks-linear-duplicate-status)
- check-links-for-dangling-targets: supported (claims: ks-dangling-link-checks, ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links, pg-deleted-record-breaks-links)
- mark-changed-links-suspect: supported (claims: ks-suspect-links)
- report-unlinked-records: supported (claims: ks-unlinked-items-reported, ks-traceability-matrix, ev-missing-links-impede)
- link-across-projects-qualifies-target: new (claims: ks-github-cross-repo-reference, ks-jira-key-names-target)
- record-links-to-the-finding-that-raised-it: new (claims: ks-github-issue-from-comment, bp-bidirectional-traceability, pg-prince2-unique-ids)
- duplicate-closed-with-link-to-original: new (claims: ks-github-duplicate-of, ks-linear-duplicate-status, ks-jira-typed-links-two-descriptions)
- dangling-link-report-level: slot (claims: ks-doorstop-unknown-uid-error, ks-sphinx-needs-dead-links)

Second-check corrections, refuted (criteria 3 applies to these claims):
- ks-jira-key-names-target: refuted (quote-found yes, supports-claim partly); trust 76 -> 56; a rule citing it cannot carry MUST
- bp-bidirectional-traceability: refuted (quote-found yes, supports-claim partly); trust 52 -> 32; a rule citing it cannot carry MUST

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

none

## Leave out

none

## Slots

- **dangling-link-report-level** (slot `dangling-link-severity`): declare `dangling-link-severity` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Doorstop's validation reports, at error level, a link whose identifier names no known item. (Read the Docs (Doorstop documentation, v3.1); claim `ks-doorstop-unknown-uid-error`)
  - from: Sphinx-Needs flags a link to a need that is referenced but not found, warning by default unless dead links are allowed for that link type. (Read the Docs (Sphinx-Needs 9.3.0 documentation); claim `ks-sphinx-needs-dead-links`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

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

## Round 2 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

- R2.1: **F5 (source fidelity, references; changed text): the lead-in to the second references list says that every entry in it was cited by the earlier research only, which is false for two URLs this research cites at the same address.** `references.md`, the line "Cited by the earlier research only, kept from the earlier text:" introduces two combined entries that each hold a URL from this research's `sources`:
    - the PRINCE2 Wiki entry, whose https://prince2.wiki/management-products/risk-register/ is listed character for character in research.json `sources` and in the first list;
    - the GitHub Docs entry, whose https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies is in research.json `sources` and is the citation of `ks-github-dependencies`.
    The section's intro is also inexact. It says the second list holds the earlier entries "that this research does not cite, or cites at another address", but those two entries also hold URLs this research cites at the same address. This is the misstatement R1.2 named for the risk-register page, moved from the intro to the lead-in. Fix: keep the base entries word for word, as the lossless check requires, and correct only the new framing lines. Make the lead-in say that these are the earlier text's entries, kept word for word, and that each one holds at least one address this research does not cite. In the intro or the lead-in, say that the risk-register page and *Creating issue dependencies* are also cited by this research and appear in the first list.

Disputes so far (disputes.md):

- R1.2: Disputed in part; every false statement F2 names is fixed. The second check is now stated as two claims refuted in part (`ks-jira-key-names-target`, `bp-bidirectional-traceability`) and none weakened; suspect links rest on three publishers (`ks-suspect-links`); step 7 no longer says the severity is both "left open" and the team's slot; the References intro no longer says the PRINCE2 Wiki risk register page is uncited (it is in the cited list); the owner list is stated to have no open questions; and the frontmatter `references` (which becomes `meta.references`) lists exactly the 36 sources of research.json. MADR, Jira's reserved historical keys, "nobody is notified/told", Doorstop's cycles, GitLab's confirmation before closing, the matrix becoming "large and confusing", the GitHub API page, Sphinx-Needs' computed back links, the earlier unread-sources list and the earlier owner questions are gone from the how-to, the tool comparison and the rationale's own argument, and no how-to step rests on them. What F2 asks beyond that, to remove the earlier text's sentences and reference entries outright, is not obeyed: stage 5's lossless check (SKILL.md stage 5, references/stage-5.md step 1) requires every sentence of the topic's own base text (f7736c69) to survive, word for word, carried by the new text at the same strength, or quoted word for word in Rationale as the earlier wording with what replaced it named after it, and a topic's own base sentence is never `obsolete` (that entry is only for a folded copy's sentence). So each such base sentence is quoted word for word in the Rationale's final list, labelled as the earlier text, with this research's finding and claim id named after it, and the base reference entries this research does not cite (MADR, ILX Group, the course page, GitHub's REST page, Atlassian's historical-keys page, Sphinx-Needs' `latest` page, and the base addresses of adr-tools, Henderson and the PRINCE2 Wiki issue register) are kept word for word in a separate list the References intro names as cited by the earlier research only. None of it is presented as this research's finding or cited by a rule.

## Round 3 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

## Lossless failure after round 3

Nothing the topic held may be lost. Restore each sentence below in the draft, or dispute it in disputes.md; the next review rules on each.

When carrying a lost sentence into a rule, every word added to the rule must be covered by a claim the rule cites (add the claim to its citations, at the strength the claims allow); a lost sentence no cited claim can cover is disputed in disputes.md instead of added uncovered.

- L3.1: Lossless failure: "**two-way-link-recorded-once-shown-both-ways**: A two-way relationship between two records SHOULD be one relationship that is shown from both records, each in its own reading, and removing it SHOULD remove it from both. (claims: ks-two-way-link-recorded-once, ks-github-autolink-backlink, ks-github-dependencies-both-directions, ks-gitlab-bidirectional-links, ks-linear-relations, ks-adr-tools-reverse-link, ks-backlinks-computed, bp-bidirectional-traceability)" (moved to ['two-way-link-recorded-once-shown-both-ways']): the matched clause drops the number(s) 1x (in 'A two-way relationship between two records SHOULD be one relationship that is shown from both records')
- L3.2: Lossless failure: "**link-instead-of-copy**: A record SHOULD link to the record that holds a piece of information rather than copy that information, so the project keeps a single source of truth. (claim: pg-github-single-source-and-blockers)" (moved to ['link-instead-of-copy', 'a-complete-review-must-establish']): the matched clause drops the word(s) 'instead' (in '`link-instead-of-copy`')
- L3.3: Lossless failure: "**close-or-supersede-never-delete**: A record that is no longer current SHOULD be closed or marked superseded rather than deleted, so the links to it keep leading to it. (claims: pg-deleted-record-breaks-links, ks-linear-relations, bp-supersede-and-link-both)" (moved to ['close-or-supersede-never-delete']): the matched clause drops its negation (in 'marked superseded rather than deleted')

## Round 4 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed.

none

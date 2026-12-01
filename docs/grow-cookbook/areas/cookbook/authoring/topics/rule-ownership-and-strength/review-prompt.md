You are re-reviewing a cookbook guideline you did not write. Today is
2026-12-01. Do not edit any file except the one you are told to write, and run
no background work: reply only once review.md is complete.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength/ (artifact.json and one .md per part).
Its research: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength/research/research.json and research.md.
The second check: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/second-check.md.
The owner list: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/owner-list.md.
The earlier reviews: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/review-1.md
The author's disputes: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/disputes.md (absent when there are none).
What changed this round: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/diff-2.md (the diff from the previous draft).

Run cookr, this checkout's own, as `PYTHONPATH=/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/skills/cookr/cli /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P -m cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook <command>`: for example
`PYTHONPATH=/Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/skills/cookr/cli /Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P -m cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook roles check cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`.

This is round 2 of at most 3: a scoped re-review, not a
fresh one.

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/recipe-quality/:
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
   research.json that some verdict names. Prior rule names (the names the
   verdicts key on) are fixed; new rules may be named and renamed freely.
5. The owner list (owner-list.md): a prior rule listed there keeps its prior
   text word for word, citing `<rule>-prior`. Only its wording is exempt from
   review, nothing else. Where the prior text has no RFC keyword, one lead-in
   in front of it carries the keyword the old text implied ("In TypeScript,
   the panel MUST be reached this way:"); owner-list.md lists the lead-in, and
   it is the one change accepted. An open question listed there is the
   owner's: the text does not settle it, and it is never a finding.
6. Frontmatter: the author updates `summary` (160 characters or fewer,
   describing the new text), `tags`, `platforms` and `related` to match the
   new guideline. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

The findings still open, to rule on:
- R1.1: `cookbook/index.json` and `cookbook/guidelines/INDEX.md`: the guideline is not registered. Its id `0eab597e-13c6-4678-ac9f-4384d1aec25d` does not appear in `cookbook/index.json`, and `guidelines/INDEX.md` has no line for it. That breaks template-conformance `must-have-index-entry-and-matching-rdid`, and it is why whole-cookbook `cookr validate` reports `guidelines` index drift. It is also lint FM-03 below. Fix: add the index.json entry `{"implementations": [], "kind": "guideline", "path": "guidelines/cookbook/authoring/rule-ownership-and-strength", "rdid": "adc.guideline.cookbook.authoring.rule-ownership-and-strength"}`, as the sibling drafts did, and regenerate `guidelines/INDEX.md` with `cookr update`.
- R1.2: `rules.md`, `team-differs-from-should-only-with-reason-never-from-must`: the rule cites `rfc2026-variance-recorded`, and that claim argues against it. The claim and its quote ("the IESG may enter a particular specification into ... the standards track even though some of the requirements of this document have not or will not be met") allow a recorded departure from requirements. The rule says a team MUST NOT differ "from a cookbook MUST at all". A rule cannot follow from a claim that permits what the rule forbids (source fidelity: every rule follows from the claims it cites). The weakest citation of this MUST NOT rule is therefore a permission. This is the only rule that cites a claim running against it. Fix: remove `rfc2026-variance-recorded` from this rule's citation. Keep the claim cited by moving it to `differ-from-should-with-reason`, the MAY rule, whose permission to differ with a record it does support. The rationale already explains the variance and leaves the conformance question to the owner, so it needs no change.
- R1.3: `rationale.md`: two bullets state as fact the parts of claims that the second check refuted.
    - The `one-owner-per-statement-kind` … bullet says "IANA names one change controller per registered value". The second check found that RFC 8126 only advises naming a change controller, and advises one per value only for registries that accept outside registrations (`rfc8126-change-controller-named`, refuted).
    - The `overpromising-name-renamed-with-alias` bullet says "HTTP keeps x-gzip as a deprecated alias of gzip". The second check found that RFC 9110 never calls x-gzip deprecated or an alias, and says only that recipients SHOULD treat the two as equivalent (`rfc9110-deprecated-alias`, refuted).
    Fix: reword both to what the sources hold. IANA must know who may change a registration, and RFC 8126 advises naming a change controller. HTTP recipients treat x-gzip as equivalent to gzip. Say, as the `rule-has-named-change-owner` and safety bullets already do, that the second check found the claim only partly supported.
- R1.4: `intro.md`, second paragraph: "belongs to the Requirement Keywords guideline" names a sibling by its title. Cross-recipe-consistency `must-reference-siblings-by-uuid` requires an in-text `[<rdid>](cookbook:<uuid>)` link, and the sibling guidelines `guideline-formatting` and `activity-triggers` use that form. Fix: link it as `[adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad)`.
- R1.5: `what-a-reviewer-looks-for.md`: the review focus does not match the strengths and set of the named rules. Every instance:
    - Wrong strength: the first sentence, the unconditional checks, holds the SHOULD rules `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings` and `misplaced-statement` ("each statement sits in the layer that owns its kind ..."). It puts them beside the MUST checks instead of in the "For each SHOULD rule" sentence.
    - Missing MUST rules: `unsupported-rule-returns-to-team` and `overlapping-rules-merge-at-lower-strength` do not appear.
    - Missing SHOULD rules: `rule-has-named-change-owner`, `safety-must-used-sparingly` and `contradicted-rule-is-replaced` do not appear.
    - No backing rule: it checks "a rule's strength set by its weakest claim", which no named rule states. `strength-follows-evidence` says mandating sources give MUST, split sources or a tool convention give SHOULD, and a labelled safety duty may stay MUST. No claim states a "weakest claim" principle either.
    Fix: move the ownership and misplacement checks into the SHOULD sentence. Add the two MUST rules and the three missing SHOULD rules. State the strength check in `strength-follows-evidence`'s own terms.
- R1.6: `setting-a-rule-s-strength.md`, step 2: the how-to does not match `strength-follows-evidence`. It drops the rule's "or a tool convention give SHOULD", whether a tool convention earns SHOULD being an open owner question that the rule keeps as written. It also adds two things no rule or claim states: "take the strength the weakest of them supports" and "a permission gives MAY". A how-to holds how to keep the rules (gf-roled-parts), so it may not add to them or change them. Fix: restate step 2 in the rule's terms ("sources that mandate it give MUST; split sources or a tool convention give SHOULD"). Drop the weakest-claim and permission clauses, or back them with a named rule that cites research.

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
A new finding names every instance of its class in the changed text.

Then run the /lint-artifact skill on /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength, telling it to run cookr as
above, and include its result. A lint WARN is not an error.

Write /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-1/external/teams/external/agenticcookbook/docs/grow-cookbook/areas/cookbook/authoring/topics/rule-ownership-and-strength/review.md:
- `# Review: rule-ownership-and-strength`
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

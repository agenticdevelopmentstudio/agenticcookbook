# implementing/source-control: area plan

## Topics

| Topic | Path | Survivor | Copies | Specialities | Research type |
|---|---|---|---|---|---|
| agent-git-sessions | `cookbook/guidelines/implementing/source-control/agent-git-sessions` (new) | itself | none | none | Technology / software (intent Evaluate; domain version control practice for AI coding agents; method the git and GitHub documentation, the agent vendors' own guidance, practitioner sources) |

## Gaps

No speciality: `run_gaps.py` reports `why_empty` "area has no speciality", and `unmeasured.py` lists no row. The area's gaps come from the subject (**Missing subjects**).

This area's gaps: 0

## Missing subjects

What a practitioner would expect on how an agent session uses git, and no cookbook guideline holds. The owner approved these four subjects on 2026-12-30, when `tbd/workflows/` was retired; `tbd/workflows/branching-strategy.md` is where they were stated, and is an input to check, never a source.

1. **One worktree per session**: keeping each agent session's work apart from the main checkout and from other sessions.
2. **Never leave session work uncommitted or unpushed**: what survives when a session ends without warning.
3. **No force-push from a session without permission**: which git commands an agent may not run on its own.
4. **Session clean-up after the merge**: removing the worktree and the branch once the work has landed.

## Overlaps

- copy_check.py implementing/source-control: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result a0f7c25965ee

- `cookbook/guidelines/implementing/code-quality/atomic-commits` owns what one commit holds and that uncommitted changes are not stacked. The new topic links to it and adds only pushing, and what is lost when a session ends.
- `cookbook/guidelines/shipping/trunk-based-development` owns short-lived branches, rebasing onto `main` and squash merges. The new topic links to it and does not restate them.
- `cookbook/guidelines/planning/project-management/decision-records` owns recording decisions. Draft pull requests and progress comments are left out of the new topic.

## Proposed topics

| Topic | Action | Artifact | Why |
|---|---|---|---|
| agent-git-sessions | new | `cookbook/guidelines/implementing/source-control/agent-git-sessions` | No guideline says how an agent session isolates, saves, protects and cleans up its git work |

## Research questions

### agent-git-sessions

The four questions, each as its own section, and within them:

1. **One worktree per session**: when do worktrees help an agent over a branch in the main checkout or a separate clone, and what do they cost (untracked files, installed dependencies, submodules, disk)?
2. **Never leave session work uncommitted or unpushed**: how often should an agent commit and push, what is lost when a session is cut off, and when is pushing unfinished work wrong?
3. **No force-push from a session without permission**: which commands destroy work (`push --force`, `reset --hard`, `clean`, `branch -D`), how do `--force-with-lease` and branch protection change the risk, and what do agent vendors say about asking first?
4. **Session clean-up after the merge**: how are worktrees and branches removed safely, and how is work that has not landed told from work that has?

## Owner questions

1. **Research bar, agent-git-sessions**: no escalation proposed; the ordinary *Technology / software* bar.
2. **Overlap with your own workflow rules**: the guideline is written for any project, so it states the practice and names no tool of yours.

## Step-4 re-check

- unmeasured.py implementing/source-control: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py implementing/source-control: saved report; topics 0; building 0; same_text 0; measured_elsewhere 0; unmeasurable 0; missing_files 0; stale_reference 0; cleared 0; stale_gaps 0; r9_targets 0; r9_missing 0; r9_stale 0; failed 0; unplaced 0; short_sentences 0; markers 0; repeat_of 0; held_by_wording 0; home_measures 0; home_unguessed 0; numbering_differs 0; advisory_failed 0; lacking_pieces 0; short_not_owed 0; hand_holds 0; home_lacking 0; r9_lacking 0; hand_lacks 0; non_home_lacking 0; topic_totals 0; stale_home 0; gap_total_rows 0; measured_total 0; missing_subjects 0; hints on; report 43a2088b9f9794a6b23f700739b694d1ff9fbbcb
- run_gaps.py --check implementing/source-control: changed, exit 1; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 0; counted_rows_differ 0; changes 2; gap_total_rows 0; measured_total 0; missing_subjects 4; not_compared 0; counted_with_prior_verdict 0; counted_never_judged 0; stated 0 -> measured 0 (+0: counted_with_prior_verdict 0, counted_never_judged 0, verdict_changes 0); hints on (flag); report 43a2088b9f9794a6b23f700739b694d1ff9fbbcb
- stage_status.py implementing/source-control: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

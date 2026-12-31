# Session: the README's install steps, and tbd/workflows retired into guidelines

- **Date:** 2026-12-30
- **Session:** `b54e2a61-5911-47ed-affb-de406753323c`
- **Branch:** `quickfix-readme-cookbook-install`, `quickfix-dev-team-link-tbd`, `quickfix-github-org-rename`, `quickfix-remove-tbd-workflows`, `quickfix-agent-git-sessions`,
  `agentic-fix-resolve-loose-ends`

## Orientation

The owner asked how this repo is installed. The README's Quick Start still gave the old route: clone by hand, then
`/install-cookbook` from the dev-team plugin. The owner ran the installer and asked for the README to be updated. It
was, in PR #108 (`70d474fa`). They also asked what `tbd`, `references` and `guide` are for, and then had
`tbd/workflows/` retired: PR #113 removed eight of its nine files, and the new guideline
`implementing/source-control/agent-git-sessions` replaced the last. The owner then asked for all loose ends to be
resolved: PR #116 here and adtoolkit PR #441 closed the two reported ones, and the docs commit after them the stale
skill names and the empty getting-started guide.

## Decisions

- **The Quick Start describes `cookbook install` only.** It is the command the owner ran, and it comes from adtoolkit's
  `./install`; this repo has no installer. After the owner's run, `cookbook list` showed the skills installed globally
  and `cookbook status` showed every item `OK`.
- **The three directories were explained, not changed.** The owner asked only what they are for.
- **The dead dev-team links now read "tbd - coming soon".** `agenticdevelopercookbook/dev-team` does not resolve on
  GitHub, and the owner prefers a placeholder to a bad link. Changed in the README (two places) and
  `.claude/CLAUDE.md`.
- **Live references use the renamed GitHub org.** The owner said `agenticdevelopercookbook` was renamed to
  `agenticdevelopmentstudio`, and that the team repos have their own org, `myagenticteams`. Four live places changed:
  the pre-commit guide, `cookbook/index.md`, the glossary and the `pr-review-pipeline` recipe (1.0.2).
  `agenticdevelopercookbook://` links, `../agenticdevelopercookbook` paths and the `.com` schema ids were left: none
  names the GitHub org.
- **The dev-team links stay "tbd - coming soon".** The repo is `myagenticteams/agenticdevteam`, which is private, so a
  link from this public repo would be dead for its readers.
- **`tbd/workflows/` is retired.** The owner: its files are loose things that belong in their right place, and
  workflows should go. All 38 pipeline concerns already had a principle or guideline, and the process specs mostly
  repeated guidelines. All nine files are deleted. What to do when a spec turns out to be wrong moved into
  `spec-driven-development` (1.2.0).
- **The "always apply" and "ask first" labels are dropped.** No guideline records them; the owner approved losing them.
- **`branching-strategy.md` became `implementing/source-control/agent-git-sessions`.** How an agent session uses git had
  no guideline. The new one has 43 rules from 78 checked claims and passed its second review round. Its draft pull request
  and progress-comment steps were left out, as the approved area plan says, and it names none of the owner's own tools.
- **Force-pushing without permission is SHOULD NOT there, not MUST NOT.** No source forbids it in words. The other choice
  was to keep MUST NOT with a visible safety-duty label.
- **The author agent read its role from the `teams` repo.** `/grow-cookbook` names
  `~/.myagenticteams/cookbookteam/install/team-leads/guideline-author.md`, which is not installed here. The owner approved
  `participants/lead/cookbook/guideline-author/` in its place for this guideline only.
- **`atomic-commits` excepts a commit that saves unfinished work as a session is about to end** (2.0.0). The researched
  guideline has the agent ask first, so the exception points there. It was made by hand, ahead of that topic's
  research; both routed findings are marked settled in their `write-brief.md`.
- **`agent-guardrails` leaves branch and worktree deletion to `confirm-deletions-by-name`** (2.0.0), by the owner's
  ruling of 2026-12-01 that overlapping rules take the lower strength.
- **`/grow-cookbook`'s fallback author takes its role file as `author_role`**: the installed team's, else a `teams`
  checkout's `teams/cookbookteam/team-leads/guideline-author.md` (grow-cookbook 1.7.23). Rejected: installing the teams
  on this machine, which the owner had not asked for, and copying the role into adtoolkit, which would make two.
- **The README and `.claude/CLAUDE.md` no longer list dev-team's cookbook skills.** None of them exists in
  `myagenticteams/agenticdevteam`. The recipes and ingredients of the PR review bots still name
  `/contribute-to-cookbook` and `/validate-cookbook`: there they are part of the design being specified.
- **Considered and rejected: moving `tbd/workflows/` back to `cookbook/workflows/`.** That is where the engine looked for
  the concerns file, but the content repeated guidelines. adtoolkit dropped that lookup the same day (`56fcf622`).

## Findings

- **`tbd/`** held `compliance/` and `workflows/` from a "preliminary rearrangement of the dirs" (`7e7cab9d`,
  2026-10-05) and now holds `compliance/` alone. That is in use: adtoolkit's cookbook engine reads it by path
  (`cookbook_engine/borrowed.py`, `COMPLIANCE`).
- **`references/`** holds the JSON Schemas, best-practices links and an example cookbook. adtoolkit's
  `generate_schemas.py` writes parts of two of the schemas.
- **`guide/`** holds the documentation for people and agents. The cookbook engine reads
  `guide/introduction/conventions.md` and `glossary.md` by path.
- `docs_audit.py --check` reports 1281 broken links here. 1275 are `cookbook:<uuid>` links, a scheme it does not know,
  and 6 are citation shorthand, all under `docs/grow-cookbook/`. None needed a repair.

## Open threads

- grow-cookbook 1.7.23 is merged but not installed on this machine: the skill in use changes when adtoolkit's
  `./install` runs.
- `tbd/compliance/` is all that is left in `tbd/`. Moving it needs the same change in adtoolkit, which reads it by path,
  and the owner has not said where it belongs.
- `guide/appendix/contributing/AUTHORING.md` still describes the "Litterbox" repo's layout.

## Pointers

- [README](../../README.md), Quick Start
- PR: <https://github.com/agenticdevelopmentstudio/agenticcookbook/pull/108>
- [Area plan](../grow-cookbook/areas/implementing/source-control/area-plan.md) and
  [the guideline](../../cookbook/guidelines/implementing/source-control/agent-git-sessions/rules.md)

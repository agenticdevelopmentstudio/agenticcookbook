# Session: how the cookbook is installed, and what tbd, references and guide are for

- **Date:** 2026-12-30
- **Session:** `b54e2a61-5911-47ed-affb-de406753323c`
- **Branch:** `quickfix-readme-cookbook-install`, `quickfix-dev-team-link-tbd`, `quickfix-github-org-rename`, `quickfix-remove-tbd-workflows`

## Orientation

The owner asked how this repo is installed. The README's Quick Start still gave the old route: clone by hand, then
`/install-cookbook` from the dev-team plugin. The owner ran the installer and asked for the README to be updated. It
was, in PR #108 (`70d474fa`). They also asked what `tbd`, `references` and `guide` are for.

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
- **`tbd/workflows/` is being retired.** The owner: its files are loose things that belong in their right place, and
  workflows should go. All 38 pipeline concerns already had a principle or guideline, and the process specs mostly
  repeated guidelines. Eight of the nine files are deleted. What to do when a spec turns out to be wrong moved into
  `spec-driven-development` (1.2.0).
- **The "always apply" and "ask first" labels are dropped.** No guideline records them; the owner approved losing them.
- **`branching-strategy.md` stays until its guideline exists.** How an agent session uses git had no guideline. It is
  planned as `implementing/source-control/agent-git-sessions`, in
  `docs/grow-cookbook/areas/implementing/source-control/area-plan.md`.
- **Considered and rejected: moving `tbd/workflows/` back to `cookbook/workflows/`.** That is where the engine looked for
  the concerns file, but the content repeated guidelines. adtoolkit dropped that lookup the same day (`56fcf622`).

## Findings

- **`tbd/`** has held `compliance/` and `workflows/` since a "preliminary rearrangement of the dirs" (`7e7cab9d`,
  2026-10-05). `tbd/compliance/` is in use: adtoolkit's cookbook engine reads it by path
  (`cookbook_engine/borrowed.py`, `COMPLIANCE`). `tbd/workflows/pipeline-concerns.json` is
  meant to be used and is not found: the engine looks for `workflows/pipeline-concerns.json` under `cookbook/`
  (`cookbook_engine/always_on.py`, `CONCERNS`), so the installed `adc-principles` skill lists no concerns. Its
  `guideline_path` values also start with `../agenticdevelopercookbook/`, this repo's old folder name.
- **`references/`** holds the JSON Schemas, best-practices links and an example cookbook. adtoolkit's
  `generate_schemas.py` writes parts of two of the schemas.
- **`guide/`** holds the documentation for people and agents. The cookbook engine reads
  `guide/introduction/conventions.md` and `glossary.md` by path.
- `docs_audit.py --check` reports 1281 broken links here. 1275 are `cookbook:<uuid>` links, a scheme it does not know,
  and 6 are citation shorthand, all under `docs/grow-cookbook/`. None needed a repair.

## Open threads

- The README and `.claude/CLAUDE.md` still list dev-team's skills, `/install-cookbook` among them. None of the six
  `*-cookbook*` skills the README names is in `myagenticteams/agenticdevteam`.
- `agent-git-sessions` waits for the owner's approval of the area plan; then it is researched, written and reviewed, and
  `branching-strategy.md` is deleted.
- `tbd/compliance/` is all that will be left in `tbd/`. Moving it needs the same change in adtoolkit, which reads it by path.
- `guide/introduction/getting-started.md` is still a TODO stub.

## Pointers

- [README](../../README.md), Quick Start
- PR: <https://github.com/agenticdevelopmentstudio/agenticcookbook/pull/108>

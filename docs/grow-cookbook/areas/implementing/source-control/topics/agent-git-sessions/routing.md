# Routing: agent-git-sessions

The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **commit-and-push-permission** (slot `commit-and-push-permission`): declare `commit-and-push-permission` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Codex's default instructions tell the agent not to commit or create branches unless asked. (OpenAI (openai/codex repository); claim `ks-codex-no-commit-unasked`)
  - from: Aider commits every edit it makes, so each can be reviewed or undone. (Aider documentation; claim `ks-aider-commit-each-edit`)
  - from: Claude Code's auto mode lets the agent push to branches of the working repository without a prompt, except branches named as deploy targets. (Anthropic (Claude Code Docs); claim `ks-claude-push-allowed-default`)
- **worktree-retention** (slot `worktree-retention`): declare `worktree-retention` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Codex keeps the 15 most recent managed worktrees by default, and the limit can be changed. (OpenAI (Codex documentation); claim `ks-codex-retention-15`)
  - from: Grok Build's default cap is 25 worktrees per machine. (Grok Build documentation (docs.grok.com; cursor.com/docs/configuration/worktrees redirects here); claim `ks-grok-retention-25`)
  - from: Worktrees cost disk space because each holds its own files, dependencies and build caches. (OpenAI (Codex documentation); claim `ks-codex-worktree-disk`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

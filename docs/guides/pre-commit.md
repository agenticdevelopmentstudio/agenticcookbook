# Pre-commit integration

This repo's `.pre-commit-hooks.yaml` offers two hooks usable with [`pre-commit`](https://pre-commit.com/).
Each runs a `cookbook-project` command on the cookbook project that holds the
working directory (the repo with a `cookbook/cookbook.json`). Both run the same
deterministic checks (frontmatter, semver, UUID, link resolution, duplicate id);
the check hook also compares every generated index (`INDEX.md`,
`index/triggers.yaml`) with what the indexing engine would generate now.

| Hook id             | Command                          | Purpose                                                                 |
|---------------------|----------------------------------|-------------------------------------------------------------------------|
| `cookbook-validate` | `cookbook-project check`         | Deterministic checks and index drift. Catches a stale `INDEX.md`.       |
| `cookbook-lint`     | `cookbook-project lint --no-llm` | Deterministic checks only. Faster; use when drift is checked elsewhere. |

## Setup

1. Install the command. `cookbook-project` is not in this repo: it is a tool of
   the adtoolkit repo (`tools/development/cookbook/cookbook-project/`). Run
   adtoolkit's `./install`, which puts `cookbook-project` in `~/.local/bin`.
   Verify with `command -v cookbook-project`. The hooks are `language: system`:
   pre-commit runs the installed command and installs nothing itself.
2. In the repo that contains your cookbook, install pre-commit
   (`pip install pre-commit`) and create `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/agenticdevelopercookbook/agenticcookbook
    rev: <pin a tag or commit sha>
    hooks:
      - id: cookbook-validate
```

3. Enable: `pre-commit install`.
4. (Optional) First-time backfill: `pre-commit run --all-files`.

## Why both hooks

`cookbook-validate` is the right default. It guarantees a contributor cannot
land a stale `INDEX.md`: drift appears when an artifact is added and
`cookbook-project reindex` was not run.

`cookbook-lint` exists for repos where drift is checked elsewhere (e.g. a CI
job runs `cookbook-project check`, and the pre-commit only needs the per-file
rules to stay fast on every commit).

## Failures and fixes

Both hooks print a fix under each failure. The common cases:

- `frontmatter-present`, or a required field that is missing → run
  `cookbook-project reindex`, which fills missing frontmatter with defaults.
- An index reported as drifted (only `cookbook-project check`) → run
  `cookbook-project reindex`, which regenerates the indexes.
- `link-resolves`, `id-uuid`, `version-semver` → fix by hand; the hint names
  the bad value.

`cookbook-project check --fix` applies the same repairs as
`cookbook-project reindex` and then checks, in one command. No hook runs
either: the hooks only read, so stage what the repair changed and commit again.

The hooks always run (`always_run: true`, `pass_filenames: false`) because
drift can be invisible to git's per-file view: adding a new recipe changes
the parent `INDEX.md` even if the recipe file itself is the only thing in
the staged diff.

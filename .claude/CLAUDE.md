# Agentic Developer Cookbook

A structured cookbook of principles, guidelines, recipes, and workflows for AI-assisted multi-platform development. All content is markdown consumed directly by AI agents.

This repo is content only: it holds the cookbook's content, its repo configuration and one rule. It holds no tool source and no skill of its own.

## Repository Structure

```
cookbook/                # cookbook artifacts (source folders)
  principles/            # engineering principles
  guidelines/            # use-case-organized guidelines
  ingredients/           # atomic component specs (building blocks)
  recipes/               # compositions of ingredients into features
  standards/             # catalogue.json: the topics every design standard answers (no standard here)
  index.md               # table of contents
guide/
  introduction/          # getting started, conventions, glossary
  appendix/              # research materials
references/              # external best-practices links, schemas, examples
tbd/
  compliance/            # compliance categories
  workflows/             # workflow specs (plan, implement, verify, review)
docs/                    # project status, designs, plans, session records
README.md                # human-facing documentation
.claude/
  CLAUDE.md              # this file
  settings.json          # permissions
  rules/                 # one rule: always-use-worktrees-and-prs.md
```

## cookbook and cookbook-project

The tools that check, index and compile the cookbook are adtoolkit's, in its `tools/development/cookbook/` group, and adtoolkit's `./install` installs them. There are two commands:

- **`cookbook-project`** works on one cookbook project, the repo holding a `cookbook/cookbook.json` (this repo is one). `cookbook-project check` validates it (`--fix` applies the mechanical repairs), `cookbook-project lint` lints it, `cookbook-project reindex` fills frontmatter and regenerates the indexes, `cookbook-project docs` and `cookbook-project skills build` compile its docs and skills, and `cookbook-project <kind> <verb> <artifact>` works on one artifact (kinds: `principles`, `guidelines`, `ingredients`, `recipes`, `designs`). `cookbook-project --help` lists the rest.
- **`cookbook`** is the store of cookbook projects on a machine: `cookbook install` clones a project into the store and installs its skills globally, `cookbook update` pulls the clones, and `cookbook list`, `status`, `path` and `uninstall` report on and remove them.

The cookbook tools read some of this repo's content as they run: `cookbook/principles`, `guide/introduction/conventions.md` and `glossary.md`, the two `_template.md` files under `cookbook/ingredients/` and `cookbook/recipes/`, the guidelines `cookbook/guidelines/cookbook/recipe-quality` and `cookbook/guidelines/implementing/ui/platform-design-languages`, and `tbd/compliance/*.md`. They read it from the managed clone of this repo that `cookbook install` makes and `cookbook update` fast-forwards to `main`; adtoolkit commits no copy of it, so a change to any of those reaches the tools when it is on `main` and the clone is updated. The tools declare the range of this repo's versions they are written against and warn when the clone is outside it. This repo's version is the `version` in `cookbook/cookbook.json` (there is no `VERSION` file); versionr bumps it there.

The other direction is generated too. In `references/artifact.schema.json` the `type` enum and the entries of `meta.allOf` whose `if` tests `type` alone (the per-type `required` clauses), and in `references/index.schema.json` the `kind` enum, come from adtoolkit's type registry (`tools/development/cookbook/shared/cookbook_engine/registry.py`). Any other entry of `meta.allOf` is hand-written and the generator leaves it alone. Never edit the generated parts by hand: change the registry, run `python3 tools/development/cookbook/cookbook-upkeep/scripts/generate_schemas.py <this repo>` in an adtoolkit checkout, and commit what it writes here. The same command with `--check` writes nothing and exits 1 when a schema has drifted.

## Cookbook Artifacts

A **cookbook artifact** is any content item in the cookbook: a principle, guideline, ingredient, or recipe, or a topic entry of a design standard (type `standard`; this cookbook holds the topic catalogue, `cookbook/standards/catalogue.json`, and no standard of its own). Each artifact is a standalone markdown file with YAML frontmatter, named requirements, and a change history. See `guide/introduction/glossary.md` for the full definition.

| Type | Count | Path | Description |
|------|-------|------|-------------|
| Principle | 44 | `cookbook/principles/` | Foundational engineering ideas that guide design decisions |
| Guideline | 296 | `cookbook/guidelines/` | Use-case-organized rules: planning, implementing, testing, reviewing, shipping, cookbook, researching, storytelling, brainstorming |
| Ingredient | 48 | `cookbook/ingredients/` | Atomic component specs — the building blocks of recipes |
| Recipe | 13 | `cookbook/recipes/` | Compositions of configured ingredients into coherent features |

A **cookbook** (`cookbook.json`) assembles recipes and ingredients into a complete application, plugin, or widget. See `references/cookbook.schema.json` for the JSON Schema.

Supporting content (not artifacts): compliance checks, workflows, reference material.

## Sibling Projects

### dev-team

Multi-agent development system, distributed as a Claude Code plugin. Orchestrates teams of specialist agents (13 domain + 6 platform) for product discovery, code generation, and linting. All user-facing cookbook skills live here: `/install-cookbook`, `/configure-cookbook`, `/contribute-to-cookbook`, `/validate-cookbook`, `/cookbook-help`, `/dev-team lint`, and others.

Repo: [agenticdevelopercookbook/dev-team](https://github.com/agenticdevelopercookbook/dev-team)

### agenticcookbookweb (moved to the adh monorepo)

The cookbook's public-facing website (React 19, TypeScript, Tailwind CSS 4) and the `update-website` sync skill have **moved into the `adh` monorepo** at `adh/websites/cookbook/`. The standalone `agenticcookbookweb` repo is deprecated, and this repo no longer ships an `update-website` skill or an automatic website-sync step.

## Conventions

Read `guide/introduction/conventions.md` for the full format reference. See `guide/introduction/glossary.md` for term definitions.

Key rules:
- Every artifact's meta (the frontmatter of its compiled doc) has id, title, type, version, status, language, created, modified, author, copyright, license, summary, platforms, tags, depends-on, related, references)
- Identity is the UUID `id`; the readable rdid (`adc.guideline.testing.test-pyramid`) and folder path live in `cookbook/index.json`, maintained by `cookbook-project reindex`. There is no `domain` field
- Links: `depends-on`/`related`/`ingredients` hold UUIDs (`<cookbook-uuid>/<uuid>` for another cookbook's); in text, `[adc.guideline.testing.test-pyramid](cookbook:f3ae65a6-f51d-4e42-8f79-fa8097dd3480)`. `cookbook-project check` checks every link resolves
- Fragment references for within-document sections: `#requirements/ordered-list`
- Named requirements (kebab-case, not REQ-NNN): `**ordered-list**: The control MUST...`
- Version is semver, immutable once on main
- MIT license on all files
- Cross-reference other artifacts by UUID link; `#fragment` only within a document

## Git Workflow

**Owner edits** go direct to main. **Claude Code sessions** go through a branch + PR via worktree.

| Change type | Branch pattern | Example |
|---|---|---|
| New content | `feature/<description>` | `feature/auth-guidelines` |
| Content revision | `revise/<description>` | `revise/testing-guidelines` |

### Worktree flow

1. Create a worktree with `EnterWorktree` (Claude Code) or `git worktree add <path> -b <branch>`
2. Do all work in the worktree
3. Update `cookbook/index.md` if adding new content
4. Commit, push, create PR with `gh pr create`
5. Squash merge: `gh pr merge --squash`
6. Clean up: `ExitWorktree action:remove` (Claude Code) or `git worktree remove <path>`
7. Pull main: `git pull`

**Fork-based contributions**: External contributors who don't have push access use a fork. The workflow is the same (worktree, branch, commit, push, PR), but `origin` points to the fork and the PR targets `agenticdevelopmentstudio/agenticcookbook` via `--head <user>:<branch>`. The `/contribute-to-cookbook` skill (in dev-team) detects this automatically.

## Writing New Content

**The standard** (`guide/introduction/conventions.md`, *The Standard*). Every guideline and principle is written with roled parts, named rules, one source per topic and its research:
- **Roled parts**: each part has a role, so the topic compiles to a builder, a reviewer and their two verifiers (*Roles*).
- **Named rules**: `- **kebab-name**: … MUST …`, one rule to a bullet, each citing the claims it stands on (*Research*).
- **One source per topic**: a topic has one folder; a copy under another use case is folded into its survivor with `cookbook-project guidelines merge` (*One Source Per Topic*).
- **Research**: the topic's research is kept in its folder's `research/`. `cookbook/research-exempt.json` lists the topics written before research-first whose research is still owed; nothing joins it, and `cookbook-project check` requires `research/` on every other artifact.

The authoring skills are adtoolkit's, installed with it by its `./install`; this repo has none of its own. `/grow-cookbook` plans an area, researches each topic, writes, reviews and integrates it. `/create-artifact` drafts one artifact interactively (no research; use `/grow-cookbook` for anything researched). `/add-artifact` integrates a new or changed artifact: lint, approve, index, documentation counts. `/repair-cookbook` finds and repairs broken cross-references, stale frontmatter and dead index links.

Lint and approval are commands, not skills: `cookbook-project <kind> lint <artifact>` checks one artifact against its kind's formatting checks, and `cookbook-project <kind> approve <artifact>` lints it and, when nothing fails, stamps `approved-by` and `approved-date` (kinds: `principles`, `guidelines`, `ingredients`, `recipes`, `designs`).

Use `cookbook/ingredients/_template.md` for new ingredients and `cookbook/recipes/_template.md` for new recipes. Follow `guide/introduction/conventions.md` for the frontmatter format. Every cookbook artifact needs a UUID, an entry in `cookbook/index.json` (`cookbook-project reindex`), and a Change History section.

**Source folders.** Every principle, guideline, ingredient and recipe is a source folder
(`<name>/artifact.json` plus one `.md` per section). The folder is the only committed form:
edit its section files directly, or compile a doc with `cookbook-project docs`, edit it, and fold it back
with `cookbook-project <kind> convert --update <path>` — then delete the doc. A compiled `<name>.md`
committed beside its folder fails the cookbook tools' tests.

<!-- versionr:begin -->
## Versioning (versionr) — MANDATORY

This repo is versioned by **versionr** (`/versionr`). Versions are `major.minor.revision`.

- **A branch bumps once, as its last commit, when it merges.** `proj wt merge` runs
  `versionr bump --branch --commit` for you; never bump a version by hand while you work,
  and never bump per commit. A branch that already bumped a product is left alone.
- **A release bumps the minor** (zeroing revision): `versionr release --product NAME`.
- **Major bumps only when the user explicitly asks** (zeroing minor and revision):
  `versionr bump major --product NAME --user-requested-major`.
- **Every CLI answers `--version`** with its product's version; `versionr check` verifies.
- Products and where each keeps its version: `.versionr.json` (`versionr show`).
<!-- versionr:end -->

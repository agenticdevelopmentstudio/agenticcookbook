# Agentic Developer Cookbook

A structured cookbook of principles, guidelines, ingredients, recipes, and workflows for AI-assisted multi-platform development. All content is markdown consumed directly by AI agents (Claude Code).

## Quick Start

The cookbook is installed by the `cookbook` command, which comes from [adtoolkit](https://github.com/agenticdevelopmentstudio/adtoolkit). This repo has no installer of its own.

### 1. Install the tools

```bash
git clone git@github.com:agenticdevelopmentstudio/adtoolkit.git
cd adtoolkit
./install
```

This installs the `cookbook` and `cookbook-project` commands and the authoring skills. If adtoolkit is already installed, skip this step.

### 2. Install the cookbook

```bash
cookbook install
```

With no argument, this clones this repo into the store at `~/.adtoolkit/cookbook/data/adc` and installs its skills globally, so they are available in every project. You don't need to clone this repo yourself unless you want to work on it.

### 3. Check it

```bash
cookbook list      # the version, and whether its skills are installed
cookbook status    # exit 0 when every installed item is OK
```

`cookbook list` should not say `skills not installed`. If it does, the repo has been cloned but its skills have not been installed: run `cookbook install`.

### Update or uninstall

```bash
cookbook update adc       # pull the latest main and rebuild the skills if it moved
cookbook uninstall adc    # remove the skills, and the clone if nothing depends on it
```

## What "Trusted" Means

Code built with the Agentic Developer Cookbook is **trusted**. That means:

- **Complete** — every state handled, every edge case addressed, every platform considered. Not just the happy path.
- **Precise** — exactly what you asked for. No scope creep, no unrequested refactoring. Design decisions surfaced and approved, not made silently.
- **Consistent** — same patterns, conventions, and style across every file, every session, every platform. Your codebase looks like one person wrote it.
- **Verified** — built, tested, linted, accessibility-audited, logging-checked. Evidence, not hope.
- **Secure by default** — input validation, secure storage, no PII in logs, TLS, consent-first. Not bolted on after a security review.
- **Accessible from day one** — screen readers, keyboard navigation, Dynamic Type, high contrast. Not a follow-up ticket that never gets done.
- **Tested alongside** — tests written with the code, not after. Every function, every edge case, every error path.
- **Predictable** — the LLM follows a known process. You can walk away and come back to work that matches what was planned. No surprises, no tangents.
- **Maintainable** — dependency injection, immutability, separation of concerns, design for deletion. Code that's easy to change and easy to remove.
- **Native** — platform controls and conventions. SwiftUI on Apple, Compose on Android, native APIs everywhere. Not cross-platform lowest-common-denominator.
- **Incremental** — small commits, each tested, each meaningful. Reviewable, revertible, bisectable.
- **Documented** — design decisions recorded, not just in someone's head.
- **Observable** — structured logging so you can see what's happening at runtime.
- **Performant** — not prematurely optimized, but not accidentally O(n²). Work → Right → Fast, with evidence.

## What's in the Cookbook

The cookbook contains four types of **cookbook artifacts** — standalone markdown files with YAML frontmatter, named requirements, and change history. Each is stored as a source folder (`<name>/artifact.json` plus one file per section), the only committed form; `cookbook-project docs` builds a doc from it and `cookbook-project skills build` a set of skills. Each artifact's identity is its UUID, and `cookbook/index.json` maps it to a readable rdid (`adc.principle.simplicity`) and its folder; links between artifacts store the UUID:

### Principles (44 files)

*How to think about engineering.* Foundational ideas that guide all technical decisions.

Simplicity, YAGNI, Fail Fast, Dependency Injection, Immutability, Composition over Inheritance, Separation of Concerns, SRP, Connascence, Conway's Law, Design for Deletion, DRY, Explicit over Implicit, Make Illegal States Unrepresentable, Errors as Values, Small Reversible Decisions, Tight Feedback Loops, Manage Complexity Through Boundaries, Least Astonishment, Idempotency, Native Controls, Open Source Preference, Make It Work/Right/Fast, Steel Thread First, Deliberate Prudent Technical Debt, Optimize for Change, Type Precedes Method, Domain-Stratified Trust, Independence Before Corroboration, Provenance at Generation Time, Cite the Claim Not the Document, Suppress Unsupported Confidence; and for ideation, Frame Before You Generate, Diverge Before You Converge, Defer Judgment and Go for Quantity, Human-First Ideation, Keep the Human at the Wheel, Break Fixation Deliberately, Bridge Distant Domains, Constraints as Creative Fuel, Counteract Homogenization with Diversity, Critique Without Killing, Document the Process Not a Conclusion.

### Guidelines (296 files)

*What rules apply when building.* Organized by **use case** — the phase of work where they apply, with [trigger-based filtering](guide/introduction/trigger-guide.md) for AI agents:

| Use Case | Guidelines | When to use |
|----------|-----------|-------------|
| Planning | 42 | Architecture, data modeling, choosing patterns |
| Implementing | 182 | Writing new code |
| Testing | 19 | Writing and structuring tests |
| Reviewing | 11 | Checking code quality, security, accessibility |
| Shipping | 10 | Pre-commit, pre-PR, packaging |
| Cookbook | 17 | Writing cookbook content (recipes, skills, agents) |
| Researching | 5 | Gathering, verifying, and recording trustworthy research |
| Brainstorming | 4 | Running ideation sessions with AI assistance |
| Storytelling | 6 | Writing narrative and explanatory content |

Each guideline has one source, under the use case it belongs to; a guideline that serves several use cases is reached from the others by link and trigger, never copied.

### Ingredients (48 files)

*The building blocks.* Atomic component specs defining individual UI components, panels, or infrastructure patterns with full detail: behavioral requirements, appearance, states, accessibility, configuration options, test vectors, and platform notes. Located in `cookbook/ingredients/`.

### Recipes (13 files)

*How things combine.* Compositions of configured ingredients into coherent features. Define how ingredients wire together: integration requirements, layout, shared state, and integration test vectors. Located in `cookbook/recipes/`.

### Compliance (10 categories, 81 checks)

*What to verify.* Curated indexes of guideline-derived checks grouped by concern: Security, User Safety, Performance, Best Practices, Access Patterns, Accessibility, Privacy & Data, Platform Compliance, Reliability, Internationalization.

### Workflows (6 files)

*How to work.* Branching, planning, implementation, verification, review.

## Cookbooks

A **cookbook** (`cookbook.json`) is a self-contained, platform-agnostic project definition. It defines *what* an app is — its structure, resources, and context — as a hierarchical manifest. Generation tools produce native, best-of-class code for any target platform (Swift/SwiftUI, Kotlin, C#/WinUI, etc.).

The manifest is the **single source of truth**. Ingredients and recipes are forked from this repo (the top-level cookbook), customized for the cookbook, and can be contributed back upstream. Resources (localization, icons, app config) are defined in platform-neutral JSON that generates to native formats per platform.

```
my-app-cookbook/
├── cookbook.json                # the manifest — defines everything
├── app/
│   ├── app.md                  # spec: app entry point
│   └── document-window/
│       ├── document-window.md  # spec: main window
│       ├── toolbar/
│       │   └── toolbar.md      # spec: formatting toolbar
│       └── editor/
│           └── editor.md       # spec: rich text editor
├── resources/
│   └── app-config.json         # generates to Info.plist, AndroidManifest, etc.
└── context/
    ├── decisions/              # architectural decisions
    └── research/               # design research and evaluations
```

See `references/cookbook.schema.json` for the manifest's JSON Schema (format 3: every manifest carries `format`, `id` and `rdid`, and a project keeps its `version`, `dirs`, `skip`, `designs` and `dependencies` beside them; `cookbook-project config upgrade` writes it from an older one), `references/index.schema.json` for `index.json`, and `references/artifact.schema.json` for an artifact's `artifact.json`. Two more cover design standards: `references/standard.schema.json` for a standard's `standard.json` (its name and the standard it adopts), and `references/standard-catalogue.schema.json` for the topic catalogue, `cookbook/standards/catalogue.json`. The catalogue lists the fifteen topics every standard answers, in order; this cookbook holds the catalogue and no standard of its own. Both of those schemas, like `cookbook.schema.json`, are hand-written. An implementation row of `index.json` may carry `topics`, the unit's record against its design standard: each topic that applies, with null until the unit is judged against it, then the topic's digest and the location's hash as they were at the judging. `cookbook-project designs record` writes it, and the index schema has the field, written by hand. The type list in `artifact.schema.json`, the per-type `required` clauses in its `meta.allOf` and the kind list in `index.schema.json` are generated from adtoolkit's type registry by its `tools/development/cookbook/cookbook-upkeep/scripts/generate_schemas.py`; change them there, not by hand. In `meta.allOf` the generator owns the entries whose `if` tests `type` alone and replaces them as a set on every run, so one of those written or edited by hand is lost. Every other entry of `meta.allOf` is hand-written and passes through untouched. A complete example lives at `references/examples/my-document-editor-cookbook/`.

## Where the tools come from

The tools that check, index and compile the cookbook are not in this repo. This repo holds the cookbook's content, its repo configuration and one rule; it holds no tool source and no skill of its own. The tools are two commands of the adtoolkit repo, in its `tools/development/cookbook/` group, and adtoolkit's `./install` installs them:

- **`cookbook-project`** works on one cookbook project, the repo holding a `cookbook/cookbook.json` (this repo is one). `cookbook-project check` validates it, `cookbook-project lint` lints it, `cookbook-project reindex` fills frontmatter and regenerates the indexes, `cookbook-project docs` and `cookbook-project skills build` compile its docs and skills, and `cookbook-project <kind> <verb> <artifact>` works on one artifact (kinds: `principles`, `guidelines`, `ingredients`, `recipes`, `designs`; `lint` and `approve` among the verbs). `cookbook-project --help` lists the rest: `code`, `dirs`, `dependencies`, `config`, `skills`.
- **`cookbook`** is the store of cookbook projects on a machine. `cookbook install` clones a project into the store and installs its skills globally; `cookbook update` pulls the clones; `cookbook list`, `status`, `path` and `uninstall` report on and remove them.

The authoring skills, `/create-artifact`, `/add-artifact`, `/repair-cookbook` and `/grow-cookbook`, are adtoolkit's too and are installed with it.

The cookbook tools read some of this repo's content as they run: `cookbook/principles`, `guide/introduction/conventions.md` and `glossary.md`, the two `_template.md` files under `cookbook/ingredients/` and `cookbook/recipes/`, the guidelines `cookbook/guidelines/cookbook/recipe-quality` and `cookbook/guidelines/implementing/ui/platform-design-languages`, and `tbd/compliance/*.md`. They read it from the managed clone of this repo that `cookbook install` makes and `cookbook update` fast-forwards to `main`; adtoolkit commits no copy of it, so a change to any of those reaches the tools when it is on `main` and the clone is updated. The tools declare the range of this repo's versions they are written against and warn when the clone is outside it. This repo's version is the `version` in `cookbook/cookbook.json` (there is no `VERSION` file); versionr bumps it there.

## Sibling Projects

### dev-team

Multi-agent development system, distributed as a Claude Code plugin. Orchestrates teams of specialist agents (13 domain experts + 6 platform experts) for product discovery, code generation, and linting.

All user-facing cookbook skills are provided by dev-team:

| Skill | Purpose |
|-------|---------|
| `/install-cookbook` | Onboarding — set up CLAUDE.md and install rules |
| `/configure-cookbook` | Manage preferences (recipe prompts, contribution prompts, optional rules) |
| `/plan-cookbook-recipe` | Interactive recipe design |
| `/contribute-to-cookbook` | Create a PR to the cookbook |
| `/validate-cookbook` | Validate cookbook integrity — frontmatter, references, indexes, placement |
| `/cookbook-help` | Interactive guide — setup status, content overview, troubleshooting |
| `/dev-team lint` | Lint artifacts against cookbook standards |

Repo: [agenticdevelopercookbook/dev-team](https://github.com/agenticdevelopercookbook/dev-team)

### agenticcookbookweb (moved to the adh monorepo)

The cookbook's public-facing website (React 19, TypeScript, Tailwind CSS 4) and the `update-website` sync skill have **moved into the `adh` monorepo** at `adh/websites/cookbook/`. The standalone `agenticcookbookweb` repo is deprecated, and this repo no longer ships an `update-website` skill or an automatic website-sync step.

## Repository Structure

```
cookbook/                # cookbook content root
  principles/            # 44 engineering principles
  guidelines/            # 296 use-case-organized guidelines
  ingredients/           # atomic component specs (building blocks)
  recipes/               # compositions of ingredients into features
  standards/             # catalogue.json: the topics every design standard answers (no standard here)
  index.md               # table of contents
guide/
  introduction/          # getting started, conventions, glossary
  appendix/              # research materials
references/              # external best-practices links, schemas (standard and standard-catalogue among them), examples
tbd/
  compliance/            # 10 compliance categories (81 checks)
  workflows/             # 6 workflow specs (plan, implement, verify, review)
README.md                # this file
.claude/                 # how the repo is worked on
  CLAUDE.md              # project instructions
  settings.json          # permissions
  rules/                 # one rule: always-use-worktrees-and-prs.md
```

## Working on the Cookbook

This repo has no skills of its own. The skills for working on the cookbook itself are adtoolkit's, installed by its `./install`. `/grow-cookbook` grows the cookbook an area at a time: it plans the area, researches each topic, writes it roled with each rule citing its research, reviews it and integrates it. `/create-artifact` drafts one artifact interactively, section by section (no research; use `/grow-cookbook` for anything researched). `/add-artifact` integrates a new or changed artifact: lint, approve, index, documentation counts. `/repair-cookbook` finds and repairs broken cross-references, stale frontmatter and dead index links.

Lint and approval are commands, not skills: `cookbook-project <kind> lint <artifact>` checks one artifact against its kind's formatting checks, and `cookbook-project <kind> approve <artifact>` lints it and, when nothing fails, stamps `approved-by` and `approved-date` (kinds: `principles`, `guidelines`, `ingredients`, `recipes`, `designs`).

## Contributing

To contribute recipes, use `/contribute-to-cookbook` (via the [dev-team plugin](https://github.com/agenticdevelopercookbook/dev-team)) — it handles both admin (push access) and external (fork-based) workflows automatically.

## License

MIT

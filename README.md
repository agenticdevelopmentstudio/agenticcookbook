# Agentic Developer Cookbook

A structured cookbook of principles, guidelines, ingredients, recipes, and workflows for AI-assisted multi-platform development. All content is markdown consumed directly by AI agents (Claude Code).

## Quick Start

### 1. Clone the cookbook

```bash
cd ~/projects
git clone git@github.com:agenticdevelopercookbook/cookbook.git
```

### 2. Install in your project

From your project directory, run the onboarding wizard (requires the [dev-team plugin](https://github.com/agenticdevelopercookbook/dev-team)):

```
/install-cookbook
```

This installs `cookbook.md` into your project's `.claude/rules/`, updates your CLAUDE.md, and offers recommended plugins. Everyone gets the full cookbook — no tiers, no partial installs.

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

The cookbook contains four types of **cookbook artifacts** — standalone markdown files with YAML frontmatter, named requirements, and change history. Each is stored as a source folder (`<name>/artifact.json` plus one file per section), the only committed form; `cookr compile` builds a doc or skill from it. Each artifact's identity is its UUID, and `cookbook/index.json` maps it to a readable rdid (`adc.principle.simplicity`) and its folder; links between artifacts store the UUID:

### Principles (44 files)

*How to think about engineering.* Foundational ideas that guide all technical decisions.

Simplicity, YAGNI, Fail Fast, Dependency Injection, Immutability, Composition over Inheritance, Separation of Concerns, SRP, Connascence, Conway's Law, Design for Deletion, DRY, Explicit over Implicit, Make Illegal States Unrepresentable, Errors as Values, Small Reversible Decisions, Tight Feedback Loops, Manage Complexity Through Boundaries, Least Astonishment, Idempotency, Native Controls, Open Source Preference, Make It Work/Right/Fast, Steel Thread First, Deliberate Prudent Technical Debt, Optimize for Change, Type Precedes Method, Domain-Stratified Trust, Independence Before Corroboration, Provenance at Generation Time, Cite the Claim Not the Document, Suppress Unsupported Confidence; and for ideation, Frame Before You Generate, Diverge Before You Converge, Defer Judgment and Go for Quantity, Human-First Ideation, Keep the Human at the Wheel, Break Fixation Deliberately, Bridge Distant Domains, Constraints as Creative Fuel, Counteract Homogenization with Diversity, Critique Without Killing, Document the Process Not a Conclusion.

### Guidelines (295 files)

*What rules apply when building.* Organized by **use case** — the phase of work where they apply, with [trigger-based filtering](guide/introduction/trigger-guide.md) for AI agents:

| Use Case | Guidelines | When to use |
|----------|-----------|-------------|
| Planning | 42 | Architecture, data modeling, choosing patterns |
| Implementing | 182 | Writing new code |
| Testing | 19 | Writing and structuring tests |
| Reviewing | 10 | Checking code quality, security, accessibility |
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

See `references/cookbook.schema.json` for the manifest's JSON Schema (format 2: every manifest carries `format`, `id` and `rdid`), `references/index.schema.json` for `index.json`, `references/artifact.schema.json` for an artifact's `artifact.json`, and `references/cookr-config.schema.json` for a repo's `.cookr.json`. Two more cover design standards: `references/standard.schema.json` for a standard's `standard.json` (its name and the standard it adopts), and `references/standard-catalogue.schema.json` for the topic catalogue, `cookbook/standards/catalogue.json`. The catalogue lists the fifteen topics every standard answers, in order; this cookbook holds the catalogue and no standard of its own. Both of those schemas, like `cookbook.schema.json` and `cookr-config.schema.json`, are hand-written. An implementation row of `index.json` may carry `topics`, the unit's record against its design standard: each topic that applies, with null until the unit is judged against it, then the topic's digest and the location's hash as they were at the judging. `cookr standard record` writes it, and the index schema has the field, written by hand. The type list in `artifact.schema.json`, the per-type `required` clauses in its `meta.allOf` and the kind list in `index.schema.json` are generated from adtoolkit's type registry by its `tools/development/cookbook/cookbook-upkeep/scripts/generate_schemas.py`; change them there, not by hand. In `meta.allOf` the generator owns the entries whose `if` tests `type` alone and replaces them as a set on every run, so one of those written or edited by hand is lost. Every other entry of `meta.allOf` is hand-written and passes through untouched. A complete example lives at `references/examples/my-document-editor-cookbook/`.

## Where cookr comes from

`cookr`, the tool that validates, indexes and compiles the cookbook, is not in this repo. This repo holds content and no tool source. cookr lives in the adtoolkit repo: the `cookr` command is `tools/development/cookbook/cookr/`, and its code is the engine in `tools/development/cookbook/shared/cookbook_engine/` and six tools that each hold their own subcommands, `tools/development/cookbook/cookbook-recipes`, `tools/development/cookbook/cookbook-upkeep`, `tools/development/cookbook/cookbook-skills`, `tools/development/cookbook/standard-conformance`, `tools/development/cookbook/standard-lookup` and `tools/development/cookbook/standard-author`. adtoolkit's `./install` installs it: the `cookr` command in `~/.local/bin`, the recipes-first reminder hook, and one skill per tool. `cookbook-recipes` covers building from recipes and extracting them (`prompt extract`, `scope`, `check`, `implements`, `confirm`, `status`, `coverage`, `inventory`, `arrangement`, `create`, `adopt`); `cookbook-upkeep` covers keeping a cookbook sound (`validate`, `lint`, `bump`, `relink`, `rename`, `convert`, `upgrade`, `update`, `id`, `diff`, `fold`, `roles`); `cookbook-skills` covers compiling and installing it (`compile`, `install`, `uninstall`, `skills`, `targets`, `render`, `payload`, `stamp`); `standard-conformance` covers design standards, through the one subcommand `standard`: `cookr standard lint` lists what is wrong with a repo's standards, `cookr standard compile` resolves the standard of each root group with the standards it adopts and writes the result under `cookbook/standards/_resolved/`, `cookr standard diff` lists the rules a compile added, changed, removed or moved, `cookr standard scan` runs a standard's `Scan:` lines over the code, `cookr standard units` lists each unit as current, stale, unjudged or ungoverned against its standard, and the units recorded under a topic still open, then apart those under a `reopened` topic with its pending question (its rules stay in force, so such a unit is judged against them as ever), and `cookr standard record` writes down which topics apply to a unit and which it was judged to conform to; the tool also ships an advisory commit hook that names what a commit's staged files fail, the scans it could not run, the units that are stale or unjudged, and those recorded under an open topic; `standard-lookup` covers reading a standard at design time, through the one subcommand `standard-lookup`: `cookr standard-lookup topics` lists the catalogue's topics for a root group with the status of each, and `cookr standard-lookup rules` gives each named topic's rules as the criteria a development contract takes, or the gap that says what is undecided; `standard-author` covers writing a standard, through the one subcommand `standard-author`: `cookr standard-author create` makes a new standard, `status` sets a topic's status, `rule` adds or replaces a decision, `override` adds or replaces an override of an adopted standard's rule, and `drop` removes either. A standard's topic entries are not compiled to skills by `cookr compile`, which passes over them: `cookr skills sync` registers each governed root group's compiled standard as one routed skill per topic.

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
  guidelines/            # 295 use-case-organized guidelines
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
```

## Repo Skills

Skills in `.claude/skills/` for working on the cookbook itself:

| Skill | Purpose |
|-------|---------|
| `/grow-cookbook` | Grow the cookbook an area at a time: plan the area, research each topic, write it roled with each rule citing its research, review it, integrate it |
| `/create-artifact` | Draft one artifact interactively, section by section (no research; use `/grow-cookbook` for anything researched) |
| `/add-artifact` | Integrate a new or changed artifact: lint, approve, index, documentation counts |
| `/approve-artifact` | Lint an artifact and stamp its approval |
| `/lint-artifact` | Lint an artifact against its type's formatting checks |
| `/repair-cookbook` | Find and repair broken cross-references, stale frontmatter and dead index links |
| `/install-cookbook-global` | Install `/install-cookbook` into `~/.claude/skills/` |

## Contributing

To contribute recipes, use `/contribute-to-cookbook` (via the [dev-team plugin](https://github.com/agenticdevelopercookbook/dev-team)) — it handles both admin (push access) and external (fork-based) workflows automatically.

## License

MIT

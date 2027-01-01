---
id: 7a3e1f2c-8b4d-4e6a-9c5f-1d2e3f4a5b6c
title: "Conventions"
type: reference
version: 2.11.0
status: accepted
language: en
created: 2026-03-27
modified: 2027-01-01
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "All conventions for file format, naming, cross-referencing, and authoring in this repository."
platforms: []
tags:
  - conventions
  - naming
  - frontmatter
  - format
depends-on: []
related: []
references:
  - https://datatracker.ietf.org/doc/html/rfc8141
  - https://go.dev/doc/modules/layout
  - https://docs.oracle.com/javase/tutorial/java/package/namingpkgs.html
  - https://maven.apache.org/guides/mini/guide-naming-conventions.html
  - https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/understanding_utis/understand_utis_conc/understand_utis_conc.html
  - https://semver.org
  - https://spdx.org/licenses/
  - https://www.dublincore.org/specifications/dublin-core/dces/
  - https://schema.org/CreativeWork
---

# Conventions

All conventions for file format, naming, cross-referencing, and authoring in this repository.

## File Format

Every markdown file starts with a YAML frontmatter block. The fields from `id` to `references`
are required. `approved-by`, `approved-date`, `triggers` and `activities` follow them when the
artifact carries them:

```yaml
---
id: <uuid>
title: <human readable title>
type: principle | guideline | ingredient | recipe | cookbook | workflow | reference
version: 1.0.0
status: wip | draft | review | accepted | deprecated
language: en
created: YYYY-MM-DD
modified: YYYY-MM-DD
author: <name>
copyright: YYYY Mike Fullerton
license: MIT
summary: <one-line description for search and tooltips>
platforms: []
tags: []
depends-on: []
related: []
references: []
approved-by: ""
approved-date: ""
triggers: []
---
```

### Field Definitions

| Field | Required | Description |
|-------|----------|-------------|
| `id` | Yes | UUID, globally unique, stable across renames and moves. The artifact's identity: every link stores it. |
| `title` | Yes | Human-readable title |
| `type` | Yes | One of: `principle`, `guideline`, `ingredient`, `recipe`, `cookbook`, `workflow`, `reference`, `compliance` |
| `version` | Yes | Semver. Major for breaking changes, minor for new content, patch for clarifications. Immutable once on main — changes require a version bump. |
| `status` | Yes | `wip` (actively being built — LLM consumers skip this content), `draft` (complete first pass, awaiting review), `review` (ready for feedback), `accepted` (stable), `deprecated` (superseded) |
| `language` | Yes | BCP 47 language tag. Default: `en` |
| `created` | Yes | ISO 8601 date. Immutable after creation. |
| `modified` | Yes | ISO 8601 date. Updated on every change. |
| `author` | Yes | Primary author name |
| `copyright` | Yes | `YYYY Mike Fullerton` |
| `license` | Yes | SPDX license identifier. Default: `MIT` |
| `summary` | Yes | One line that says what the artifact covers and when it applies. It becomes the compiled skill's description, which the skill build cuts at 1,024 characters, and is used in search results, tooltips, and index pages. |
| `platforms` | Yes | List of platforms this content applies to. Empty list `[]` if universal. Values: `swift`, `kotlin`, `typescript`, `csharp`, `python`, `windows`, `macos`, `ios`, `web` |
| `tags` | Yes | 1-5 lowercase tags for discoverability. Empty list `[]` if none. |
| `depends-on` | Yes | UUIDs of content that should be read first (see Identity below). Empty list `[]` if none. |
| `related` | Yes | UUIDs of related content ("see also"). Empty list `[]` if none. |
| `references` | Yes | External URLs referenced by this content. Empty list `[]` if none. |
| `ingredients` | Recipe only | UUIDs of the ingredients this recipe composes. Required when `type` is `recipe`. |
| `approved-by` | No | Approval stamp from `cookbook-project <kind> approve <artifact>` (kinds: `principles`, `guidelines`, `ingredients`, `recipes`, `designs`). Format: `"cookbook-project <version>"`; an artifact approved before that command existed carries `"approve-artifact <version>"`. Empty string `""` if not yet approved. An ingredient SHOULD carry it. (Stamped by `cookbook-project <kind> approve` only when the artifact's lint passes with no failure; not linted.) |
| `approved-date` | No | ISO 8601 date when the artifact was last approved. Empty string `""` if not yet approved. An ingredient SHOULD carry it. (Stamped by `cookbook-project <kind> approve` only when the artifact's lint passes with no failure; not linted.) |
| `triggers` | Guideline only | Activity or context tags that make this guideline relevant to an AI agent. A guideline SHOULD carry it, after `approved-date`. Empty list `[]` if not yet classified. Every value MUST come from the canonical trigger table in `guide/introduction/trigger-guide.md`. A classified guideline SHOULD carry one to five, from most specific to least specific. See [adc.guideline.cookbook.authoring.activity-triggers](cookbook:1b7b83f9-3b8a-46f7-81b7-9a55291a23a2). |
| `activities` | Principle only | The few moments when this principle changes what an agent does. Each entry adds the route `coding/<entry>` to its skill, so the agent meets it as that work starts. An entry is `implementing`, `planning`, `brainstorming`, `researching`, `testing` or `shipping`, optionally with a step below it (`researching/evidence`), or `when/<trigger>` for a trigger a guideline uses (`when/refactor`). A principle SHOULD carry it, after `approved-date`, and SHOULD list only where it bears directly. |

### Source Folders

Every principle, guideline, ingredient and recipe is stored as a source folder. The single
`.md` file described above is compiled from it on demand and is never committed:

```
<name>/
  artifact.json   format, meta (the frontmatter fields above) and the ordered part list
  intro.md        the `# Title` and its statement
  <section>.md    one part per `## ` section
  history.md      the Change History section
```

`artifact.json` carries `"format": 2`. The folder is the only committed form: edit its parts
directly, or compile a doc with `cookbook-project docs`, edit it, fold it back with
`cookbook-project <kind> convert --update <path>`, then delete the doc. `cookbook-project check` fails
while a compiled doc present beside its folder disagrees with it, and a committed compiled doc
fails the cookbook tools' tests.
The full format is in `docs/superpowers/specs/2026-10-03-artifact-source-folder.md`.

A doc has one title. A principle's or guideline's compiled doc carries it as the front-matter
`title` alone and leaves out `intro.md`'s `# Title`, because a front-matter title counts as the
level-1 heading (principle-formatting `pf-single-title`, guideline-formatting `single-h1`).
A compiled skill, and an ingredient's, recipe's or standard's doc, keeps the `# Title`.

### The Standard

Every artifact this cookbook adds or rewrites is written to one design, and the
artifacts written before it are being brought to it:

- **Roled parts.** A guideline or a principle gives each part a role (below), so
  it compiles to a builder, a reviewer and their two verifiers.
- **Named rules.** Each rule is a bullet of a `rules` part,
  `- **kebab-name**: … MUST|SHOULD|MAY …`, one rule to a bullet (see *Named
  Requirements*).
- **One source per topic.** A topic is written once, in one folder (see *One
  Source Per Topic*).
- **Research.** The topic is written from research kept in its `research/`
  folder, and each named rule cites the claims it stands on (see *Research*).

An artifact written before this design keeps working as it is: an unroled
artifact compiles as it always did, and one with no research is listed in
`cookbook/research-exempt.json` until its research is written. `/grow-cookbook`
writes new topics to the standard; `cookbook-project guidelines roles set` and
`cookbook-project guidelines roles lossless` (`principles roles` for a principle)
convert an existing one without losing a word.

### Roles

A part may carry a `role` in `artifact.json`: `rules`, `slots`, `how-to`, `examples`,
`review-focus`, `review-bar`, `build-bar`, `rationale` or `references`. The
intro and the history never carry one. An artifact with no role is compiled as
it always was. A guideline with roles may live under any use-case folder but
`guidelines/reviewing/`, which is folded into each topic and never roled; a
principle may carry roles too, an ingredient or a recipe never. A roled artifact
gives every other part a role, names each rule in its `rules` parts
(`- **kebab-name**: … MUST|SHOULD|MAY …`), and sets no `routes` and no `hosts/`.
`cookbook-project check` lists what is wrong. A roled guideline also has at least one part of each of
`rules`, `review-focus`, `review-bar` and `build-bar`; what each role holds is in the
`gf-roled-parts` rule of
[adc.guideline.cookbook.authoring.guideline-formatting](cookbook:99eb40d3-98a6-4213-9fee-f8a62694dba4).

A `slots` part is optional. It declares the values no source fixes, which a
team's lens sets: one item per slot, ``- `kebab-name`: <what the value is>``,
each named in backticks by the rule that requires it. The builder and the
reviewer carry it.

It compiles to four skills, each the intro plus the parts of its roles:

| Skill | Roles | Name |
|---|---|---|
| builder | `rules`, `slots`, `how-to`, `examples` | `<use-case>-<tail>` |
| build-verifier | `build-bar` | `verifying-build-<tail>` |
| reviewer | `rules`, `slots`, `review-focus` | `reviewing-<tail>` |
| review-verifier | `review-bar` | `verifying-review-<tail>` |

The builder keeps the name the artifact would have unroled; the other three
replace only its use case: `guidelines/planning/data/t` gives `planning-data-t`
and `reviewing-data-t`, and `principles/t`, which has no use case, keeps its
type: `principle-t` and `reviewing-principle-t`. Two artifacts whose skills would share a name, after a long name
is cut to the hosts' limit, are refused, each naming the other.

`rationale` and `references` go to each skill's linked reference files, never
its SKILL.md. Each skill has its own description and routes under its own use
case, with the artifact's own use case below it (`coding/reviewing/planning/data`; a
principle's `coding/reviewing/principles`). A builder writes the code, a reviewer reviews it, and each
verifier grades the other's work against its bar.

### Research

Every artifact is written from research on its topic, and the research is kept
in the artifact's folder, in `research/`:

- `research/research.json`: the research-results document
  (`guidelines/researching/evidence/research-results-document`). Its `claims`
  list holds one record per claim: `id` (kebab-case, unique), `question` (one of
  `best-practices`, `known-solutions`, `platform-guidelines`, `experts-view`),
  `claim`, `citations` (each with `title`, `author`, `publisher`, `date`, `url`,
  `accessed`), `source_type`, `quote`, `generated_by`, `query`, `trust`
  (`{"score": 0-100, "basis"}`) and `independence` (`multi-independent`,
  `single` or `uncorroborated`). Its `verdicts` list gives each rule
  checked its verdict, one of `supported`, `contradicted`, `unsupported`,
  `new`, `slot` (with the `slot` it names) or `split` (with its `question`
  and two or more `sides` of sourced claims), with the claims it rests on (at
  least one); every claim a rule cites is named by a verdict.
  An existing rule is recorded as a claim itself, its source the cookbook's
  own text at the topic's base commit. Old text is never evidence (rules 2
  to 4 of `rule-ownership-and-strength`): a `contradicted` rule is replaced
  from the research's claims; an `unsupported` rule leaves the guideline
  and returns to the team word for word, through the area's team-return
  file; a value no source fixes is a `slot`, and its prior value returns as
  the team's setting of it; sourced claims that disagree are a `split`, the
  rule standing at SHOULD naming both sides. `cookbook-project check` warns, never
  failing: `owner-decides` only for a rule citing a split's claim, the one
  question that goes to the owner; `prior-rule-kept` for a rule still citing
  the prior text, whose topic is re-run under the rules; and
  `unlabelled-owner-ruling` for a rule citing an owner ruling without its
  label.
- `research/research.md`: the same, readable, under four headings in this
  order: `## Best practices`, `## Known solutions`, `## Platform guidelines`,
  `## The expert's view`.

Each named rule cites the claims it stands on, once, at the end of its bullet:
`- **kebab-name**: … MUST … (claim: <id>)`, or `(claims: <id>, <id>)`. The
citation is provenance, not content: the compiled skills leave it out, and
`cookbook-project guidelines roles lossless` reads a rule without it, so a rule that gains its
citation is still verbatim.

A rule's name changes only through
`cookbook-project guidelines roles rename <folder> <old> <new>`,
which records `old -> new` in the top-level `rule_aliases` of `artifact.json`
(`{old: current}`; aliases never chain). A verdict or citation that names the
old name still resolves through it:
`cookbook-project guidelines roles rule <folder> <name>` prints
the current name, and exits 1 for a name that is neither a rule nor an alias.

`cookbook-project check --research <folder>` checks one folder's research alone,
without its rules' citations: the check at the end of research, before any
rule cites it.

Nothing compiles, walks or reads `research/` as a spec, so it never reaches a
doc or a skill. `/grow-cookbook` is the procedure that writes it.

**What `cookbook-project check` checks.** This cookbook is research-first: every
artifact needs its `research/` folder, unless it is named in
`cookbook/research-exempt.json`. That file lists the topics written before
research-first was ruled whose research is still to come. Each topic leaves the
list in the commit that adds its research, and nothing joins it: a topic written
now is written from its research. A listed topic that has its `research/`, that
is no artifact, or that is listed twice, is refused by name.

### One Source Per Topic

A topic has one folder. The same guideline written again under another use case
(`implementing/x/t` and `reviewing/x/t`) is a copy, and a copy is folded into
its surviving topic with `cookbook-project guidelines merge <copy> --into <topic>`: the copy's text the
topic lacks becomes new parts of the topic, the fold is recorded in the topic's
Change History, every link to the copy is redirected to the topic, and the copy
is deleted. The survivor is the topic under `implementing/`, then `planning/`,
`testing/`, `shipping/`, the other use cases, and `reviewing/` last; a topic
held only under `reviewing/<area>/` moves to `implementing/<area>/`.
`cookbook-project guidelines roles worklist --map <file> --batches <file> --new-rows <file>` lists every
topic with its survivor and its copies; it needs all three files (the specialities, the batches and the
topics still to be written) and exits 2 without them. The
reviewer a topic needs comes from its own `review-focus` and `review-bar` parts,
never from a second copy of the topic.

### Who Decides What

Three layers write the statements an agent follows: the engine owns mechanism, the cookbook owns
claims about practice and decides them by evidence, and a team owns its contracts and settings.
[adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d)
is the authority on who owns each kind of statement and what earns a rule its strength.

### Change History

Every file ends with a Change History section. `cookbook-project <kind> bump <path> --summary "<what changed>"`
raises the version, sets `modified` and adds the row deterministically:

```markdown
## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | YYYY-MM-DD | Name | Initial creation |
```

Each row corresponds to a version bump, and each row's date is an ISO 8601 date. The latest
version comes first. Once a version is on main, it is immutable.

### Compliance Section

Recipes and ingredients include a `## Compliance` section listing the guideline rules they were judged against, and the result for each. A guideline MAY include one. The rules are the guidelines' and principles' own named rules: there is no separate list of checks.

**Format:**

```markdown
## Compliance

| Check | Status | Category |
|-------|--------|----------|
| must-not-log-pii ([adc.guideline.implementing.security.sensitive-data](cookbook:22f1ca04-2d1d-4faf-8bf0-c6abcd60802c)) | passed | Security |
| must-support-keyboard-and-switch-control ([adc.guideline.implementing.accessibility.accessibility](cookbook:3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | passed | Accessibility |
```

**Rules:**
- Only list rules that are applicable, and omit entire categories that don't apply
- Status values: `passed`, `failed`, `partial`
- Each row names the rule, then links the guideline or principle that holds it: `<rule-name> ([<rdid>](cookbook:<uuid>))`. A row judged against a whole guideline is the link alone
- The Compliance section appears after Design Decisions and before Change History

**Architecture:** Recipes → guidelines → external standards. Recipes cite guideline rules; guidelines cite external standards (OWASP, WCAG, etc.).

The checks in `tbd/compliance/` are obsolete. Each one's rule is now a guideline's, as `tbd/compliance/guideline-map.json` lists. They stay only until no other cookbook cites them: MUST NOT cite one in new work.

### Standards Alignment

This format is aligned with:
- **Dublin Core** (ISO 15836): `id` → `dc:identifier`, `title` → `dc:title`, `author` → `dc:creator`, `summary` → `dc:description`, `tags` → `dc:subject`
- **Schema.org CreativeWork**: `version`, `dateCreated`, `dateModified`, `creativeWorkStatus`, `keywords`
- **SPDX** (ISO/IEC 5962): `license` field uses SPDX identifiers
- **SemVer 2.0.0**: `version` field

## Naming

### Identity: UUIDs and rdids

**The UUID is the identity.** Every artifact has a UUID (`id`), and so does every cookbook
(`id` in `cookbook/cookbook.json`). Every link stores UUIDs. Neither a name nor a path is ever
used as identity: both can change without breaking a link.

**The rdid is a readable name**, held once in the cookbook's index next to the UUID. It has the
form `<cookbook-rdid>.<type>.<path, dotted>`:

| Source folder | rdid |
|---------------|------|
| `cookbook/principles/simplicity/` | `adc.principle.simplicity` |
| `cookbook/guidelines/planning/testing/test-pyramid/` | `adc.guideline.testing.test-pyramid` |
| `cookbook/ingredients/ui/components/empty-state/` | `adc.ingredient.ui.components.empty-state` |
| `cookbook/recipes/ui/windows/settings-window/` | `adc.recipe.ui.windows.settings-window` |

This cookbook's rdid is `adc`. `cookbook-project <kind> rename <uuid|rdid> <new-rdid>` renames an rdid: it rewrites
one index entry and refreshes the labels that show it; no link changes. `cookbook-project <kind> show <uuid|rdid>`
looks an artifact up in either direction.

Moving an artifact takes two steps. First move its folder; skill routes follow the folder path.
Then `cookbook-project reindex` records the new path, and `cookbook-project <kind> rename` gives it the matching rdid. The rdid
never changes on its own, so a move without a rename keeps the old name.

### The Index

Each cookbook has `cookbook/cookbook.json` (`format`, `id`, `rdid`) and `cookbook/index.json`.
The index is edited only through `cookbook-project` commands, never by hand. Each entry, keyed by UUID,
holds the artifact's `kind`, `rdid` and `path`, and the code that implements it:

- `cookbook-project reindex` writes `rdid` and `path` from the source folders, stores authored rdids as
  UUIDs, and regenerates the INDEX pages.
- `cookbook-project ingredients implements <uuid|rdid> <location> --platform <p>` (`recipes implements`
  for a recipe) records an implementation;
  `--remove <location>` drops one.
- `cookbook-project ingredients confirm <uuid|rdid>` (`recipes confirm` for a recipe) records the implementations as conforming to the artifact's
  current version.
- `cookbook-project check` checks that every link resolves, the index matches the folders, and
  implementations exist.

The index's `foreign` map caches the rdid of every foreign UUID this cookbook links to. The
schemas are `references/cookbook.schema.json` and `references/index.schema.json`.

### Link Forms

People and agents write rdids; the tools store UUIDs.

| Where | Local | Foreign (another cookbook) |
|-------|-------|----------------------------|
| `depends-on`, `related`, `ingredients` | `"<artifact-uuid>"` | `"<cookbook-uuid>/<artifact-uuid>"` |
| In text | `[<rdid>](cookbook:<artifact-uuid>)` | `[<rdid>](cookbook:<cookbook-uuid>/<artifact-uuid>)` |

The in-text label is a cached rdid for the reader; `cookbook-project <kind> rename` refreshes it. An in-text link
names a whole artifact or check and carries no fragment.

### Fragments — Addressing Sections Within a Document

Use short-form `#` fragments to reference sections and items within the same document:

```
#requirements/ordered-list
#states/error
```

To point at a section of another artifact, link the artifact and name the section in prose:
`the ordered-list requirement of [adc.ingredient.ui.components.ai-chat-control](cookbook:f9f12465-9f73-40ef-b9f6-d124090781f5)`.

| Section | Fragment pattern |
|---------|-----------------|
| Overview | `#overview` |
| Requirements | `#requirements/<name>` |
| Appearance | `#appearance/<property>` |
| States | `#states/<state-name>` |
| Platforms | `#platforms/<platform>` |
| Accessibility | `#accessibility/<item>` |
| Test vectors | `#test-vectors/<id>` |
| Configuration | `#configuration/<option>` |
| Edge cases | `#edge-cases/<name>` |
| Logging | `#logging/<event>` |
| Localization | `#localization/<key>` |
| Feature flags | `#feature-flags/<flag>` |
| Analytics | `#analytics/<event>` |
| Privacy | `#privacy` |
| Ingredients | `#ingredients/<name>` |
| Integration requirements | `#integration-requirements/<name>` |
| Layout | `#layout` |
| Shared state | `#shared-state/<state>` |
| Integration test vectors | `#integration-test-vectors/<id>` |
| Design decisions | `#design-decisions/<name>` |
| Change history | `#change-history/<version>` |

### Named Requirements

Requirements use descriptive kebab-case names, not sequential numbers. Format: `**<name>**: <description>`

```markdown
- **ordered-list**: The control MUST maintain an ordered list of messages.
- **scroll-to-bottom**: The control MUST auto-scroll to the newest message.
```

Constraints:
- Names MUST be unique within the artifact
- Names MUST be kebab-case (URL-safe)
- Names SHOULD be descriptive of the requirement's subject

**Cross-referencing requirements:**

Between documents: `See the ordered-list requirement of [adc.ingredient.ui.components.ai-chat-control](cookbook:f9f12465-9f73-40ef-b9f6-d124090781f5)`

Within the same document: `Validates: #requirements/ordered-list`

### File Naming Rules

- **kebab-case** for all filenames: `file-tree-browser.md`
- **Descriptive names**: the filename describes what the thing **is**, not what it does
- **No numeric prefixes**: the path provides the hierarchy
- **`.md` extension** for all content files
- **`index.md`** for landing pages (lowercase)

### Cookbook Directory Naming

Standalone cookbook directories MUST use the suffix `-cookbook`. For a source repository named `my-app`, the cookbook directory is `my-app-cookbook/`. This distinguishes cookbooks from other directories and makes the project type immediately recognizable.

A cookbook that specifies code in its own repository (a library cookbook, `structure.kind: library`) is instead that repository's `cookbook/` directory. Its directory tree mirrors the arrangement of the code, and each spec is a source folder named by its file name alone. No spec carries a Reference Implementations table: the code that implements it is recorded in the cookbook's `index.json` with `cookbook-project ingredients implements <uuid|rdid> <location> --platform <p>` (`recipes implements` for a recipe), and `cookbook-project ingredients confirm` (or `recipes confirm`) marks it as conforming to the current version. A compiled doc or skill shows those rows as a derived `## Reference Implementations` section. Where the code lives is the project's settings: the project file, `cookbook/cookbook.json`, lists its `dirs` (`cookbook-project dirs add <path> --platform <p> --kind <k> --group <g>`), and `cookbook-project code coverage` reports source files under them that no spec's implementations claim. A cookbook with no code of its own (this one) has no `dirs`.

```
my-repo/
├── cookbook/
│   ├── cookbook.json          # format, id, rdid; structure.kind: library; dirs: where the code lives (path, platform, kind, group)
│   ├── index.json             # every artifact's UUID, rdid, path and implementations
│   └── ai-plugin-kit/
│       ├── ai-plugin/         # a source folder: artifact.json + one .md per section
│       └── models/
│           └── model-capability/
└── packages/...               # the code the implementations point at
```

```
my-app-cookbook/
├── cookbook.json
├── app/
│   └── ...specs...
└── context/
    └── ...research...
```

### Cross-Referencing

Use an in-text link for cross-document references: `See [adc.guideline.testing.test-pyramid](cookbook:f3ae65a6-f51d-4e42-8f79-fa8097dd3480)`

Use short-form fragments for within-document references: `See #requirements/ordered-list`

In the `depends-on`, `related` and `ingredients` meta fields, list UUIDs. An rdid may be written
there; `cookbook-project reindex` replaces it with the UUID:

```json
"depends-on": [
  "ce2af25c-4f18-41ae-91b9-342e363449b3",
  "22729bee-7ab4-4648-aa5a-2beef067d0c3"
],
"related": ["f3ae65a6-f51d-4e42-8f79-fa8097dd3480"]
```

## Platform Notes

A recipe carries one bullet per platform under `## Platform Notes`:
SwiftUI, Compose, React/Web, AppKit / UIKit, and WinUI 3. An ingredient MUST
cover at least SwiftUI, Compose and React/Web, and SHOULD carry a bullet for each
of those five platforms it targets; a single-platform ingredient lists only its
target. A platform with nothing to add SHOULD say so in one line. See
[adc.guideline.cookbook.authoring.ingredient-formatting](cookbook:2c5ee8e0-9da5-4b44-9f87-51962abe76ab).
The **WinUI 3** bullet
is required for any recipe counted by `cookbook-project code coverage`; a recipe with an empty
WinUI 3 bullet reports as `partial`.

## RFC 2119 Keywords

Use RFC 2119 keywords for behavioral requirements. They make a requirement easy to spot, though
normative text does not need them:

- **MUST** / **MUST NOT**: An absolute requirement and an absolute prohibition. Follow every MUST.
- **SHOULD** / **SHOULD NOT**: A recommendation and a negative recommendation. Valid reasons to
  deviate can exist; weigh the full implications first. Address every SHOULD unless there is a
  documented reason to skip it.
- **MAY**: Truly optional behavior, permitted but not obligatory.

Write each keyword in UPPERCASE. Use MUST, not SHALL. Write a prohibition as MUST NOT, never
"MUST not" or "MAY NOT". By default a broken MUST is a lint FAIL, a missed SHOULD a WARN, and only
FAIL findings block approval. The full rules are in
[adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad).
What earns a rule its strength is set by
[adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d).

## Template Variables

Content uses `{{placeholder}}` tokens for consumer-specific values. Never hardcode app-specific values.

| Variable | Example | Purpose |
|----------|---------|---------|
| `{{app_name}}` | `MyApp` | Application name (PascalCase) |
| `{{app_name_lower}}` | `myapp` | Application name (lowercase) |
| `{{org_package}}` | `company.myapp` | Package/bundle identifier root |
| `{{bundle_id}}` | `com.company.app` | Bundle/package identifier |
| `{{app_scheme}}` | `myapp` | URL scheme for deep links |
| `{{app_prefix}}` | `myapp` | Prefix for feature flag keys |
| `{{app_domain}}` | `example.com` | Web domain for verified app links |
| `{{api_base_url}}` | `https://api.example.com` | Production API URL |
| `{{db_name}}` | `myapp.db` | Local database filename |

## Design Decisions

Any choice that affects behavior or structure must be explicitly noted and approved. Record approved decisions in the relevant file's **Design Decisions** section so all implementations stay consistent.

Format:
```markdown
**Decision**: Description of the choice.
**Rationale**: Why this choice was made.
**Approved**: yes | pending
```

A decision is `pending` while it is proposed, and `yes` once its stakeholders agree.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 2.11.0 | 2027-01-01 | Mike Fullerton | Compliance is part of the guidelines: a Compliance row cites a guideline's own rule, and the separate compliance checks are obsolete |
| 2.10.0 | 2026-12-30 | Mike Fullerton | `activities`: a principle names the activities it is routed at |
| 2.9.2 | 2026-12-12 | Mike Fullerton | `guidelines roles worklist` is shown with the three files it requires |
| 2.9.1 | 2026-12-12 | Mike Fullerton | The commands are `cookbook-project`'s: every command named here is one of its commands, `approved-by` is stamped by `cookbook-project <kind> approve`, and a project's code dirs are the `dirs` of `cookbook/cookbook.json` |
| 2.9.0 | 2026-12-07 | Mike Fullerton | Matched to the principle-formatting and guideline-formatting research (Q12): a principle's or guideline's doc carries its title once, as the front-matter `title`; the summary says what and when, with no ~120-character size |
| 2.8.0 | 2026-12-06 | Mike Fullerton | Matched to the guideline-formatting research (Q12): RFC 2119 keywords make a requirement easy to spot, but normative text does not need them (RFC 8174) |
| 2.7.0 | 2026-12-06 | Mike Fullerton | The rules decide: the `slots` role and its two skills; the `slot` and `split` verdicts; contradicted rules replaced, unsupported rules returned to the team; `owner-decides` only for a real split, with `prior-rule-kept` and `unlabelled-owner-ruling`; a rule renamed only through `roles rename`, its old name kept in `rule_aliases` |
| 2.6.0 | 2026-12-01 | Mike Fullerton | Who Decides What: a short pointer naming the three layers (engine: mechanism; cookbook: claims about practice, decided by evidence; team: its contracts and settings); it and RFC 2119 Keywords link the researched rule-ownership-and-strength guideline as the authority |
| 2.5.0 | 2026-11-21 | Mike Fullerton | Matched to the researched authoring guidelines: approval fields are not required, triggers follow activity-triggers, ingredients carry Compliance and a guideline may, ingredient Platform Notes, keyword meanings and case, history newest first, `{{app_domain}}` |
| 2.4.0 | 2026-11-19 | Mike Fullerton | The standard: roled parts, named rules, one source per topic and research; copies are folded with `fold`; a cookbook with `research-exempt.json` is research-first, and that file lists every topic still owed research |
| 2.3.3 | 2026-11-16 | Mike Fullerton | `approved-by` and `approved-date` are written by /approve-artifact after lint, so lint does not check them |
| 2.3.2 | 2026-11-16 | Mike Fullerton | Research: every verdict names a claim; a rule the research cannot support cites itself as a claim and is warned for the owner; `validate --research` checks research alone |
| 2.3.1 | 2026-11-16 | Mike Fullerton | Research: the citation ends its rule, is left out of skills and ignored by `roles lossless`; every cited claim has a verdict; the exemption list only shrinks |
| 2.3.0 | 2026-11-16 | Mike Fullerton | Research: each artifact keeps its research in `research/`, each named rule cites a claim of it, and `validate` checks every roled or researched artifact until Task 8b brings in the rest |
| 2.2.0 | 2026-11-16 | Mike Fullerton | Roles: a roled guideline may live under any use case but reviewing, and a principle may be roled; the builder keeps its name and two topics whose skill names collide are refused |
| 2.1.0 | 2026-11-15 | Mike Fullerton | Roles: a part may carry a role, and a roled guideline compiles to a builder, a reviewer and their two verifiers |
| 2.0.0 | 2026-11-09 | Mike Fullerton | Format 2: UUID identity, rdids and index.json replace `domain`; implementations live in index.json and code roots in the repo's tool config file; compiled docs are not committed |
| 1.7.0 | 2026-10-03 | Mike Fullerton | Source folders: artifacts are stored as folders and the .md is compiled from them |
| 1.6.0 | 2026-09-25 | Mike Fullerton | Library cookbooks: Reference Implementations section and cookbook.json code block |
| 1.5.0 | 2026-04-09 | Mike Fullerton | Add triggers field for guideline-type artifacts |
| 1.4.0 | 2026-04-06 | Mike Fullerton | Rename concoction to cookbook; add cookbook type to enum |
| 1.3.0 | 2026-04-05 | Mike Fullerton | Add ingredient, recipe (composition), and concoction types; rename cookbook-project to concoction |
| 1.2.0 | 2026-04-04 | Mike Fullerton | Add approved-by and approved-date frontmatter fields |
| 1.1.0 | 2026-04-02 | Mike Fullerton | Add cookbook project directory naming convention (-cookbook-project suffix) |
| 1.0.0 | 2026-03-27 | Mike Fullerton | Initial consolidation from 5 separate convention files |

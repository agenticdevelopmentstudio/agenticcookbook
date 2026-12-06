# Research brief: cookbook-formatting

- **Area:** `cookbook/authoring`
- **Topic:** `cookbook-formatting` (existing, integrated once; this is a whole-topic re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`; the old run is archived in `run-1/`)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/cookbook-formatting`
- **Base commit:** `b4b0dac67452d9cbce20f757133c7d0043293b2a` (`base.txt`)
- **Research type:** Technology / software (intent Do; domain data-format validation; method specification and tool documentation).
- **Research bar:** *Technology / software*, no escalation (owner ruling, Owner question 5: "no escalation for any topic. Each keeps its proposed bar.").

## Scope

The `cookbook.json` manifest: a cookbook's identity and, for a project
cookbook, the application, plugin, widget or library it assembles from
recipes and ingredients. `references/cookbook.schema.json` is a reference
file, not an artifact (plan, *Overlaps*); a rule that defers to it is
judged on whether the practice of deferring to a schema is supported.

**Not this topic's, cite never restate:**
- keyword case (RFC 8174) and the severity a rule's keyword gives a lint
  finding: `cookbook/guidelines/cookbook/authoring/requirement-keywords`
  (owner ruling Q10 + Q11). Judge only the structural part of a rule that
  rests on them, and say so in the verdict's research.md line.
- who owns a statement, what earns a rule its strength, how a value no source
  fixes becomes a slot, and how rules are renamed and merged:
  `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`.


## Research questions (from the area plan, verbatim)

1. Best practice: how should a manifest that assembles components into an application be validated: required fields, identifiers, semantic versions, relative paths, dependency graphs without cycles?
2. Known solutions: how do JSON Schema validators (draft 2020-12, ajv, python-jsonschema) and manifest linters (package.json, Cargo.toml, npm and Cargo's own checks) validate a manifest's schema, UUIDs, semver fields, paths and cycles, and which of the draft's 13 checks belong in `references/cookbook.schema.json` rather than in prose?
3. Platform guidelines: what do the JSON Schema specification, RFC 9562 (UUIDs), Semantic Versioning 2.0.0 and RFC 3986 (URI references) require of the fields the manifest holds?
4. The expert's view: what do schema authors say about keeping a manifest's rules in its schema versus in a written guideline, and how the two stay in step?

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the specifications the manifest's fields
rest on (JSON Schema draft 2020-12, RFC 9562 UUIDs, Semantic Versioning
2.0.0, RFC 3986 URI references, RFC 8259 JSON) and the manifest formats and
validators of the package ecosystems (npm `package.json`, Cargo
`Cargo.toml`, ajv, python-jsonschema).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, the vendors' own documentation) come before secondary ones; a secondary source only for what no primary source covers, said so in the claim's trust basis.
- This is fresh research. The artifact's present `research/` is replaced by yours: never copy a claim, quote or verdict from it, and never treat the rules below, or any cookbook text, as a source.
- Verify every rule below. Each is quoted **verbatim**, with the file it is in and the base commit, as a claim to check, never as a source. The rule's citation, at the end of its bullet in the file, is left out of the quote: it pointed at the research being replaced.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Settle each verdict by the rules in the research prompt (rule 2 strength, then rule 4 slot, then a real split). A MUST is `supported` only by a source that requires the practice; sources that recommend it make the rule `contradicted`, to be written at SHOULD. A rule that fixes a value (a number, a cap, a list a team could choose otherwise) that the sources support having but do not fix is a `slot`, naming its `-prior` claim.
- A rule that is a tool's behaviour (what `cookr` compiles, indexes or validates) rather than a practice: judge whether the research supports the practice it encodes; where no outside source speaks to it at all, it is `unsupported` with its `-prior` claim, and research.md says why.
- Find what the topic is missing: practice the research finds that no rule covers, each a `new` verdict naming the rule stage 3 will write, at the strength its sources support.
- A rule's `-prior` claim: `url` `git:b4b0dac67452d9cbce20f757133c7d0043293b2a:cookbook/guidelines/cookbook/authoring/cookbook-formatting/rules.md`, `title` `cookbook-formatting (rules.md)`.

## Rules to verify

Each rule below is named; the names are fixed from here on. Rules marked
**no RFC keyword** have no MUST, SHOULD or MAY in their text (outside code
spans).

### From `cookbook/guidelines/cookbook/authoring/cookbook-formatting/rules.md` at `b4b0dac67452d9cbce20f757133c7d0043293b2a`

1. **cf-valid-json**:
   > The file MUST be valid JSON: text that conforms to the JSON grammar of RFC 8259, which every conforming JSON parser accepts.

2. **manifest-is-utf8-without-bom**:
   > The file MUST be encoded in UTF-8 and MUST NOT begin with a byte order mark (U+FEFF).

3. **no-duplicate-member-names**:
   > The member names within each object of the file SHOULD be unique: software that reads an object with duplicate names behaves unpredictably, and a schema validator sees only the member its parser kept.

4. **cf-schema-valid**:
   > The file MUST validate against `references/cookbook.schema.json`, checked with a real JSON Schema validator.

5. **cf-required-identity-fields**:
   > The identity fields MUST be present in every manifest: `format` (`2`), `id` and `rdid`.

6. **cf-format-is-integer**:
   > The manifest format MUST be the whole number `format`, not a semver string: the version programs compare is kept apart from the version people read.

7. **cf-uuid-format**:
   > The `id` field MUST be a valid UUID (RFC 4122). It is the cookbook's identity: a foreign link names it (`<cookbook-uuid>/<artifact-uuid>`), and it stays stable even if the cookbook directory is renamed.

8. **uuid-compared-not-parsed**:
   > Tools SHOULD treat the `id` and every `source.id` UUID as opaque: compare them without regard to letter case, and not parse their fields for meaning.

9. **cf-rdid-format**:
   > The `rdid` MUST be one lowercase kebab-case segment (`adc`); it is the first segment of every rdid in the cookbook's index.

10. **cf-type-field**:
   > The `type` field MUST be `\"cookbook\"`. This distinguishes project cookbook manifests from other JSON files in the repository.

11. **cf-required-project-fields**:
   > A project cookbook MUST also have `type`, `name`, `version`, `description`, `author`, `license`, `created`, `modified` and `platforms`.

12. **cf-dependencies-in-cookr-config**:
   > Dependencies MUST NOT be listed in `cookbook.json`. Cookbooks this one links into are not listed here: they are `dependencies` in the repo's `.cookr.json` (`references/cookr-config.schema.json`).

13. **cf-semver-fields**:
   > The `version` field MUST be a valid semver string matching the pattern `^\d+\.\d+\.\d+$`.

14. **version-is-semver**:
   > Every `version` in the manifest SHOULD be a Semantic Versioning 2.0.0 version, as Swift Package Manager and npm require of a package version: three numeric parts, as Cargo requires, each a non-negative integer with no leading zeroes (`1.2.3`, never `01.2.3`), which semver.org's suggested regular expression checks.

15. **released-version-is-immutable**:
   > Once a version of a cookbook is released, its contents MUST NOT be modified: any change is released under a new `version`.

16. **cf-structure-present**:
   > The `structure` field MUST be present and contain at least a `description` field. The structure is the root of the element tree — without it, the cookbook defines nothing to build.

17. **cf-structure-kind**:
   > When present, `structure.kind` MUST be one of `app`, `library`, `plugin`, `widget`. It names what the cookbook assembles. A `library` cookbook specifies a set of reusable components rather than one product.

18. **cf-library-tree-is-arrangement**:
   > A `library` cookbook MUST be arranged by its directory tree. In a `library` cookbook the directory tree under the cookbook directory is the arrangement: each directory is a group of components and each ingredient or recipe file is one component, named by its file name.

19. **cf-library-tree-mirrors-code**:
   > The tree SHOULD mirror the arrangement of the code its implementations (in `index.json`) point at.

20. **cf-library-elements-consistent**:
   > `structural-elements` MAY be omitted; when present it MUST NOT contradict the directory tree.

21. **cf-spec-paths-valid**:
   > Every `spec` field in the structure tree MUST reference an existing markdown file (relative to the cookbook directory).

22. **relative-paths-stay-inside-the-cookbook**:
   > Every relative path in the manifest (`spec`, a resource's `path`, a context entry's `path`) SHOULD, once its `.` and `..` segments are resolved, point at the exact file it names inside the cookbook directory, never climb out of it.

23. **cf-source-domains**:
   > Every `source.id` field MUST be the UUID of an ingredient or recipe, written `<cookbook-uuid>/<artifact-uuid>` when it is another cookbook's, and MUST resolve in that cookbook's `index.json`. Source provenance ties forked specs back to their cookbook origin.

24. **cf-no-circular-deps**:
   > The `depends-on` dot-paths in the structure tree MUST NOT form circular dependencies, direct or indirect. Circular dependencies make build ordering impossible.

25. **cf-code-roots**:
   > `cookbook.json` MUST NOT carry a `code` block: code roots are tool configuration and live in the repo's `.cookr.json` (`references/cookr-config.schema.json`).

26. **cf-code-root-fields**:
   > There, each root MUST name an existing directory (`path`, relative to the repository root) and a `platform` (`macos`, `ios`, `apple`, `web`, `android`, `windows`, `linux`, `python`), and MAY give a `kind` (`ui` or `logic`), a `group` (the cookbook folder its recipes belong in) and an `ignore` list of globs; top-level `ignore` globs apply to every root.

27. **cf-code-root-coverage**:
   > Every source file under a root MUST be covered by some artifact's implementations; `cookr coverage` reports the files that are not.

28. **semantic-checks-in-code**:
   > A check standard JSON Schema cannot express (comparing one field with another, finding a cycle in `depends-on`, finding that a path or a `source.id` resolves) SHOULD be made in cookr's code on the parsed manifest, beyond schema validation, not through a non-standard keyword such as Ajv's `$data`.

29. **report-every-error**:
   > cookr SHOULD report every validation error in a manifest, not only the first, and SHOULD report a `depends-on` cycle by the nodes on it, the first and the last the same.

30. **schema-dialect-2020-12**:
   > `references/cookbook.schema.json` SHOULD declare its dialect in its root with `"$schema": "https://json-schema.org/draft/2020-12/schema"`: its IETF successor is a draft not ready to replace it, though SchemaStore's catalogue still recommends draft-07.

31. **schema-has-stable-absolute-id**:
   > The schema's root SHOULD carry an `$id` that is an absolute URI, and the schema for a new format version SHOULD be published beside the old one rather than over it.

32. **schema-required-identity**:
   > The schema MUST list `format`, `id` and `rdid` in its top-level `required`.

33. **schema-format-const-2**:
   > The schema MUST pin `format` to the integer `2` with `"const": 2`.

34. **schema-id-uuid-pattern**:
   > The schema SHOULD give `id` a string pattern, anchored with `^` and `$`, that matches the hex-and-dash UUID form: 8, 4, 4, 4 and 12 hex digits joined by hyphens.

35. **schema-source-id-pattern**:
   > The schema SHOULD give `source.id` a string pattern, anchored with `^` and `$`, that matches a hex-and-dash UUID, optionally preceded by another and a slash (`<cookbook-uuid>/<artifact-uuid>`).

36. **schema-rdid-pattern**:
   > The schema MUST give `rdid` a string pattern, anchored with `^` and `$`, that admits only a lowercase letter followed by lowercase letters, digits and hyphens.

37. **schema-version-pattern**:
   > The schema MUST type `version` as written here: "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "description": "Cookbook version (semver)" }

38. **schema-license-spdx**:
   > A manifest's `license` SHOULD name its license in SPDX terms, with the SPDX License List's standard short identifiers, as npm's and Cargo's license fields do.

39. **schema-date-format**:
   > The schema SHOULD check `created` and `modified` as RFC 3339 full-dates (`YYYY-MM-DD`), the profile of ISO 8601 that JSON Schema's `"format": "date"` names; `"format": "date"` alone asserts nothing while format assertion is off (see `enable-format-assertion`).

40. **enable-format-assertion**:
   > Every field whose check rests on `format` SHOULD either be validated with format assertion turned on (python-jsonschema with a format checker hooked into its validator and the packages its formats need installed, or Ajv with the ajv-formats plugin, which supplies `uuid`, `date` and `uri-reference`) or carry a `pattern` as well: by default `format` asserts nothing, and python-jsonschema passes a format whose checker package is missing.

41. **schema-closed-objects**:
   > Where the schema closes an object with `"additionalProperties": false` (as it closes the top-level object, `context`, `structural-element`, `source`, `resource` and `context-entry`), it SHOULD be to report a misspelt key rather than ignore it, a choice made for that object and not by reflex.

42. **closed-objects-keep-an-extension-point**:
   > The schema MAY leave the manifest an open member for other tools' data, which cookr neither reads nor rejects, as Cargo leaves its `package.metadata` table open, so a property a newer tool adds need not be an error; a closed object meant to be extended through `allOf` MAY be closed with `unevaluatedProperties`, which sees the properties its subschemas declare, where `additionalProperties` sees only those declared beside it.

43. **validate-the-schema-strictly**:
   > The schema itself SHOULD be compiled strictly, so an unknown or misspelt keyword in it is an error, as Ajv's strict mode makes it by default, rather than an annotation that constrains nothing, as JSON Schema 2020-12 says unknown keywords should be treated.

44. **schema-paths-are-strings**:
   > The schema SHOULD type `spec`, a resource's `path` and a context entry's `path` as strings holding relative-path references (no leading `/`), resolved against the cookbook directory as a manifest's path is resolved against its manifest, and MAY mark them `"format": "uri-reference"`, the format that accepts relative references.

45. **schema-structure-kind-enum**:
   > The schema MUST type `structure.kind` as written here: "kind": { "type": "string", "enum": [ "app", "library", "plugin", "widget" ], "description": "What the element is. Set on the top-level structure; a library's directory tree is its arrangement and its elements MAY be omitted" }

46. **schema-depends-on-dot-paths**:
   > The schema MUST type `depends-on` as written here: "depends-on": { "type": "array", "items": { "type": "string" }, "description": "Dot-path structural element keys this element depends on" }

47. **depends-on-items-unique**:
   > The schema MAY mark each `depends-on` array `"uniqueItems": true`, so a list that names the same element twice fails.

48. **schema-has-positive-and-negative-tests**:
   > The schema SHOULD ship with positive test manifests, which must validate, and MAY ship negative ones, which must fail, every one run against the schema with a real validator; the validator itself MAY be checked against the JSON Schema Test Suite.

49. **schema-association-declared**:
   > A `cookbook.json` MAY name its schema with a top-level `$schema` member, which editors such as VS Code use to associate the file with its schema; the other way is VS Code's `json.schemas` setting.

50. **guideline-generated-from-schema**:
   > The schema rules of this guideline MAY be generated from `references/cookbook.schema.json` by a tool that writes documentation from a JSON Schema, as Cloudflare generates its API documentation from the schemas that describe the API.

The devteam's text adds no rule: the area has no speciality (`reference.json`
is `[]`), so no speciality sentence is quoted under this topic.

## What to look for that no rule covers

For example (each only if the research finds it): a manifest's own schema version; unknown fields; a lock or resolved form;
the values a manifest leaves to its owner.


# Cookbook Formatting

A cookbook's `cookbook.json` is UTF-8 JSON with no byte order mark. It carries the identity fields the team names, an RFC 9562 UUID and a Semantic Versioning version, and once a version is released it is never changed. Its `depends-on` graph has no cycle, and its relative paths stay inside the cookbook. The manifest is checked against a JSON Schema that declares its dialect, anchors its patterns and is compiled strictly. Code then makes the checks a schema cannot, such as path resolution and cycle finding, and every error is reported, not only the first.

A manifest, its schema and the tools that check them conform to this guideline when they keep every MUST rule in `## Rules` and keep each SHOULD rule or record why they do not; the keywords mean what [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) says they mean. `## Rules` is the normative part, and `## Slots` declares the settings its rules name. The reviewer and build parts restate the rules as checks, and every other part is informative.

This guideline covers the format of a cookbook manifest (`cookbook/cookbook.json` or a project cookbook's `cookbook.json`), the JSON Schema that describes it (`references/cookbook.schema.json`) and the checks a tool such as cookr makes on the two. How a guideline is laid out belongs to [adc.guideline.cookbook.authoring.guideline-formatting](cookbook:99eb40d3-98a6-4213-9fee-f8a62694dba4), and who owns a rule, what earns its strength and how a slot is set belong to [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d). The frontmatter of an artifact, as distinct from a manifest, is described in `guide/introduction/conventions.md`.


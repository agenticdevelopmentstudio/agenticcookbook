
This part is informative: it lists what a complete review covers.

- Every MUST rule is kept, with no exception: `cf-valid-json`, `manifest-is-utf8-without-bom`, `released-version-is-immutable`, `cf-no-circular-deps`; and every SHOULD rule was checked and is kept, or the review says why not: `no-duplicate-member-names`, `cf-schema-valid`, `cf-required-identity-fields`, `cf-format-is-integer`, `cf-uuid-format`, `uuid-compared-not-parsed`, `schema-rdid-pattern`, `cf-type-field`, `cf-required-project-fields`, `version-is-semver`, `schema-version-pattern`, `cf-structure-kind`, `spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`, `semantic-checks-in-code`, `report-every-error`, `enable-format-assertion`, `schema-declares-dialect`, `schema-has-stable-absolute-id`, `schema-patterns-are-anchored`, `schema-id-uuid-pattern`, `schema-source-id-pattern`, `uuid-pattern-accepts-either-case`, `schema-license-spdx`, `schema-date-format`, `schema-closed-objects`, `validate-the-schema-strictly`, `schema-paths-are-strings`, `schema-has-positive-and-negative-tests`
- Every MAY rule that is taken is kept as written: `depends-on-items-unique`, `closed-objects-keep-an-extension-point`, `extended-objects-use-unevaluatedproperties`, `schema-association-declared`, `guideline-generated-from-schema`
- Every slot the guideline declares is named by a rule, and each rule that names a slot was checked against the team's setting for it: `manifest-identity-fields`, `manifest-format-version`, `rdid-pattern`, `manifest-type-value`, `project-required-fields`, `structure-kinds`, `schema-dialect`
- Each finding names the rule it breaks

A review passes when it establishes every item above.


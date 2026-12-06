## python-jsonschema-iter-errors
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page documents `iter_errors` with exactly this text: it yields every validation error, not just the first.

## ajv-strict-mode-purpose
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears verbatim on the Ajv strict-mode page and states its purpose directly.

## schemastore-positive-negative-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source sentence goes on with "...positive and negative tests using Ajv". The quote cuts it at "tests", so the wording is unchanged. Tests live in src/test (positive) and src/negative_test (negative), and the rule is SchemaStore's.

## npm-name-version-required
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence reads "If you plan to publish your package, the most important things in your package.json are the name and version fields as they will be required."

## jsonschema-required-keyword
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 6.5.3 of draft 2020-12 Validation has this text. The schema author supplies the array of names.

## npm-lockfileversion-integer
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The lockfileVersion entry has this text, and it is a different field from the package "version".

## rfc9562-obsoletes-4122
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: RFC 9562 says it obsoletes RFC 4122. "Should cite 9562" is a sound inference from that.

## rfc9562-hyphenated-hex-groups
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The ABNF right after the quote (4hexOctet-2hexOctet-2hexOctet-2hexOctet-6hexOctet) gives the 8-4-4-4-12 grouping the claim attributes to it.

## npm-name-no-uppercase
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears verbatim under the "name" field. It is a MUST NOT for new packages, which matches the claim.

## npm-name-url-safe
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears verbatim under the "name" field and gives the reason the claim states.

## jsonschema-const-keyword
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 6.1.3 (const) of draft 2020-12 Validation has this text.

## semver-xyz-no-leading-zeroes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is SemVer 2.0.0 item 2, word for word, and it is a MUST.

## semver-prerelease-allowed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is SemVer item 9. An X.Y.Z-only pattern rejecting such versions follows directly.

## semver-build-metadata-allowed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is SemVer item 10. An X.Y.Z-only pattern rejecting such versions follows directly.

## jsonschema-enum-keyword
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote only gives the keyword's form: an array that SHOULD be non-empty. The restriction the claim describes is in the next sentence, which the quote leaves out: "An instance validates successfully against this keyword if its value is equal to one of the elements in this keyword's array value." Quoting that sentence would support the claim.
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## npm-main-relative-to-package-root
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in the description of the `main` field, so "a manifest's file path" here means the entry-point path. The source also says main defaults to index.js in the package's root.

## rfc3986-relative-reference
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The full sentence in Section 4.2 is "A relative reference takes advantage of the hierarchical syntax (Section 1.2.3) to express a URI reference relative to the name space of another hierarchical URI." The quoted fragment does not mention resolving against a base (that is Section 5), and the comparison to a manifest's directory is not in the source at all.
- correction: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST

## jsonschema-schema-keyword-in-root
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Core 2020-12 Section 8.1.1 says "The "$schema" keyword SHOULD be used in the document root schema object". That SHOULD matches the claim's "should".

## understanding-recommends-schema-keyword
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence is "It's recommended that all JSON Schemas have a $schema keyword to communicate to readers and tooling which specification version is intended."

## schemastore-recommends-draft-07
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only the draft-07 recommendation. The reason is in the next sentence, which the quote leaves out: "Later versions of JSON Schema are not yet recommended for use in SchemaStore until IDE and language support improves for those versions." The quote also gives no support for "the largest public schema catalogue".
- correction: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

## vscode-limited-2020-12
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears verbatim on the VS Code JSON page.

## ietf-jsonschema-draft-active
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Datatracker lists draft-ietf-jsonschema-json-schema-04 with Document Type "Active Internet-Draft (jsonschema WG)", last updated 2026-10-13. Its intended RFC status is Proposed Standard, so it is not yet an RFC.

## ietf-draft-not-reference-material
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the standard Internet-Draft boilerplate, and it appears in the -04 draft.

## understanding-properties-not-required-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says properties are optional unless listed in "required". The point about identity fields follows from that.

## understanding-anchor-patterns
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full text is "it is usually less confusing, as a matter of course, to surround the regular expression in ^...$ ... unless there is a good reason not to do so". That is advice, not a requirement, which matches "advises".

## rfc9562-case-insensitive-hex
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote comes right after the ABNF in Section 4: "Note that the alphabetic characters may be all uppercase, all lowercase, or mixed case, as per Section 2.3 of [RFC5234]."

## jsonschema-pattern-not-anchored
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in the "pattern" keyword section (6.3.3) of draft 2020-12 Validation.

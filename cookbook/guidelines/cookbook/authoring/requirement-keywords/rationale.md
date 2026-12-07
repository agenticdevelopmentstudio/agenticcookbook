
This part is informative.

- `must-is-absolute-requirement`, `should-is-recommendation`, `may-is-optional-behavior`: RFC 2119 defines the three levels, and ISO/IEC Directives Part 2 draws the same lines with 'shall', 'should' and 'may'.
- `gf-rfc-keywords`, `state-how-keywordless-text-is-read`: RFC 8174 says normative text does not need the keywords, and the W3C QA Framework lists keywords, the imperative and descriptive assertions as styles, recommending keywords because they make requirements easy to spot.
- `keyword-case-follows-convention`, `keywords-meaningful-only-in-uppercase`, `lowercase-keyword-in-rule-text-flagged`: RFC 8174 gives the defined meaning to the uppercase forms only, while WHATWG Infra, Bikeshed and the W3C QA Framework each declare a different case, so the case is a convention the team sets and the document declares; under RFC 8174, a stray lowercase keyword is either an editorial error or a hidden requirement.
- `state-the-keyword-interpretation`, `state-how-keywordless-text-is-read`: RFC 7322 asks a document to cite RFC 2119 or give its own interpretation, and the W3C QA Framework asks a specification to say which requirement styles it uses.
- `follow-must-address-should-checks`: RFC 2119 asks for the implications of skipping a SHOULD to be weighed, and a current BCP expects a documented reason, while conformance can be claimed at the MUST level alone.
- `no-keywords-in-non-normative-text`, `label-normative-and-informative-content`, `non-keyword-verbs-in-informative-text`: the W3C QA Framework, the W3C Manual of Style and WHATWG Infra keep requirement language out of informative text and label which text is which, and Infra and ISO/IEC name the verbs informative text uses instead.
- `keyword-sets-finding-severity`, `warn-findings-do-not-block`, `approve-on-zero-fail`: Vale, ESLint, Spectral, markdownlint, SARIF and GitHub code scanning all separate errors from warnings, and by default only errors fail a run; since each threshold is configurable, gating on errors is a default rather than a requirement.
- `one-keyword-per-requirement`, `use-core-keyword-subset`, `no-mixed-case-negation-or-may-not`, `one-keyword-set-never-mixed`: the W3C QA Framework, WHATWG Infra and ISO/IEC each narrow the forms a requirement can take so that it reads one way.
- `keywords-only-where-required`: RFC 2119 asks for the keywords to be used sparingly, so that the ones that appear stand out.


--- draft-1.md
+++ draft.md
@@ -109,8 +109,6 @@
 | SHOULD NOT | Negative recommendation; do it only after weighing the implications | WARN |
 | MAY | Left to choice | none, at most a note |
 
-Every deviation from a SHOULD or a SHOULD NOT is made only after its implications are weighed.
-
 What earns a rule its MUST or SHOULD in the first place, and who decides each kind of statement, is set by [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d).
 
 ## Writing a requirement
@@ -139,7 +137,7 @@
 
 ## What a reviewer looks for
 
-Checks that each keyword is read as RFC 2119 defines it, that every deviation from a SHOULD was weighed first, and that only the form the document's declared convention gives a keyword carries its defined meaning; where the cookbook follows RFC 8174, only the UPPERCASE form carries its defined meaning and bold adds none. Every MUST rule is kept, with no exception. For each SHOULD rule, checks whether the change keeps it or states why it skips it: an RFC 2119 keyword on every requirement, written in the case the team's `keyword-case-convention` sets; one requirement style kept throughout; the form subject, keyword, operation; the stated keyword interpretation, with a linter warning when it is missing; normative and informative content labelled, with keywords kept out of informative text and non-keyword verbs used there; one keyword set, the core one, with no 'MUST not' and no 'MAY NOT'; a SHOULD NOT behavior implemented only after weighing it; every SHOULD check addressed or skipped with a documented reason; lint severity taken from the keyword; and approval metadata stamped only after `/lint-artifact` reports zero FAIL findings, a failing run reporting its issues without approving.
+Checks that each keyword is read as RFC 2119 defines it, that every deviation from a SHOULD or SHOULD NOT was made only after its implications were weighed, which is a MUST for a SHOULD and a SHOULD for a SHOULD NOT, and that only the form the document's declared convention gives a keyword carries its defined meaning; where the cookbook follows RFC 8174, only the UPPERCASE form carries its defined meaning and bold adds none. Every MUST rule is kept, with no exception. For each SHOULD rule, checks whether the change keeps it or states why it skips it: an RFC 2119 keyword on every requirement, written in the case the team's `keyword-case-convention` sets; one requirement style kept throughout; the form subject, keyword, operation; the stated keyword interpretation, with a linter warning when it is missing; normative and informative content labelled, with keywords kept out of informative text and non-keyword verbs used there; one keyword set, the core one, with no 'MUST not' and no 'MAY NOT'; a SHOULD NOT behavior implemented only after weighing it; every SHOULD check addressed or skipped with a documented reason; lint severity taken from the keyword; and approval metadata stamped only after `/lint-artifact` reports zero FAIL findings, a failing run reporting its issues without approving.
 
 ## A complete review must establish
 
@@ -184,7 +182,7 @@
 This part is informative.
 
 - `must-is-absolute-requirement`, `should-is-recommendation`, `may-is-optional-behavior`: RFC 2119 defines the three levels, and ISO/IEC Directives Part 2 draws the same lines with 'shall', 'should' and 'may'.
-- `weigh-before-deviating-from-should`, `weigh-before-doing-what-should-not-advises`: RFC 2119 says the full implications of departing from a SHOULD must be understood and carefully weighed, and says of a SHOULD NOT behavior only that its implications should be understood and weighed before it is implemented, so the two carry different strengths.
+- `weigh-before-deviating-from-should`, `weigh-before-doing-what-should-not-advises`: RFC 2119 says of SHOULD that "the full implications must be understood and carefully weighed before choosing a different course", and of SHOULD NOT that "the full implications should be understood and the case carefully weighed before implementing any behavior described with this label", so the two rules carry different strengths.
 - `gf-rfc-keywords`, `state-how-keywordless-text-is-read`, `keep-one-requirement-style`: RFC 8174 says normative text does not need the keywords, and the W3C QA Framework lists keywords, the imperative and descriptive assertions as styles, asks a specification to say which it uses and to stick to whichever it chooses, and recommends keywords because they make requirements easy to spot.
 - `keyword-case-follows-convention`: RFC 8174 gives the defined meaning to the uppercase forms only, while WHATWG Infra, Bikeshed and the W3C QA Framework each declare a different case, so the case is a convention the team sets and the document declares.
 - `keywords-meaningful-only-in-uppercase`, `lowercase-keyword-in-rule-text-flagged`: RFC 8174 gives the defined meaning to the uppercase forms only; in lowercase the words are ordinary English, so a stray lowercase keyword is either an editorial error or a hidden requirement.

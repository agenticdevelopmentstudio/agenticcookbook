--- draft-1.md
+++ draft.md
@@ -57,7 +57,7 @@
 
 Each statement an agent follows has one owner, set by its kind: the engine owns mechanism, the cookbook owns claims about practice and decides them by evidence, and a team owns its contracts and settings. A rule's strength follows its evidence, old text is never evidence, a value no source fixes is left as a named slot for the team to fill, and a team may be stricter than its cookbook but differs from a SHOULD only with a recorded reason and never from a MUST.
 
-This guideline covers who owns each kind of statement in a cookbook-driven team, what earns a rule its strength, what becomes of a prior rule that research contradicts or cannot support, how a guideline leaves a value for the team, when a team may be stricter than or differ from its cookbook, one home per concept, what a verifier's bar may hold, and how rules are renamed and merged. What each requirement keyword obliges belongs to the Requirement Keywords guideline and is not restated here. An author or team that follows this guideline keeps every MUST rule below and keeps each SHOULD rule or records why it does not.
+This guideline covers who owns each kind of statement in a cookbook-driven team, what earns a rule its strength, what becomes of a prior rule that research contradicts or cannot support, how a guideline leaves a value for the team, when a team may be stricter than or differ from its cookbook, one home per concept, what a verifier's bar may hold, and how rules are renamed and merged. What each requirement keyword obliges belongs to [adc.guideline.cookbook.authoring.requirement-keywords](cookbook:456f23bd-4523-47e8-9541-073ac046f2ad) and is not restated here. An author or team that follows this guideline keeps every MUST rule below and keeps each SHOULD rule or records why it does not.
 
 ## Rules
 
@@ -91,8 +91,8 @@
 ### Stricter teams and differing
 
 - **team-may-be-stricter**: A team MAY set a stricter requirement than its cookbook. (claims: rfc9325-floor-not-ceiling, rfc2026-applicability-statement-fixes-values, w3c-derived-profiles-do-not-contradict, iso-profiles-limited-and-designated)
-- **differ-from-should-with-reason**: A team MAY differ from a cookbook SHOULD when it records its reason. (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2026-recommended-from-accepted-wisdom, eslint-disable-comment-carries-reason)
-- **team-differs-from-should-only-with-reason-never-from-must**: A team MUST NOT differ from a cookbook SHOULD without a recorded reason, nor from a cookbook MUST at all. (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, rfc2026-variance-recorded)
+- **differ-from-should-with-reason**: A team MAY differ from a cookbook SHOULD when it records its reason. (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2026-recommended-from-accepted-wisdom, eslint-disable-comment-carries-reason, rfc2026-variance-recorded)
+- **team-differs-from-should-only-with-reason-never-from-must**: A team MUST NOT differ from a cookbook SHOULD without a recorded reason, nor from a cookbook MUST at all. (claims: rfc2119-should-weigh-before-differing, rfc9325-differ-with-documented-reasons, rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed)
 - **differ-from-must-fails-lint**: Lint SHOULD fail a team that differs from a cookbook MUST. (claims: rfc2119-must-absolute, iso-requirement-no-deviation-if-conformance-claimed, eslint-error-severity-fails-run, w3c-derived-profiles-do-not-contradict)
 
 ### One home per concept
@@ -127,7 +127,7 @@
 This section is informative.
 
 1. List the claims the rule cites.
-2. Take the strength the weakest of them supports: sources that mandate it give MUST, sources that split or only recommend give SHOULD, and a permission gives MAY.
+2. Read the strength from them: sources that mandate it give MUST; split sources or a tool convention give SHOULD.
 3. A MUST kept on a stated safety duty without mandating sources carries a visible label saying so.
 4. Old text, the rule's own earlier wording included, adds nothing to the evidence.
 
@@ -142,7 +142,11 @@
 
 ## What a reviewer looks for
 
-Checks that each statement sits in the layer that owns its kind, with no practice claim living only in a team and no team contract written into a guideline as practice; that no rule cites old cookbook text as its evidence; that every MUST resting on a safety duty carries a visible label; that no health or safety requirement is left as a slot; and that a team's difference from a cookbook MUST is treated as a failure. For each SHOULD rule, checks whether the change keeps it or states why it skips it: a rule's strength set by its weakest claim, slots named with an identifier, a permitted range and a justification, a team's stated choices, recorded reasons for differing from a SHOULD, one home per concept with identical wording for identical provisions, bars holding only what their specialist can verify, and renamed or retired rules kept on record as deprecated.
+Checks every MUST rule without exception: that every MUST resting on a stated safety duty rather than mandating sources carries a visible safety-duty label; that no rule cites old cookbook text as its evidence; that every unsupported rule has left the cookbook and returned to the team as its own policy; that no health or safety requirement is left as a slot; that no team differs from a cookbook SHOULD without a recorded reason, or from a cookbook MUST at all; and that overlapping rules merge at the lower strength.
+
+For each SHOULD rule, checks whether the change keeps it or states why it skips it: each statement has exactly one owner, set by its kind; mechanism sits in the engine, claims about practice in the cookbook, and contracts and settings in the team's own configuration; no practice claim lives only in a team and no team contract is written into a guideline as practice; each rule names the one owner who can change or deprecate it; each rule's strength follows its evidence, with mandating sources giving MUST, split sources or a tool convention giving SHOULD, and a stated safety duty kept at MUST only with its label; safety-duty MUSTs appear only as the exception; a rule the research contradicts is replaced by the researched claim, through review; each value no source fixes is a named slot with an identifier, a permitted range and a justification; the team states the value it chose for each slot it fills; lint fails a team that differs from a cookbook MUST; each concept has one home topic, with identical wording for identical provisions; each bar holds only what its specialist can verify; and renamed or retired rules stay on record as deprecated.
+
+For each MAY rule the change uses, checks that it is used as a permission only: a team's stricter requirement tightens the cookbook rather than contradicting it, and a team's difference from a cookbook SHOULD has its reason recorded.
 
 ## A complete review must establish
 
@@ -187,7 +191,7 @@
 
 This section is informative.
 
-- `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings`: Open Policy Agent keeps policy apart from the engine that enforces it, ESLint keeps a rule apart from each project's configuration, and IANA names one change controller per registered value. These are tool and registry practice, each from a single source, so the rules sit at SHOULD.
+- `one-owner-per-statement-kind`, `engine-owns-mechanism`, `cookbook-owns-practice-claims`, `team-owns-contracts-and-settings`: Open Policy Agent keeps policy apart from the engine that enforces it, ESLint keeps a rule apart from each project's configuration. IANA must know who is authorized to change a registered value, and RFC 8126 advises naming a change controller; the second check found the claim that registries name one per value only partly supported. These are tool and registry practice, each from a single source, so the rules sit at SHOULD.
 - `misplaced-statement`: W3C measures conformance only against normative content, ISO/IEC keeps commercial statements out of technical documents, and the BMJ asks for structures that keep opinion apart from evidence.
 - `rule-has-named-change-owner`: IANA's change controller is the one source; the second check found it supports the claim only in part, so the rule cannot carry MUST.
 - `strength-follows-evidence`: GRADE ties a recommendation's strength to the panel's confidence in its net benefit, makes it weak under appreciable uncertainty, and keeps certainty and strength as separate judgements; RFC 2119 reserves the imperatives for interoperation or limiting harm; RFC 2026 grounds a Recommended level in experience or generally accepted technical wisdom. No source names a tool convention as a ground for SHOULD; that clause stays as written for the owner to decide.
@@ -200,7 +204,7 @@
 - `team-may-be-stricter`, `differ-from-should-with-reason`, `team-differs-from-should-only-with-reason-never-from-must`, `differ-from-must-fails-lint`: RFC 9325 is a floor that referencing specifications may tighten, and expects documented reasons for not conforming; RFC 2119 allows differing from SHOULD after weighing and makes MUST absolute; ISO/IEC allows no deviation where conformance is claimed. The IETF process does allow a recorded variance, so "never from a MUST" holds where conformance is claimed; whether a team may differ by not claiming conformance is the owner's question.
 - `one-home-per-concept`, `same-wording-same-provision`: ISO/IEC invokes requirements by reference because repetition risks inconsistency, W3C and WHATWG reuse shared concepts by reference, DITA reuses content by conref, and ISO/IEC and W3C keep identical provisions in identical wording.
 - `bar-holds-only-what-specialist-establishes`: conformity assessment demonstrates only specified requirements and names who attests; ISO/IEC includes only verifiable requirements; a completed conformance statement is not a test.
-- `overpromising-name-renamed-with-alias`: HTTP keeps x-gzip as a deprecated alias of gzip, and ESLint names a deprecated rule's replacement. No source defines what makes a name overpromising.
+- `overpromising-name-renamed-with-alias`: HTTP recipients treat x-gzip as equivalent to gzip, and ESLint names a deprecated rule's replacement; the second check found the claim that HTTP keeps x-gzip as a deprecated alias only partly supported, so the rule cannot carry MUST. No source defines what makes a name overpromising.
 
 ## References
 

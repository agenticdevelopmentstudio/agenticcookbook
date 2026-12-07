--- draft-1.md
+++ draft.md
@@ -181,7 +181,7 @@
 - **tmpl-design-decisions-approved**: Each design decision SHOULD carry its status: proposed until its stakeholders agree, accepted once they do. (claim: nygard-adr-status)
 - **if-compliance**: An ingredient SHOULD carry a Compliance section that reports the outcome of each check it was judged against. (claim: act-examples-outcomes)
 - **compliance-status-includes-inapplicable**: The status values of a Compliance section an ingredient carries SHOULD include inapplicable, for a check that does not apply to the ingredient, beside passed and failed, so that such a check is reported inapplicable, not passed. (claim: act-examples-outcomes)
-- **if-change-history**: An ingredient SHOULD end with a Change History, marked non-normative, that records a version for each merged change. (claims: act-change-history-non-normative, curtis-versions-per-merge, hig-change-log)
+- **if-change-history**: An ingredient SHOULD end with a Change History that records a version for each merged change. (claims: act-change-history-non-normative, curtis-versions-per-merge, hig-change-log)
 - **change-history-iso-dates**: Each Change History date SHOULD be written in the ISO 8601 form YYYY-MM-DD. (claims: keepachangelog-iso-date, rfc3339-iso-profile)
 - **change-history-latest-first**: The Change History SHOULD list the latest version first. (claims: keepachangelog-latest-first, hig-change-log)
 - **released-version-immutable**: Once a version of an ingredient is released, its contents MUST NOT be modified, and any modification MUST be released as a new version. (claim: semver-release-immutable)
@@ -380,7 +380,7 @@
 - Accessibility that does not give role, label, how state changes are announced, keyboard interaction, focus order and a target size per platform, not one value; and, for an infrastructure ingredient, no line saying that accessibility is out of scope.
 - An ingredient that shows text without `## Accessibility Options` carrying its 200 percent text resizing.
 - Behavioral requirements not in one style, or not each named in the team's form and carrying the RFC 2119 keyword of its level, and test vectors that do not pair an input with its expected outcome, do not name the requirements they test, or do not cover passed, failed and inapplicable.
-- Edge cases that do not list assumptions, limitations and exceptions, and what is out of scope.
+- An ingredient that does not list its known assumptions, limitations, exceptions and known issues, or does not state what is out of its scope; an Edge Cases section that does not define how errors are handled.
 - Platform specifics not taken from the platform: verified https deep links rather than a custom URL scheme, for an event sent to Firebase Analytics or Google Analytics, a name of letters, digits and underscores, starting with a letter, at most 40 characters, Apple's meaning for subsystem and category, an entry per targeted platform.
 - Privacy that does not say what is collected, kept, transmitted and whether it is encrypted in transit, even when the answer is none.
 - A feature flag without its default.
@@ -481,7 +481,7 @@
 - `tmpl-design-decisions-approved`: each decision carries its status, proposed until its stakeholders agree, then accepted.
 - `if-compliance`: a Compliance section reports each check's outcome.
 - `compliance-status-includes-inapplicable`: a check that does not apply is reported inapplicable, not passed.
-- `if-change-history`: a non-normative Change History records a version per merged change.
+- `if-change-history`: a closing Change History records a version per merged change.
 - `change-history-iso-dates`: each date is YYYY-MM-DD.
 - `change-history-latest-first`: the latest version is listed first.
 - `released-version-immutable`: no released version's contents are modified; a modification is released as a new version.

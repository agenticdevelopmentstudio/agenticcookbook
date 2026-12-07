# Review: test-failure-triage

## Findings

none

## Checked

- `flake-cites-same-code-history` (rules.md) requires outcome history on unchanged code alone. The race branch is gone, and the rule no longer cites ks-gitlab-unhealthy-categories or ev-luo-root-causes, which `record-flake-cause-category` still cites. Every remaining citation is a same-code flake definition, plus bp-gitlab-e2e-sporadic-ambiguous, which supports "seems intermittent is not a flake verdict". The MUST cites no refuted claim.
- The new sentence on the Flake class in `triaging-a-failed-test.md` step 7 ("a race seen in the error is a cause category … GitLab warns that a race can as easily be application instability") matches bp-gitlab-e2e-sporadic-ambiguous ("Sporadic failures could mean test flakiness OR application instability (race conditions, timing issues)").
- The merged `verdict-states-confidence-and-its-basis` stays at SHOULD, the strength of both rules it merges. Its uncertain-verdict carve-out cites bp-mozilla-occasional-needs-more, which supports the occasional-reproduction example. `uncertain-names-missing-evidence` is gone from rules.md, from both bars and from the reviewer checklist.
- renames.json and artifact.json `rule_aliases` agree. Both map `flake-cites-history-or-race` to `flake-cites-same-code-history` and `uncertain-names-missing-evidence` to `verdict-states-confidence-and-its-basis`, alongside the three earlier renames.
- Both bars now name `flake-cites-same-code-history` with the same-code wording. `## A build must establish` has one line per rule, and the review bar's SHOULD list is complete.
- Step 8 now credits the revert to Chromium alone ("identify the culprit change and revert it where they can"), which matches bp-chromium-sheriff-revert word for word. ChromiumOS's revert-first is kept (bp-chromiumos-revert-first).
- "Forced verdicts" now credits the assumed-intermittent error to Mozilla alone (bp-firefox-assumed-intermittent).
- "Why classify first" drops Chromium and names GitLab and ISTQB. ISTQB "analyze and classify" each anomaly "before a response is chosen" matches the source sentence that the second check quoted for bp-istqb-anomaly-may-be-other ("log the reported anomalies, analyze and classify them, decide on a suitable response"). That claim's partial support covers the quote, not the source text, and the sentence is informative.
- No remaining text in the guideline credits Mozilla's backout or Google's dismissed-as-flaky. The Rationale's Strength paragraph names both as not supported.
- `cookr roles check` is ok: 26 rules (27 less the merged one), no findings, and it builds the builder, build-verifier, reviewer and review-verifier skills.

## Rulings

- R1.1: fixed — the MUST now requires same-code outcome history only. The race alternative is gone from the rule and both bars, a race feeds the cause category in step 7, and the rename is recorded in renames.json.
- R1.2: fixed — the two rules are merged into one SHOULD `verdict-states-confidence-and-its-basis` with the uncertain-verdict carve-out (bp-mozilla-occasional-needs-more). Both bars are updated and the merged-away name is in renames.json.
- R1.3: fixed — the revert is credited to Chromium alone (with ChromiumOS revert-first), the assumed-intermittent error to Mozilla alone, and classify-first names GitLab and ISTQB instead of Chromium.

## Lint

lint-artifact on cookbook/guidelines/testing/quality-assurance/test-failure-triage (guideline): CLEAN. Pass: all checks, Warn 0, Fail 0.

- PASS: FM-01 to FM-13. Frontmatter, UUID, type, semver, required fields, MIT license, dates, summary, H1 and index entry are all present, links resolve, and there are no placeholders.
- PASS: GF-01 to GF-04. Summary and conformance statements are present, as are the scope, kebab-case named rules in groups with RFC 2119 keywords, `## Slots` declaring `confidence-scale`, informative markers, a claim citation on every rule, both bars, and a valid heading structure.
- `cookr validate --research` passed for this artifact. The repo-wide `cookr validate` rows name other artifacts only.

lint: clean

verdict: pass

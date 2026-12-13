# Review: vibe-code-antipatterns

## Findings

none

## Checked

- Every rule's citations (24 rules) against research.json: every cited claim exists, is named by some verdict, and none is a `-prior` claim. No rule cites any of the eight claims the second check refuted (`fu-copilot-github-snippets-weaknesses`, `gitguardian-2025-public-repo-baseline`, `stryker-mutation`, `tenzai-improper-authorization`, `tenzai-no-sqli-xss`, `tenzai-security-controls-failed`, `tenzai-ssrf-all-agents`, `willison-private-data`). The author applies the contract's "no refuted claim cited by a rule" criterion to every rule, and not only to SSRF.
- `treat-llm-output-as-untrusted-input` now cites `owasp-llm01-least-privilege` (trust 84) and `owasp-ai-cs-untrusted-repo-content` (trust 76) at SHOULD. Its review-bar and build-bar lines carry both practices. Item 3's new sign about a coding agent acting on instructions in issues, PRs, comments or READMEs matches the claim's quote. The rationale now names the cheat sheet as the source.
- `flag-unneeded-features-and-admin-endpoints` carves out a framework's debug mode or debugger, which `flag-debug-mode-and-verbose-errors` (MUST) blocks. Item 8 no longer lists "debug routes" with the flagged features. Both bar lines are renamed to match. `owasp-a05-unnecessary-features` is named by the `flag-debug-mode-and-verbose-errors` verdict, so the rule may cite it. No old rule name is left in any part.
- `flag-personal-data-in-logs` holds only the logging requirement, cited to `owasp-logging-pii` and `android-logs-pii`, which say "should"/"usually". So SHOULD is right. The store clause is gone from the rule, both bar lines and item 9. Item 9 now sends stored personal data to `flag-open-database-access-rules`. renames.json maps `flag-personal-data-in-logs-and-exposed-stores` to `flag-personal-data-in-logs`, as rule 8 requires for a name a verdict holds.
- `flag-open-database-access-rules` now also cites `palmer-sensitive-user-data` and `escape-secrets-and-pii`. Both are named by a verdict and neither was refuted. The rationale's Palmer and Escape sentences match the claims ("sensitive user data", "175 instances of PII").
- The intro's block list now includes debug modes and verbose error responses in production. This matches the MUST rule and its "or the review blocks the change" bar line, and the flag list now says "unneeded admin pages and services".
- `scale-review-depth-to-risk` now governs how closely the file-by-file review of `review-ai-code-before-merge` is done, not whether it is done. The rationale's restatement of Böckeler matches `bockeler-low-risk-no-review`, and it treats skipping review of low-risk work as a stated departure from the SHOULD. So the two passages no longer conflict. The review-bar line was updated to match.
- `flag-tests-that-assert-nothing` adds "generated tests that do not cover the change's scenarios" at SHOULD. This follows `copilot-generated-tests-reviewed` ("may not cover all scenarios", trust 82, supported by the second check), which the rule already cited. Item 7, both bar lines and the Tests rationale match.
- Item 5's code-smell sign now attributes "implementation-level code smells" to Ghosh Paul et al., matching `ghosh-paul-smells` ("mostly implementation smells").
- The rationale's new SSRF sentence describes `tenzai-ssrf-all-agents` accurately: one secondary source (SecurityWeek), which the second check found only partly supports the claim.
- Frontmatter: `tags` adds the family tag `code-quality`, shared with siblings `code-hygiene` and `law-of-demeter`. `summary` now covers agent input, code smells, missing tests, verbose errors and unneeded admin pages and services, and it says when the guideline applies.
- `cookr validate --research` on this folder passes. `cookr id` resolves the guideline's UUID to its folder. `cookr roles check` reports not-roled, which the orchestrator's note excludes.

## Rulings

- R1.1: disputed-accepted — the only claim for `flag-ssrf-in-server-side-fetches` is `tenzai-ssrf-all-agents`, which the second check refuted (supports-claim partly, trust 45 -> 25). This run's contract requires that no rule cite a refuted claim, and the guideline applies that to all eight refuted claims. A SHOULD rule citing it would break that criterion. The rationale ("Input and injection") states why no SSRF rule is written, so the gap is recorded rather than silent. The SecurityWeek reference falls away with the rule.
- R1.2: fixed — the rule, its review-bar and build-bar lines, and its citation now carry least privilege and untrusted repository content at SHOULD (`owasp-llm01-least-privilege`, `owasp-ai-cs-untrusted-repo-content`).
- R1.3: fixed — renamed to `flag-unneeded-features-and-admin-endpoints` and scoped to exclude a framework's debug mode or debugger. Bar lines and item 8 match, so one practice no longer stands at two strengths.
- R1.4: fixed — the store clause is dropped from the rule, both bar lines and item 9. `palmer-sensitive-user-data` and `escape-secrets-and-pii` are now cited by `flag-open-database-access-rules`, and renames.json records the rename.
- R1.5: fixed — the intro's block list now includes debug modes and verbose error responses in production.
- R1.6: fixed — `scale-review-depth-to-risk` and its rationale now set how closely the file-by-file review is done. Skipping low-risk review becomes a stated departure from `review-ai-code-before-merge`'s SHOULD, not something the guideline calls "fine".
- R1.7: fixed — `code-quality` was added to `meta.tags`.

## Lint

The /lint-artifact skill could not be invoked as a skill in this session ("Unknown skill: lint-artifact"). So I ran its procedure from `.claude/skills/lint-artifact/SKILL.md` directly on the doc from `cookr compile cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns --out <scratch>` (1 of 1 compiled), using cookr as instructed.

- [PASS] FM-01: YAML frontmatter block present
- [PASS] FM-02: `id` is a valid UUID (c878e6d2-3881-44f9-9adf-241e0e929d79)
- [PASS] FM-03: index entry matches folder (`cookr id` → adc.guideline.reviewing.code-quality.vibe-code-antipatterns, guidelines/reviewing/code-quality/vibe-code-antipatterns)
- [PASS] FM-04: `type` is `guideline`
- [PASS] FM-05: `version` is valid semver
- [PASS] FM-06: all required fields present
- [PASS] FM-07: `license` is MIT
- [PASS] FM-08: `copyright` has year and name
- [PASS] FM-09: `created` and `modified` are ISO dates
- [PASS] FM-10: `summary` is non-empty
- [PASS] FM-11: one title (front-matter `title`; the only `# ` lines are comments inside the Examples code block)
- [PASS] FM-11a: links resolve (`cookr validate`: all 401 artifacts passed frontmatter and link checks)
- [PASS] FM-12: Change History present with a row
- [PASS] FM-13: no TODO/placeholder text
- [PASS] GF-01: summary statement opens the body
- [PASS] GF-02: structured guidance (rule subsections, lists)
- [PASS] GF-03: RFC 2119 keywords in every rule
- [PASS] GF-04: conformance statement present under Rules, and every informative part says so in its first sentence
- [WARN] keep-rule-lists-short: several `### ` rule groups and the review-bar/build-bar lists exceed seven items
       -> acceptable where the rules require it; not an error
- Note: repo-wide `cookr validate` exits failed, but only on other artifacts (prior-rule-kept in implementing/feature-management/debug-mode and feature-flags) and on drift in guidelines/INDEX.md and index/triggers.yaml. Nothing in it concerns this guideline, and `cookr validate --research` on this folder passes.

=== LINT SUMMARY ===
Artifact: vibe-code-antipatterns
Type: guideline
Pass: 18 | Warn: 1 | Fail: 0
RESULT: CLEAN — artifact passes all checks.

lint: clean

verdict: pass

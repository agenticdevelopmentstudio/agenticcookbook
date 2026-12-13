# Write brief: vibe-code-antipatterns

Today is 2026-12-13.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns (new topic)
Research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/routing.md (what the rules settled; below).
cookr, run exactly as: python3 -P /Users/mfullerton/.local/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3 <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/cookbook/recipe-quality/:
   behavioral-requirements, completeness, cookbook-compliance,
   cross-recipe-consistency, source-fidelity and template-conformance.
2. Source fidelity means fidelity to the research:
   - every rule follows from the claims it cites, at the strength it states;
   - no claim with a `supported` or `new` verdict is left without a rule;
   - every rule ends with its citation, and every cited claim exists.
3. The strength rule: each rule is at the strength of the weakest claim it
   cites. A claim the second check refuted (listed under "Second-check
   corrections, refuted" in the write brief; its `trust.basis` says "Second
   check … refuted") cannot carry MUST. A claim that only lost a citation
   whose source lacked the quote (listed under "citation dropped") is still
   supported, and its strength is unchanged.
4. A rule's citations are authoritative. A verdict's `claims` list is stage
   2's record of the old rule: nobody compares it with the rule's citations,
   and research is not edited after stage 2. A rule may cite any claim of
   research.json that some verdict names, except a `<rule>-prior` claim: old
   text is never evidence. A rule renamed or merged away is listed in the
   topic's renames.json, mapping to its new name.
5. What the rules settled (routing.md) and what is the owner's
   (owner-list.md):
   - a rule the research left unsupported is returned to its team: its
     absence from the guideline is never a finding;
   - a rule on a real split stands at SHOULD naming both sides until the
     owner answers: which side the text should choose is the owner's, never
     a finding; settling the split in the text is one;
   - a contradicted rule is replaced from the claims it names: a rule still
     in its prior words, or citing a `-prior` claim, is a finding;
   - two or more rules requiring the same practice left as separate rules,
     or merged into one stronger than the weakest of them, is a finding;
     where one carves out a narrower case, the narrower carve-out binds;
   - a slot is declared in `## Slots` and named by its rule: a rule fixing a
     value the routing made a slot is a finding.
6. Frontmatter: the author updates `summary` (one line that says what the
   new text covers and when it applies, as conventions.md has it), `tags`,
   `platforms` and `related` to match the new guideline. The summary has no
   size limit (cookr cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookr bump`: a stale version, modified date or history is never a
   finding.
7. One topic at a time: a finding about a sibling topic's guideline names the
   sibling, and the orchestrator routes it there; it is not this topic's to
   fix.

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- writes what the rules settled, as the routing below lists it. Old text is
  never evidence: no rule keeps its prior wording or cites a
  `<rule-name>-prior` claim.
  - Replace: each `contradicted` rule is written afresh from the research
    claims its routing entry names, at the strength they support, never in
    its prior words;
  - Leave out: each `unsupported` rule is left out of the guideline (it
    returns to the team that wrote it);
  - Slots: each slot is declared in a `## Slots` part, one item each,
    `` - `slot-name`: what it is and what values it takes ``, and the rule
    naming it is written to require the team's setting, never a value;
  - Real splits: each rule on a split is written at SHOULD naming both
    sides' practices, citing a claim of each side, until the owner answers;
    the text settles no split;
  - Merge: two or more rules requiring the same practice are written as one
    rule at the lowest strength among them; where one carves out a narrower
    case, the narrower carve-out binds;
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/docs/grow-cookbook/areas/reviewing/code-quality/topics/vibe-code-antipatterns/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (one line that says what the new text covers and when it applies, with no size limit: cookr cuts it at 1,024 characters), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookr bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- review-ai-code-before-merge: new (claims: copilot-review-test, copilot-agent-review-before-merge, claude-code-user-responsible, openssf-developer-responsible, openssf-evaluate-like-colleague, owasp-ai-cs-approval-before-merge, owasp-ai-cs-review-every-file, owasp-llm09-human-oversight, willison-reviewed-not-vibe, osmani-review-every-line, perry-assistant-users-less-secure, perry-assistant-users-overconfident)
- scale-review-depth-to-risk: new (claims: bockeler-three-factors, bockeler-high-review, bockeler-low-risk-no-review, thoughtworks-larger-change-sets, willison-forget-code-exists)
- do-not-accept-working-code-as-secure: new (claims: sabra-no-correlation-functional-quality, veracode-security-not-improving, veracode-45-percent-owasp, pearce-copilot-40-percent-vulnerable, cset-half-snippets-bugs, fu-copilot-github-snippets-weaknesses, khoury-chatgpt-not-robust, copilot-may-not-be-secure, apiiro-tenfold-findings, astra-137-findings, tenzai-security-controls-failed, osmani-miss-security)
- flag-secrets-in-client-code: new (claims: nextjs-public-inlined, vite-prefix-exposed, supabase-secret-key-never-browser, supabase-publishable-key-rls, escape-service-keys-in-bundles, escape-secrets-and-pii, wiz-keys-in-client-js, android-decompile, secrets-gradle-decompile, netlify-secrets-in-client-code, willison-password-shaped)
- flag-committed-secrets: new (claims: gitguardian-2026-claude-code-commits, gitguardian-2025-public-repo-baseline, apiiro-cloud-credentials, sabra-hardcoded-passwords-path-traversal, cwe-798-hardcoded-credentials, owasp-secrets-hardcoded, openssf-no-secrets, nextjs-env-gitignore, android-never-commit-keys, vercel-secret-type)
- scan-for-secrets-before-merge: new (claims: gitleaks-detects-secrets, gitleaks-pre-commit-ci, trufflehog-verifies-live, github-push-protection, netlify-secret-scanning-fails-build, owasp-secrets-pre-commit, copilot-agent-scans)
- revoke-exposed-secrets: new (claims: owasp-secrets-revoke, trufflehog-verifies-live)
- enforce-authorization-server-side: new (claims: owasp-a01-server-side, owasp-a01-deny-by-default, wiz-browser-not-trusted, palmer-client-backend-misaligned, tenzai-improper-authorization, tenzai-authz-most-serious, apiiro-design-flaws, astra-broken-access-control-most-severe, owasp-ai-cs-manual-security-tests)
- flag-open-database-access-rules: new (claims: supabase-rls-every-table, supabase-publishable-key-rls, supabase-secret-bypasses-rls, supabase-public-bucket, firebase-open-rules, firestore-never-allow-all, cve-2025-48757-lovable-rls, palmer-lovable-rls-endpoints, escape-missing-rls, escape-vibe-apps-scan, wiz-permissive-rls)
- require-parameterized-queries-and-validated-input: new (claims: owasp-sqli-parameterized, owasp-sqli-concatenation, openssf-validate-input, veracode-xss-log-injection, fu-copilot-github-snippets-weaknesses, sabra-hardcoded-passwords-path-traversal, tenzai-no-sqli-xss, pearce-copilot-40-percent-vulnerable)
- flag-ssrf-in-server-side-fetches: new (claims: tenzai-ssrf-all-agents)
- treat-llm-output-as-untrusted-input: new (claims: owasp-llm05-exec, owasp-llm05-parameterize, owasp-llm05-zero-trust, owasp-llm01-indirect, owasp-llm01-least-privilege, owasp-ai-cs-untrusted-repo-content)
- verify-every-dependency-exists: new (claims: spracklen-package-hallucination-rates, spracklen-unique-hallucinated-names, socket-43-percent-repeat, socket-slopsquatting-coined, socket-vet-dependencies, owasp-llm09-nonexistent-libraries, owasp-npm-confirm-ai-package-exists, owasp-ai-cs-verify-package, openssf-no-hallucinated-deps, npm-typosquat)
- audit-and-pin-dependencies: new (claims: owasp-ai-cs-dependency-audit, owasp-ai-cs-pin, osv-scanner-finds-vulnerable-deps, copilot-agent-scans)
- flag-duplication-and-unrefactored-growth: new (claims: gitclear-2025-cloned-lines, gitclear-2025-refactoring-decline, gitclear-2026-block-duplication, thoughtworks-duplication-churn, ghosh-paul-smells, jscpd-copy-paste-detector)
- flag-swallowed-errors-and-missing-failure-paths: new (claims: ren-exception-handling-challenges, cwe-1069-empty-catch, li-robustness-less-robust, li-robustness-missing-checks)
- flag-tests-that-assert-nothing: new (claims: banik-weak-oracles, banik-mock-module-under-test, owasp-ai-cs-new-mocks, owasp-ai-cs-pass-rate, owasp-ai-cs-flag-test-deletions, stryker-mutation, stryker-test-without-assertion, copilot-generated-tests-reviewed, thoughtworks-tdd-static-analysis)
- flag-debug-mode-and-verbose-errors: new (claims: django-debug, flask-debugger, owasp-a05-stack-traces, owasp-a05-unnecessary-features, owasp-error-handling-generic, openssf-no-internal-details-errors)
- flag-permissive-cors: new (claims: owasp-a01-cors, owasp-html5-cors-specific-domains, mdn-acao-wildcard)
- require-rate-limiting: new (claims: owasp-api4-rate-limiting, owasp-api4-limits-missing, tenzai-rate-limiting-1-of-15)
- flag-missing-security-headers-and-csrf: new (claims: owasp-a05-security-headers, tenzai-no-security-headers, tenzai-no-csrf)
- flag-personal-data-in-logs-and-exposed-stores: new (claims: owasp-logging-pii, android-logs-pii, escape-secrets-and-pii, palmer-sensitive-user-data, willison-private-data, veracode-xss-log-injection)
- run-static-analysis-on-generated-code: new (claims: sabra-static-analysis, codeql-variant-analysis, copilot-agent-scans, claude-code-security-review, thoughtworks-tdd-static-analysis)

Second-check corrections, refuted (criteria 3 applies to these claims):
- fu-copilot-github-snippets-weaknesses: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST
- gitguardian-2025-public-repo-baseline: refuted (quote-found yes, supports-claim partly); trust 56 -> 36; a rule citing it cannot carry MUST
- willison-private-data: refuted (quote-found yes, supports-claim partly); trust 55 -> 35; a rule citing it cannot carry MUST
- stryker-mutation: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- tenzai-security-controls-failed: refuted (quote-found yes, supports-claim partly); trust 44 -> 24; a rule citing it cannot carry MUST
- tenzai-improper-authorization: refuted (quote-found yes, supports-claim partly); trust 46 -> 26; a rule citing it cannot carry MUST
- tenzai-no-sqli-xss: refuted (quote-found yes, supports-claim partly); trust 46 -> 26; a rule citing it cannot carry MUST
- tenzai-ssrf-all-agents: refuted (quote-found yes, supports-claim partly); trust 45 -> 25; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

none

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `rules.md` (and every part that follows the rules): the verdict `flag-ssrf-in-server-side-fetches` is `new` (claim: tenzai-ssrf-all-agents), and the guideline has no rule for it. Every instance of the gap: there is no rule in `## Rules`; no line in `a-complete-review-must-establish.md` or `a-build-must-establish.md`; no SSRF sign in `what-a-reviewer-looks-for.md` item 3; no word of it in `rationale.md`; the intro's family list and the `summary` leave it out; and the SecurityWeek source that is the claim's citation (https://www.securityweek.com/vibe-coding-tested-ai-agents-nail-sqli-but-fail-miserably-on-security-controls/) is missing from `meta.references` and `references.md`. Fix: add `flag-ssrf-in-server-side-fetches` under `### Input and injection` at SHOULD, never MUST, because `tenzai-ssrf-all-agents` was refuted by the second check. For example: "A reviewer SHOULD flag a server-side request whose URL or host comes from user input without being checked against the destinations the app allows (claim: tenzai-ssrf-all-agents)". Add one review-bar line and one build-bar line for it, an SSRF sign in item 3, and a rationale sentence saying the rule rests on one secondary, partly refuted vendor claim from a 15-app study. Add SSRF to the intro's family list and to the `summary`, and add the SecurityWeek URL to `meta.references` and `references.md`.
- R1.2: `rules.md`, `treat-llm-output-as-untrusted-input`: two supported practices named by this rule's own verdict are carried by no rule. Yet `rationale.md` ("Input and injection") gives both as evidence for the rules, and `what-a-reviewer-looks-for.md` item 3 lists the first as a sign. They are `owasp-llm01-least-privilege` (trust 84: restrict the model's privileges to the minimum its operations need) and `owasp-ai-cs-untrusted-repo-content` (trust 76: treat the repository content an AI coding agent processes as untrusted input). As written, the rationale claims support for requirements the rules do not state. Fix: extend the rule at SHOULD, the research's strength, to keep the model's privileges to the minimum its task needs and to treat the repository content an agent reads as untrusted input. Cite both claims in the rule's citation, and add both practices to the rule's review-bar and build-bar lines.
- R1.3: `rules.md`, `flag-debug-mode-and-verbose-errors` (MUST) and `flag-exposed-debug-and-admin-endpoints` (SHOULD): the two rules overlap. A framework debugger or debug page left on in production is both a "debug mode or debugger" that the MUST blocks and a "page [or] service ... its users do not need" that the SHOULD only flags. The SHOULD rule's name says "debug", and `what-a-reviewer-looks-for.md` item 8 lists "debug routes" with the admin panels. So one practice stands at two strengths and two outcomes, block and flag. Fix: scope the SHOULD rule to unneeded features other than a framework's debug mode or debugger (which `flag-debug-mode-and-verbose-errors` blocks), and rename it so it no longer promises debug coverage, for example `flag-unneeded-features-and-admin-endpoints`. Change its review-bar and build-bar lines to match. No `renames.json` entry is needed, because no verdict names the old rule.
- R1.4: `rules.md`, `flag-personal-data-in-logs-and-exposed-stores` (SHOULD): its second clause, "personal data held where the access rules let unauthorized users read it", requires the same practice as `flag-open-database-access-rules` (MUST) and `enforce-authorization-server-side` (MUST). Its own claims for that clause (`palmer-sensitive-user-data`, `escape-secrets-and-pii`) are measured exposures through open row-level security, and `what-a-reviewer-looks-for.md` item 9 describes it as "tables of user data reachable through open database rules". A table of personal data with RLS off is therefore blocked by one rule and only flagged by another. Fix: drop the store clause from this rule and from its review-bar and build-bar lines, leaving the logging requirement. Cite `palmer-sensitive-user-data` and `escape-secrets-and-pii` from `flag-open-database-access-rules` instead, where they are evidence for the defect that rule blocks.
- R1.5: `intro.md`, first paragraph: it says to "Block" only secrets, client-only authorization and open database rules, and puts "debug modes and verbose errors" among the antipatterns to "flag". But `flag-debug-mode-and-verbose-errors` is a MUST that tells the reviewer to "treat as blocking", and the review bar says "or the review blocks the change". Fix: move debug modes and verbose error responses in production into the intro's list of what a reviewer blocks.
- R1.6: `rationale.md`, "Depth by risk", against `review-ai-code-before-merge`: the rationale says "no review is fine for low-risk, easily detected work, which is why depth scales", but `review-ai-code-before-merge` says each AI-generated change SHOULD be reviewed file by file before it merges. The two passages give a reader opposite guidance for low-risk changes. Fix: say in `scale-review-depth-to-risk` or its rationale that risk sets how closely the file-by-file review required by `review-ai-code-before-merge` is done. Skipping review of low-risk work, as Böckeler permits, is then a departure from that SHOULD that the review states with its reason, not something the guideline calls "fine".
- R1.7: `artifact.json`, `meta.tags`: both siblings in `reviewing/code-quality/` (`code-hygiene`, `law-of-demeter`) carry the family tag `code-quality`, and this guideline does not (cross-recipe-consistency, must-use-family-tag-vocabulary). Fix: add `code-quality` to `tags`.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

Disputes so far (disputes.md):

- R1.1: `flag-ssrf-in-server-side-fetches` is not written because its only support, `tenzai-ssrf-all-agents`, is a claim the second check refuted (trust 45 -> 25, supports-claim partly), and this run's acceptance criteria require that no rule or part cites a refuted claim; a rule with no unrefuted claim cannot meet gf-rule-cites-research or source fidelity, so the review-bar and build-bar lines, the SSRF sign, the intro and summary mention and the SecurityWeek reference it asks for are left out with it. The rationale ("Input and injection") states why no SSRF rule is written.

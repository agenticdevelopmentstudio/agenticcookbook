# Research agent run: vibe-code-antipatterns

The research team could not run (`team_probe.py researchteam`: "myteams is not on PATH"), so the research ran as
one fresh Opus Agent with the `research` prompt filled by `write_brief.py`. Its reply, verbatim:

---

I wrote both research files and the cookr check prints `✓ Research passed.`

**Files**
- /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns/research/research.json
- /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/contract-vibe-code-review-phase-1-of-3/cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns/research/research.md

**Claims per question** (143 in total, citing 72 distinct fetched URLs; the brief asked for at least 25)
- best-practices: 16
- known-solutions: 56
- platform-guidelines: 54
- experts-view: 17

**Measured sources:** 19 studies or reports counted defects. They are Pearce, Perry, Khoury, Fu, Spracklen, CSET, Veracode, Sabra, Li, Ghosh Paul, GitClear (2025 and 2026), Escape, Palmer / CVE-2025-48757, GitGuardian (2025 and 2026), Apiiro, Tenzai, Astra, Banik and Ren. Each claim names what was measured, the sample, the models and the date.

**Verdicts:** all are `new`, since the brief lists no rules. There are no `-prior` claims and `open_questions` is empty.
- review-ai-code-before-merge, new: copilot-review-test, copilot-agent-review-before-merge, claude-code-user-responsible, openssf-developer-responsible, openssf-evaluate-like-colleague, owasp-ai-cs-approval-before-merge, owasp-ai-cs-review-every-file, owasp-llm09-human-oversight, willison-reviewed-not-vibe, osmani-review-every-line, perry-assistant-users-less-secure, perry-assistant-users-overconfident
- scale-review-depth-to-risk, new: bockeler-three-factors, bockeler-high-review, bockeler-low-risk-no-review, thoughtworks-larger-change-sets, willison-forget-code-exists
- do-not-accept-working-code-as-secure, new: sabra-no-correlation-functional-quality, veracode-security-not-improving, veracode-45-percent-owasp, pearce-copilot-40-percent-vulnerable, cset-half-snippets-bugs, fu-copilot-github-snippets-weaknesses, khoury-chatgpt-not-robust, copilot-may-not-be-secure, apiiro-tenfold-findings, astra-137-findings, tenzai-security-controls-failed, osmani-miss-security
- flag-secrets-in-client-code, new: nextjs-public-inlined, vite-prefix-exposed, supabase-secret-key-never-browser, supabase-publishable-key-rls, escape-service-keys-in-bundles, escape-secrets-and-pii, wiz-keys-in-client-js, android-decompile, secrets-gradle-decompile, netlify-secrets-in-client-code, willison-password-shaped
- flag-committed-secrets, new: gitguardian-2026-claude-code-commits, gitguardian-2025-public-repo-baseline, apiiro-cloud-credentials, sabra-hardcoded-passwords-path-traversal, cwe-798-hardcoded-credentials, owasp-secrets-hardcoded, openssf-no-secrets, nextjs-env-gitignore, android-never-commit-keys, vercel-secret-type
- scan-for-secrets-before-merge, new: gitleaks-detects-secrets, gitleaks-pre-commit-ci, trufflehog-verifies-live, github-push-protection, netlify-secret-scanning-fails-build, owasp-secrets-pre-commit, copilot-agent-scans
- revoke-exposed-secrets, new: owasp-secrets-revoke, trufflehog-verifies-live
- enforce-authorization-server-side, new: owasp-a01-server-side, owasp-a01-deny-by-default, wiz-browser-not-trusted, palmer-client-backend-misaligned, tenzai-improper-authorization, tenzai-authz-most-serious, apiiro-design-flaws, astra-broken-access-control-most-severe, owasp-ai-cs-manual-security-tests
- flag-open-database-access-rules, new: supabase-rls-every-table, supabase-publishable-key-rls, supabase-secret-bypasses-rls, supabase-public-bucket, firebase-open-rules, firestore-never-allow-all, cve-2025-48757-lovable-rls, palmer-lovable-rls-endpoints, escape-missing-rls, escape-vibe-apps-scan, wiz-permissive-rls
- require-parameterized-queries-and-validated-input, new: owasp-sqli-parameterized, owasp-sqli-concatenation, openssf-validate-input, veracode-xss-log-injection, fu-copilot-github-snippets-weaknesses, sabra-hardcoded-passwords-path-traversal, tenzai-no-sqli-xss, pearce-copilot-40-percent-vulnerable
- flag-ssrf-in-server-side-fetches, new (a family beyond the brief's list): tenzai-ssrf-all-agents
- treat-llm-output-as-untrusted-input, new (a family beyond the brief's list): owasp-llm05-exec, owasp-llm05-parameterize, owasp-llm05-zero-trust, owasp-llm01-indirect, owasp-llm01-least-privilege, owasp-ai-cs-untrusted-repo-content
- verify-every-dependency-exists, new: spracklen-package-hallucination-rates, spracklen-unique-hallucinated-names, socket-43-percent-repeat, socket-slopsquatting-coined, socket-vet-dependencies, owasp-llm09-nonexistent-libraries, owasp-npm-confirm-ai-package-exists, owasp-ai-cs-verify-package, openssf-no-hallucinated-deps, npm-typosquat
- audit-and-pin-dependencies, new: owasp-ai-cs-dependency-audit, owasp-ai-cs-pin, osv-scanner-finds-vulnerable-deps, copilot-agent-scans
- flag-duplication-and-unrefactored-growth, new: gitclear-2025-cloned-lines, gitclear-2025-refactoring-decline, gitclear-2026-block-duplication, thoughtworks-duplication-churn, ghosh-paul-smells, jscpd-copy-paste-detector
- flag-swallowed-errors-and-missing-failure-paths, new: ren-exception-handling-challenges, cwe-1069-empty-catch, li-robustness-less-robust, li-robustness-missing-checks
- flag-tests-that-assert-nothing, new: banik-weak-oracles, banik-mock-module-under-test, owasp-ai-cs-new-mocks, owasp-ai-cs-pass-rate, owasp-ai-cs-flag-test-deletions, stryker-mutation, stryker-test-without-assertion, copilot-generated-tests-reviewed, thoughtworks-tdd-static-analysis
- flag-debug-mode-and-verbose-errors, new: django-debug, flask-debugger, owasp-a05-stack-traces, owasp-a05-unnecessary-features, owasp-error-handling-generic, openssf-no-internal-details-errors
- flag-permissive-cors, new: owasp-a01-cors, owasp-html5-cors-specific-domains, mdn-acao-wildcard
- require-rate-limiting, new: owasp-api4-rate-limiting, owasp-api4-limits-missing, tenzai-rate-limiting-1-of-15
- flag-missing-security-headers-and-csrf, new (a family beyond the brief's list): owasp-a05-security-headers, tenzai-no-security-headers, tenzai-no-csrf
- flag-personal-data-in-logs-and-exposed-stores, new: owasp-logging-pii, android-logs-pii, escape-secrets-and-pii, palmer-sensitive-user-data, willison-private-data, veracode-xss-log-injection
- run-static-analysis-on-generated-code, new: sabra-static-analysis, codeql-variant-analysis, copilot-agent-scans, claude-code-security-review, thoughtworks-tdd-static-analysis

**Weak spots for the author**
- **Tenzai figures are second- or third-hand.** I could not fetch Tenzai's own post. Its SSRF and authorization findings rest on SecurityWeek and InfoWorld. Its no-security-headers, no-CSRF and 1-of-15 rate-limiting figures appear only in a DEV Community post, scored 30–32. So `flag-ssrf-in-server-side-fetches` stands on one secondary claim. The rate-limiting and headers rules are carried mainly by OWASP.
- **Apiiro rests on SiliconANGLE alone.** Apiiro's own page would not render. Its 322% privilege-escalation figure was on no page I fetched, so it is not used.
- **CVE and Palmer are mirrors.** NVD and CVE.org did not render, so CVE-2025-48757 is cited from Tenable's mirror. Palmer's statement was read on a third-party mirror.
- **Error handling has no measured count.** No study counted empty catch blocks in generated code. That rule rests on Ren (a qualitative statement of the problems), Li (robustness) and CWE-1069.
- **No Apple or Windows guidance.** I fetched nothing from either owner.
- **Strengths are in research.md, not the verdicts.** The strength each rule's sources support is stated in research.md. Database rules, server-side authorization and debug mode carry "never" or MUST wording from their owners as safety duties. The rest stand at SHOULD.
- **Every claim is `single`.** No claim has two independent publishers holding the same quoted words.

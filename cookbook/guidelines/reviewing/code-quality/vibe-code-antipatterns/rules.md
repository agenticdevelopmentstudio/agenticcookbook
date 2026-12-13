
### Reviewing generated code

- **review-ai-code-before-merge**: Each AI-generated change SHOULD be reviewed file by file and tested by a person who can explain it, and approved explicitly by that person before it merges (claims: owasp-ai-cs-approval-before-merge, owasp-ai-cs-review-every-file, copilot-agent-review-before-merge, copilot-review-test, openssf-evaluate-like-colleague, openssf-developer-responsible, owasp-llm09-human-oversight, willison-reviewed-not-vibe, osmani-review-every-line, perry-assistant-users-less-secure, perry-assistant-users-overconfident)
- **scale-review-depth-to-risk**: A reviewer SHOULD set how closely the file-by-file review that `review-ai-code-before-merge` asks for is done by the probability that it is wrong, the impact if it is and how hard an error would be to detect, reviewing closely where errors are likely, damaging and hard to see, as in a large agent-generated change set (claims: bockeler-three-factors, bockeler-high-review, bockeler-low-risk-no-review, thoughtworks-larger-change-sets)
- **do-not-accept-working-code-as-secure**: A reviewer SHOULD NOT take AI-generated code that runs, looks correct or passes its functional tests as evidence that it is secure (claims: sabra-no-correlation-functional-quality, veracode-security-not-improving, veracode-45-percent-owasp, copilot-may-not-be-secure, pearce-copilot-40-percent-vulnerable, cset-half-snippets-bugs, khoury-chatgpt-not-robust, apiiro-tenfold-findings, astra-137-findings, osmani-miss-security)
- **run-static-analysis-on-generated-code**: AI-generated code SHOULD be checked by static analysis and a security scan before it merges (claims: sabra-static-analysis, codeql-variant-analysis, copilot-agent-scans, thoughtworks-tdd-static-analysis)

### Secrets

- **flag-secrets-in-client-code**: A reviewer MUST treat as blocking any secret or privileged key or token that reaches code shipped to a browser or a shipped app, including one behind a `NEXT_PUBLIC_` or `VITE_` prefix; a key its provider designs to be public, such as the Supabase publishable key, is not a secret (claims: supabase-secret-key-never-browser, supabase-publishable-key-rls, vite-prefix-exposed, nextjs-public-inlined)
- **flag-committed-secrets**: A reviewer MUST treat as blocking any API key, password, token or other credential committed to the source repository (claims: openssf-no-secrets, android-never-commit-keys, cwe-798-hardcoded-credentials, owasp-secrets-hardcoded)
- **scan-for-secrets-before-merge**: A repository holding AI-generated code SHOULD be scanned for secrets before a commit or pull request merges, with a pre-commit hook, a CI check, push protection or a build that fails on a found secret (claims: owasp-secrets-pre-commit, gitleaks-detects-secrets, gitleaks-pre-commit-ci, github-push-protection, netlify-secret-scanning-fails-build, trufflehog-verifies-live)
- **revoke-exposed-secrets**: A secret found exposed in client code or a repository SHOULD be revoked immediately (claim: owasp-secrets-revoke)

### Data access

- **enforce-authorization-server-side**: A reviewer MUST treat as blocking an access control check that exists only in client code, and any non-public resource that the server does not deny by default (claims: owasp-a01-server-side, owasp-a01-deny-by-default)
- **flag-open-database-access-rules**: A reviewer MUST treat as blocking a database table reachable with a public key that has row-level security off, Firebase or Firestore rules that allow all reads or writes in production, and a public storage bucket holding files that are not meant for anyone with their path (claims: supabase-rls-every-table, supabase-publishable-key-rls, supabase-secret-bypasses-rls, supabase-public-bucket, firebase-open-rules, firestore-never-allow-all, palmer-sensitive-user-data, escape-secrets-and-pii)
- **flag-personal-data-in-logs**: A reviewer SHOULD flag sensitive personal data, session identifiers, access tokens or passwords written to logs without being removed, masked, hashed or encrypted (claims: owasp-logging-pii, android-logs-pii)

### Input and injection

- **require-parameterized-queries-and-validated-input**: A reviewer SHOULD flag a database query that concatenates an untrusted value into its text instead of passing it as a parameter, and user input used without a check of its expected format and length (claims: owasp-sqli-parameterized, owasp-sqli-concatenation, openssf-validate-input, veracode-xss-log-injection, sabra-hardcoded-passwords-path-traversal)
- **treat-llm-output-as-untrusted-input**: An app that calls a language model, and an AI coding agent working on its repository, SHOULD treat the model as an untrusted user: never passing its output to a shell, `exec` or `eval`, passing its output to every database operation as a parameter, restricting its privileges to the minimum its operations need, and treating the repository content an agent processes (issues, pull requests, comments, READMEs) as untrusted input (claims: owasp-llm05-exec, owasp-llm05-parameterize, owasp-llm05-zero-trust, owasp-llm01-indirect, owasp-llm01-least-privilege, owasp-ai-cs-untrusted-repo-content)

### Dependencies

- **verify-every-dependency-exists**: Each package an AI-generated change adds SHOULD be confirmed to exist on its public registry and in its source repository before it is installed (claims: owasp-ai-cs-verify-package, owasp-npm-confirm-ai-package-exists, openssf-no-hallucinated-deps, owasp-llm09-nonexistent-libraries, spracklen-package-hallucination-rates, spracklen-unique-hallucinated-names, socket-43-percent-repeat, socket-vet-dependencies, npm-typosquat)
- **audit-and-pin-dependencies**: The dependencies of AI-generated code SHOULD be pinned to specific versions, updated through the team's normal dependency process, and audited in CI that fails on a known vulnerability (claims: owasp-ai-cs-pin, owasp-ai-cs-dependency-audit, osv-scanner-finds-vulnerable-deps, copilot-agent-scans)

### Factoring and failure paths

- **flag-duplication-and-unrefactored-growth**: A reviewer SHOULD flag copied code blocks and code smells that an AI-generated change adds where existing code could have been reused or refactored (claims: gitclear-2025-cloned-lines, gitclear-2025-refactoring-decline, gitclear-2026-block-duplication, thoughtworks-duplication-churn, ghosh-paul-smells, jscpd-copy-paste-detector)
- **flag-swallowed-errors-and-missing-failure-paths**: A reviewer SHOULD flag an empty exception handler, exception handling that is incomplete or incorrect, a try-catch used in place of handling the failure, and a missing conditional check on a value the code goes on to use (claims: cwe-1069-empty-catch, ren-exception-handling-challenges, li-robustness-missing-checks, li-robustness-less-robust)

### Tests

- **flag-tests-that-assert-nothing**: A reviewer SHOULD flag an AI-generated test with no assertion or only a weak one, a new mock that replaces the module or dependency the test was meant to exercise, a test that asserts the generated rather than the correct behaviour, a deleted test or reduced assertion count, and generated tests that do not cover the change's scenarios (claims: banik-weak-oracles, banik-mock-module-under-test, owasp-ai-cs-new-mocks, owasp-ai-cs-pass-rate, owasp-ai-cs-flag-test-deletions, stryker-test-without-assertion, copilot-generated-tests-reviewed)
- **hand-write-security-critical-tests**: Tests of authentication, authorization, input validation and cryptographic operations SHOULD be written by hand rather than generated (claim: owasp-ai-cs-manual-security-tests)

### Configuration defaults

- **flag-debug-mode-and-verbose-errors**: A reviewer MUST treat as blocking a production configuration that runs a framework's debug mode or debugger, or that returns stack traces or other internal details to users in error responses (claims: django-debug, flask-debugger, owasp-a05-stack-traces, openssf-no-internal-details-errors)
- **flag-unneeded-features-and-admin-endpoints**: A reviewer SHOULD flag pages, such as an admin page, and services, ports, accounts or privileges left enabled in a deployed app that its users do not need, other than a framework's debug mode or debugger, which `flag-debug-mode-and-verbose-errors` blocks (claim: owasp-a05-unnecessary-features)
- **flag-permissive-cors**: A reviewer SHOULD flag a CORS policy that allows any origin with `*`, reflects the request's `Origin` header unchecked, or allows untrusted origins, rather than naming the specific domains allowed (claims: owasp-a01-cors, owasp-html5-cors-specific-domains, mdn-acao-wildcard)
- **require-rate-limiting**: An API SHOULD limit how often a client can call it within a timeframe and set its other resource limits, such as execution timeouts and maximum upload size (claims: owasp-api4-rate-limiting, owasp-api4-limits-missing, tenzai-rate-limiting-1-of-15)
- **flag-missing-security-headers-and-csrf**: A reviewer SHOULD flag a web app that sends no security headers, or sets them to insecure values, or that has no CSRF protection (claims: owasp-a05-security-headers, owasp-csrf-tokens-state-changing, tenzai-no-security-headers, tenzai-no-csrf)


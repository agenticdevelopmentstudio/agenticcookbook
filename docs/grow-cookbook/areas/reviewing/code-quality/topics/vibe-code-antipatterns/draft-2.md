---
id: c878e6d2-3881-44f9-9adf-241e0e929d79
title: "Vibe Code Antipatterns"
type: guideline
version: 1.0.0
status: draft
language: en
created: 2026-12-13
modified: 2026-12-13
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Review a vibe-coded or AI-generated app for the antipatterns measured in such code: secrets in client bundles or the repository, authorization missing or enforced only in the client, open database rules and public buckets, unparameterized queries and unchecked input, model output and agent input trusted, hallucinated or unpinned dependencies, duplication and code smells, swallowed errors, tests that assert nothing or are missing, debug modes and verbose errors, unneeded admin pages and services, permissive CORS, missing rate limits and headers, and personal data in logs; apply it whenever such code is reviewed before merge or release."
platforms: []
tags:
  - vibe-coding
  - ai-generated-code
  - code-review
  - security
  - code-quality
depends-on: []
related:
  - b712c766-af1f-4716-b8fb-34bf0bbb13eb
  - 926dff1a-dc12-46a4-b8c1-bdedbc142afd
  - 2609037a-fb89-4b49-88b0-7e4295e5d6f6
  - 4ca8a3d5-cdcc-4f74-a2ec-3a198608b419
  - 8ea0409f-405a-4f4d-9bbf-54bf21c86d33
  - 22f1ca04-2d1d-4faf-8bf0-c6abcd60802c
  - 647b7d54-41fc-4f31-96e4-3d23ae49f92b
  - 425271ea-92b6-4df6-9a83-94795f1be377
  - 51e1f37a-919e-4e42-b439-ffdf0c2ef2e8
  - e5af9ba5-f484-40c3-9738-470090f5241c
  - e446ee3e-b8f2-40e7-b93d-3113e6a95e5d
  - 1b79f7dc-16c4-40d7-ab9d-d03449bf21dc
references:
  - https://arxiv.org/abs/2108.09293
  - https://arxiv.org/abs/2211.03622
  - https://arxiv.org/abs/2304.09655
  - https://arxiv.org/abs/2309.15606
  - https://arxiv.org/abs/2406.10279
  - https://arxiv.org/abs/2503.20197
  - https://arxiv.org/abs/2508.14727
  - https://arxiv.org/abs/2510.03029
  - https://arxiv.org/abs/2606.18168
  - https://cset.georgetown.edu/publication/cybersecurity-risks-of-ai-generated-code/
  - https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
  - https://escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding/
  - https://www.tenable.com/cve/CVE-2025-48757
  - https://welcome-b52.pages.dev/posts/2025/05/statement-on-CVE-2025-48757
  - https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/
  - https://www.gitclear.com/ai_assistant_code_quality_2025_research
  - https://www.gitclear.com/write_only_mode_ai_research
  - https://www.infoworld.com/article/4116937/output-from-vibe-coding-tools-prone-to-critical-security-flaws-study-finds-2.html
  - https://dev.to/hari_prakash_b0a882ec9225/vibe-coding-security-69-vulnerabilities-found-in-ai-generated-apps-is-yours-safe-5hcn
  - https://siliconangle.com/2025/09/04/apiiro-report-finds-ai-code-assistants-increase-developer-speed-heighten-security-risk/
  - https://www.getastra.com/reports/vibe-coding-security-risks-study
  - https://www.wiz.io/blog/common-security-risks-in-vibe-coded-apps
  - https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions
  - https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html
  - https://top10.owasp.org/2021/A01_2021-Broken_Access_Control/index.html
  - https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/index.html
  - https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption
  - https://genai.owasp.org/llmrisk/llm092025-misinformation/
  - https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/
  - https://genai.owasp.org/llmrisk/llm01-prompt-injection/
  - https://cwe.mitre.org/data/definitions/798.html
  - https://cwe.mitre.org/data/definitions/1069.html
  - https://supabase.com/docs/guides/database/postgres/row-level-security
  - https://supabase.com/docs/guides/api/api-keys
  - https://supabase.com/docs/guides/storage/security/access-control
  - https://firebase.google.com/docs/rules/insecure-rules
  - https://firebase.google.com/docs/firestore/security/get-started
  - https://nextjs.org/docs/app/guides/environment-variables
  - https://vite.dev/guide/env-and-mode
  - https://vercel.com/docs/environment-variables/sensitive-environment-variables
  - https://docs.netlify.com/build/environment-variables/secrets-controller/
  - https://developer.android.com/privacy-and-security/security-tips
  - https://github.com/google/secrets-gradle-plugin
  - https://docs.djangoproject.com/en/stable/ref/settings/
  - https://flask.palletsprojects.com/en/stable/debugging/
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin
  - https://docs.npmjs.com/threats-and-mitigations
  - https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks
  - https://github.com/gitleaks/gitleaks
  - https://github.com/trufflesecurity/trufflehog
  - https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection
  - https://google.github.io/osv-scanner/
  - https://github.com/kucherenko/jscpd
  - https://codeql.github.com/docs/codeql-overview/about-codeql/
  - https://stryker-mutator.io/docs/
  - https://docs.github.com/en/copilot/responsible-use/copilot-code-completion
  - https://docs.github.com/en/copilot/responsible-use/copilot-cloud-agent
  - https://code.claude.com/docs/en/security
  - https://simonwillison.net/2025/Mar/19/vibe-coding/
  - https://addyo.substack.com/p/the-70-problem-hard-truths-about
  - https://www.martinfowler.com/articles/exploring-gen-ai/to-vibe-or-not-vibe.html
  - https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code
approved-by: ""
approved-date: ""
triggers:
  - security-review
  - code-review
  - pre-pr
  - dependency-management
---

# Vibe Code Antipatterns

Review AI-generated code before it merges, and do not take code that runs as code that is secure. Block secrets shipped in client code or committed to the repository, authorization that only the client enforces, database rules left open, and debug modes and verbose error responses in production, and flag the other antipatterns measured in generated apps: unparameterized queries, model output trusted as code, dependencies that do not exist or are unpinned, duplication, swallowed errors, tests that assert nothing, unneeded admin pages and services, permissive CORS, missing rate limits and headers, and personal data in logs.

This guideline is for a reviewer of a vibe-coded or AI-generated app. Vibe coding is building an app by prompting a model and accepting its code with little or no reading of it; AI-generated code is any code an assistant or agent wrote. The guideline covers nine antipattern families: secrets in client code or the repository; authorization missing or enforced only in the client, and database access rules left open; unvalidated input and injection, including model output used as code; dependencies that do not exist, or are unpinned or vulnerable; poorly factored code; swallowed errors and missing failure paths; tests missing or asserting nothing; insecure configuration defaults; and personal data logged or stored unprotected. For each family it gives the reviewer's rule and the signs in code and configuration that find it. The author's side of each family has its own home, which this guideline links rather than restates: [adc.guideline.implementing.security.secure-storage](cookbook:926dff1a-dc12-46a4-b8c1-bdedbc142afd) for storing secrets, [adc.guideline.implementing.security.authorization](cookbook:2609037a-fb89-4b49-88b0-7e4295e5d6f6) for access control, [adc.guideline.implementing.security.input-validation](cookbook:4ca8a3d5-cdcc-4f74-a2ec-3a198608b419) for queries and input, [adc.guideline.implementing.security.dependency-security](cookbook:b712c766-af1f-4716-b8fb-34bf0bbb13eb) for adding packages, [adc.guideline.reviewing.code-quality.code-hygiene](cookbook:1b79f7dc-16c4-40d7-ab9d-d03449bf21dc) for dead code a change leaves, [adc.principle.fail-fast](cookbook:425271ea-92b6-4df6-9a83-94795f1be377) and [adc.principle.errors-as-values](cookbook:51e1f37a-919e-4e42-b439-ffdf0c2ef2e8) for error handling, [adc.guideline.testing.properties-of-good-tests](cookbook:e5af9ba5-f484-40c3-9738-470090f5241c) for what a test must show, [adc.guideline.implementing.feature-management.debug-mode](cookbook:e446ee3e-b8f2-40e7-b93d-3113e6a95e5d) for keeping debug features out of a release, [adc.guideline.implementing.security.cors](cookbook:8ea0409f-405a-4f4d-9bbf-54bf21c86d33) for cross-origin policy, and [adc.guideline.implementing.security.sensitive-data](cookbook:22f1ca04-2d1d-4faf-8bf0-c6abcd60802c) and [adc.guideline.implementing.security.pii-handling](cookbook:647b7d54-41fc-4f31-96e4-3d23ae49f92b) for personal data.

Following this guideline means keeping every MUST rule below, keeping each SHOULD and SHOULD NOT rule or stating why a review departs from it. Each rule is a bullet that starts with its name in bold and states its level with an upper-case RFC 2119 keyword; the text outside the `## Rules` part is informative.

## Rules

### Reviewing generated code

- **review-ai-code-before-merge**: Each AI-generated change SHOULD be reviewed file by file and tested by a person who can explain it, and approved explicitly by that person before it merges (claims: owasp-ai-cs-approval-before-merge, owasp-ai-cs-review-every-file, copilot-agent-review-before-merge, copilot-review-test, openssf-evaluate-like-colleague, openssf-developer-responsible, owasp-llm09-human-oversight, willison-reviewed-not-vibe, osmani-review-every-line, perry-assistant-users-less-secure, perry-assistant-users-overconfident)
- **scale-review-depth-to-risk**: A reviewer SHOULD set how closely the file-by-file review that `review-ai-code-before-merge` asks for is done by the probability that it is wrong, the impact if it is and how hard an error would be to detect, reviewing closely where errors are likely, damaging and hard to see, as in a large agent-generated change set (claims: bockeler-three-factors, bockeler-high-review, bockeler-low-risk-no-review, thoughtworks-larger-change-sets)
- **do-not-accept-working-code-as-secure**: A reviewer SHOULD NOT take AI-generated code that runs, looks correct or passes its functional tests as evidence that it is secure (claims: sabra-no-correlation-functional-quality, veracode-security-not-improving, veracode-45-percent-owasp, copilot-may-not-be-secure, pearce-copilot-40-percent-vulnerable, cset-half-snippets-bugs, khoury-chatgpt-not-robust, apiiro-tenfold-findings, astra-137-findings, osmani-miss-security)
- **run-static-analysis-on-generated-code**: AI-generated code SHOULD be checked by static analysis and a security scan before it merges (claims: sabra-static-analysis, codeql-variant-analysis, copilot-agent-scans, thoughtworks-tdd-static-analysis)

### Secrets

- **flag-secrets-in-client-code**: A reviewer MUST treat as blocking any secret key, API key or token that reaches code shipped to a browser or a shipped app, including any value behind a `NEXT_PUBLIC_` or `VITE_` prefix (claims: supabase-secret-key-never-browser, vite-prefix-exposed, nextjs-public-inlined)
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
- **flag-missing-security-headers-and-csrf**: A reviewer SHOULD flag a web app that sends no security headers, or sets them to insecure values, or that has no CSRF protection (claims: owasp-a05-security-headers, tenzai-no-security-headers, tenzai-no-csrf)

## What a reviewer looks for

This section is informative: it lists the signs in code and configuration that point to each antipattern family, drawn from the research.

1. **Secrets in client code or the repository.** A variable named `NEXT_PUBLIC_*` or `VITE_*` that holds a key, token or password: Next.js inlines the first into the browser bundle and Vite exposes the second in client source. A Supabase secret (`service_role`) key anywhere in front-end code; Escape found such keys retrievable from the front-end bundles of vibe-coded apps, and Wiz found API keys and service-account credentials hardcoded in client JavaScript. A key compiled into a mobile app, which decompiling recovers even when the Secrets Gradle Plugin keeps it out of version control. Anything shaped like a password in source, config or a committed `.env` file (Next.js says `.env` files should almost never be committed; Vite says to ignore `*.local` env files), and a secret stored in a hosting platform's plain variable rather than its write-only secret type (Vercel). A secret scanner's finding, from Gitleaks, TruffleHog, GitHub push protection or Netlify's build scan.
2. **Authorization missing or client-only, and open database rules.** Authentication or a role check written in browser JavaScript, sometimes with the password in it (Wiz); routes, API handlers or server functions with no check of who is calling; a policy that the client applies but the backend does not (Palmer's misaligned RLS). In Supabase, a table in an exposed schema with RLS disabled, a policy such as `using (true)`, a service key used where the publishable key belongs, or a bucket marked public. In Firebase, rules such as `allow read, write: if true;`. A request with the public key to a table that returns another user's rows.
3. **Unvalidated input and injection.** SQL built with string concatenation, template strings or f-strings; a value concatenated into a query before it is prepared; input taken from a request with no check of its format or length; user input written to HTML or to logs unencoded (Veracode measured cross-site scripting and log injection failures in most relevant cases); a file path built from input (Sabra et al.). In an app with a model feature: model output passed to `exec`, `eval`, a shell or a raw query, and a model given more privileges than its task needs while it reads websites or files; a coding agent that acts on instructions found in issues, pull requests, comments or READMEs.
4. **Dependencies.** A package name that does not resolve on its registry or has no source repository; a recently published or near-namesake package; a manifest with version ranges rather than pins, or a version the assistant chose with no check against known CVEs; no lockfile or audit step (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`, OSV-Scanner) in CI.
5. **Poorly factored code.** Blocks repeated across files, which a copy/paste detector such as jscpd reports; new code that re-implements a helper the codebase already has; implementation-level code smells, which Ghosh Paul et al. found more of in generated code than in reference solutions; a change that only adds lines and never moves or consolidates existing ones. Dead code a change leaves is covered by [adc.guideline.reviewing.code-quality.code-hygiene](cookbook:1b79f7dc-16c4-40d7-ab9d-d03449bf21dc).
6. **Swallowed errors and missing failure paths.** An empty `catch` or `except` block; a broad try-catch around a whole function that logs and continues or returns a default; a call whose error result is ignored; a value from input, a network call or a lookup used with no check that it is present and in range. The author's rules are in [adc.principle.fail-fast](cookbook:425271ea-92b6-4df6-9a83-94795f1be377) and [adc.principle.errors-as-values](cookbook:51e1f37a-919e-4e42-b439-ffdf0c2ef2e8).
7. **Tests missing or asserting nothing.** A test with no assertion, or one that checks only that a mock was called; a mock of the module under test, so the test passes by construction; an expected value copied from the code's own output; a pull request that deletes tests or lowers the assertion count; a high pass rate or coverage figure offered as the evidence; new behaviour with no test, or generated tests that do not cover all of its scenarios; no hand-written test for login, permission checks, input validation or cryptography.
8. **Insecure configuration defaults.** `DEBUG = True` in Django settings, `app.run(debug=True)` or the Werkzeug debugger in a Flask deployment; stack traces or database errors in an API response; an admin page, a test route, a sample account, a service or an open port the app's users do not need left in the deployed app; `Access-Control-Allow-Origin: *`, or the request's `Origin` echoed back; no rate limiter on login, sign-up or expensive endpoints, and no timeout or upload size limit; responses without `Content-Security-Policy`, `Strict-Transport-Security` or `X-Frame-Options`; state-changing forms without a CSRF token.
9. **Personal data logged or stored unprotected.** Log lines that print a whole request, user object, session ID, token or password; logging left at a verbose level in a production mobile app. Personal data stored where anyone can read it, such as a table of user data with RLS off or a public bucket of user files (Palmer, Escape's 175 instances of exposed personal data), is the open-rules defect that `flag-open-database-access-rules` blocks.

## Checking a generated app

This section is informative: it shows one order and the tools that make the rules practical, not a required method.

1. Read the change first. Note which files an agent touched, how large the change set is, and whether the app is public or holds user data or credentials; those set how closely each family below is reviewed.
2. Run the scanners. A secret scanner (Gitleaks as a pre-commit hook or GitHub Action, TruffleHog to confirm whether a found secret is live, so a live one is revoked at its provider), static analysis (CodeQL, or SonarQube as Sabra et al. used it), a dependency audit (OSV-Scanner or the ecosystem's audit command), and a copy/paste detector (jscpd). Anthropic's `/security-review` command and GitHub's agent scans cover part of this on the branch.
3. Read the client. Search the built bundle and the source for public-prefixed variables, keys and tokens, and for access checks that run only in the browser.
4. Read the backend's rules. List every table, bucket and rules file; confirm RLS or equivalent rules are on and that public access is intended.
5. Read the configuration. Check the production settings for debug flags, error detail, CORS, rate limits, resource limits and security headers.
6. Read the tests. Check each new test for a real assertion against independently known behaviour, and the diff for deleted tests and new mocks.
7. Confirm each new package. Look it up on its registry and its source repository before installing it.

## Examples

This section is informative; the snippets below illustrate signs a reviewer looks for and are not a required form.

A secret behind a public prefix, inlined into the browser bundle (Next.js):

```ts
// Flagged: NEXT_PUBLIC_ values are inlined into the JavaScript sent to the browser.
const supabase = createClient(url, process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY!);

// The browser gets only the publishable key; the secret key stays in server code.
const supabase = createClient(url, process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!);
```

An access check that only the client enforces:

```js
// Flagged: anyone can call the API without going through this check.
if (user.role === "admin") { showDeleteButton(); }

// The server checks the caller on every request and denies by default.
app.delete("/api/posts/:id", requireRole("admin"), deletePost);
```

A query built by concatenation, and its parameterized form (Python):

```python
# Flagged: the untrusted value becomes part of the SQL text.
cur.execute(f"SELECT * FROM users WHERE email = '{email}'")

# The value is passed as a parameter.
cur.execute("SELECT * FROM users WHERE email = %s", (email,))
```

A table left open, and RLS turned on (Supabase SQL):

```sql
-- Flagged: with RLS off, the publishable key reads and writes every row.
create table profiles (id uuid primary key, email text);

alter table profiles enable row level security;
create policy "own profile" on profiles for select using (auth.uid() = id);
```

A swallowed error and a test that asserts nothing (JavaScript):

```js
// Flagged: the failure disappears.
try { await saveOrder(order); } catch (e) {}

// Flagged: the test runs the code but checks nothing about its result.
test("saves order", async () => { await saveOrder(order); });
```

## A complete review must establish

- `review-ai-code-before-merge`: every file of the AI-generated change was read and the change tested by a person who can explain it, and that person approved it before merge, or the review says why not
- `scale-review-depth-to-risk`: the review states the probability, impact and detectability it judged the change by, set how closely it read each file by them, and reviewed closely where they are high
- `do-not-accept-working-code-as-secure`: no finding was dismissed because the code runs or its functional tests pass
- `run-static-analysis-on-generated-code`: static analysis and a security scan ran on the change and their findings were triaged, or the review says why not
- `flag-secrets-in-client-code`: no secret key, API key or token reaches code shipped to a browser or a shipped app, including behind a `NEXT_PUBLIC_` or `VITE_` prefix, or the review blocks the change
- `flag-committed-secrets`: no credential is committed to the repository, or the review blocks the change
- `scan-for-secrets-before-merge`: a secret scan ran before merge and its findings were resolved, or the review says why not
- `revoke-exposed-secrets`: every secret found exposed has been revoked, or the review says why not
- `enforce-authorization-server-side`: every access check on a non-public resource is made on the server and denies by default, or the review blocks the change
- `flag-open-database-access-rules`: every table reachable with a public key has row-level security on, no production rules allow all, and no public bucket holds files not meant for anyone, or the review blocks the change
- `flag-personal-data-in-logs`: no sensitive personal data, session identifier, access token or password is logged without being removed, masked, hashed or encrypted, or the review flags it
- `require-parameterized-queries-and-validated-input`: no query concatenates an untrusted value and user input is checked for format and length, or the review flags it
- `treat-llm-output-as-untrusted-input`: no model output reaches a shell, `exec` or `eval`, every database operation on it is parameterized, the model holds no privilege beyond what its operations need, and repository content an agent processes is treated as untrusted input, or the review says why not
- `verify-every-dependency-exists`: every added package was confirmed on its registry and in its source repository, or the review says why not
- `audit-and-pin-dependencies`: added dependencies are pinned and audited in CI that fails on a known vulnerability, or the review says why not
- `flag-duplication-and-unrefactored-growth`: copied blocks and code smells the change adds are flagged where existing code could have been reused or refactored
- `flag-swallowed-errors-and-missing-failure-paths`: no empty exception handler, incomplete or incorrect handling, try-catch in place of handling, or missing check on a used value is left unflagged
- `flag-tests-that-assert-nothing`: no test without a real assertion, mock of the code under test, test of generated rather than correct behaviour, unexplained deleted test or assertion, or scenario of the change left without a test is left unflagged
- `hand-write-security-critical-tests`: tests of authentication, authorization, input validation and cryptographic operations were written by hand, or the review says why not
- `flag-debug-mode-and-verbose-errors`: the production configuration runs no debug mode or debugger and returns no stack trace or internal detail to users, or the review blocks the change
- `flag-unneeded-features-and-admin-endpoints`: no page, such as an admin page, and no service, port, account or privilege the users do not need is left enabled, or the review flags it
- `flag-permissive-cors`: the CORS policy names specific allowed domains, with no `*`, reflected `Origin` or untrusted origin, or the review flags it
- `require-rate-limiting`: the API limits call rates and sets its other resource limits, or the review says why not
- `flag-missing-security-headers-and-csrf`: the app sends security headers with secure values and has CSRF protection, or the review flags it

## A build must establish

- `review-ai-code-before-merge`: the merged change carries the approval of a person who reviewed every file of it
- `scale-review-depth-to-risk`: the record of the change states the risk it was reviewed at
- `do-not-accept-working-code-as-secure`: the change's security checks ran in addition to its functional tests
- `run-static-analysis-on-generated-code`: static analysis and a security scan ran on the change in CI with no untriaged finding
- `flag-secrets-in-client-code`: the built client bundle and app binary contain no secret key, API key or token, and no secret sits behind a `NEXT_PUBLIC_` or `VITE_` prefix
- `flag-committed-secrets`: the repository and its history contain no committed credential
- `scan-for-secrets-before-merge`: a secret scanner runs as a pre-commit hook, a CI check, push protection or a build check, and passes
- `revoke-exposed-secrets`: each secret that was exposed has been revoked at its provider
- `enforce-authorization-server-side`: every non-public route and API handler checks the caller on the server and denies by default
- `flag-open-database-access-rules`: every table reachable with a public key has row-level security on, no production rules allow all, and no bucket holding private files is public
- `flag-personal-data-in-logs`: no log statement writes sensitive personal data, a session identifier, an access token or a password without removing, masking, hashing or encrypting it
- `require-parameterized-queries-and-validated-input`: every database query passes untrusted values as parameters and every user input is checked for format and length
- `treat-llm-output-as-untrusted-input`: no model output is passed to a shell, `exec` or `eval`, every database operation on it is parameterized, the model's privileges are the minimum its operations need, and an agent treats the repository content it processes as untrusted input
- `verify-every-dependency-exists`: every declared dependency resolves on its public registry and has a source repository
- `audit-and-pin-dependencies`: every dependency is pinned to a specific version and CI fails on a known-vulnerable one
- `flag-duplication-and-unrefactored-growth`: a copy/paste detector reports no block the change copied where existing code could be reused
- `flag-swallowed-errors-and-missing-failure-paths`: no exception handler is empty, and each failure is handled or passed on rather than caught and ignored
- `flag-tests-that-assert-nothing`: each new test asserts behaviour known independently of the code, mocks nothing it is meant to exercise, no test was deleted or weakened without a stated reason, and the change's scenarios each have a test
- `hand-write-security-critical-tests`: the tests of authentication, authorization, input validation and cryptographic operations were written by hand
- `flag-debug-mode-and-verbose-errors`: the production configuration has debug mode and the debugger off, and error responses carry no stack trace or internal detail
- `flag-unneeded-features-and-admin-endpoints`: the deployed app enables no admin or other page, service, port, account or privilege its users do not need
- `flag-permissive-cors`: the CORS configuration allows only named domains
- `require-rate-limiting`: every API endpoint has a rate limit and its other resource limits set
- `flag-missing-security-headers-and-csrf`: every response carries security headers with secure values, and every state-changing request is protected against CSRF

## Rationale

This section is informative: it gives the evidence behind the rules and its gaps.

- **Review before merge.** OWASP's Secure Coding with AI Cheat Sheet requires explicit approval before AI-generated code merges and a review of every file in an agent's pull request; OpenSSF holds the developer who accepts the code responsible for it and says to evaluate it as a colleague's code; GitHub and Anthropic put review and testing on the user; OWASP's LLM Top 10 asks for human oversight. Willison draws the line: code you reviewed, tested and can explain is software development, not vibe coding. In Perry et al.'s user study, assistant users wrote less secure code and were more confident it was secure. The vendors and OpenSSF say "should", and only the OWASP cheat sheet says "require", so the rule stands at SHOULD.
- **Depth by risk.** Böckeler weighs the probability an AI is wrong, the impact and the detectability, and says high review is advisable where errors are likely, damaging and hard to detect; she also says that vibe coding without review is fine for errors that are unlikely, low-impact and easily detected. Here those factors set how closely the file-by-file review that `review-ai-code-before-merge` asks for is done, not whether it is done: a review that skips low-risk work as Böckeler permits departs from that SHOULD, and states so with its reason. Thoughtworks warns that agents produce larger change sets that are harder to review. An app that is public, or holds user data or credentials, sits at the high end.
- **Working is not secure.** Sabra et al. found no direct correlation between a model's functional performance and the quality and security of its code; Veracode found newer models better at correctness but not at security, with OWASP Top 10 flaws in 45% of its test cases; GitHub's own documentation says correct-looking suggestions may not be secure. Pearce et al. (about 40% of 1,689 Copilot programs in CWE-seeded scenarios), CSET (almost half of snippets from five models) and Khoury et al. measured security defects at substantial rates; Apiiro (via SiliconANGLE) reported a tenfold rise in findings among assistant users and Astra confirmed 137 findings in four builder-made apps. These designs differ and their rates are not comparable: none sets a threshold, and together they say every AI-generated change is checked. Sabra et al., CodeQL's variant analysis and Thoughtworks support static analysis as that check.
- **Secrets.** Supabase says a secret key is never put in a browser, a shipped app or source control; Vite says `VITE_` variables must not hold sensitive values; Next.js inlines `NEXT_PUBLIC_` values into the browser bundle. OpenSSF says AI output never includes keys, passwords or secrets, Android says never commit API keys, and MITRE (CWE-798) and OWASP name hard-coded credentials. These owners state the duty as "never" or "must not", so the two secrets rules are MUST. The measured exposure matches: Escape found 400+ exposed secrets in 5,600 vibe-coded apps and Supabase service keys in front-end bundles; Wiz reports keys in client JavaScript; GitGuardian measured a 3.2% secret-leak rate in commits assisted by Anthropic's coding agent against a 1.5% baseline; Apiiro (via SiliconANGLE) reported more cloud credentials leaked by Copilot users; Android and Google's Secrets Gradle Plugin warn that decompiling recovers keys compiled into an app. OWASP recommends detection before commit and immediate revocation of exposed keys; Gitleaks, TruffleHog, GitHub push protection and Netlify's build scan are the known gates, and TruffleHog confirms whether a found secret is live.
- **Data access.** OWASP A01 says access control is only effective in trusted server-side code and to deny by default except for public resources, which makes the authorization rule MUST. Supabase says to enable RLS on every table in an exposed schema, that the publishable key reaches only what RLS allows, that a secret key bypasses every policy, and that a public bucket exposes every file to anyone with its path; Firebase says open rules let anyone who guesses the project ID steal, modify or delete data, and never to use allow-all rules in production. Those owners' wording makes the database rule MUST, and it covers personal data held in an open table or bucket. The deployed apps show it: CVE-2025-48757 (disputed by the vendor) records unauthenticated read and write of tables in Lovable-generated sites, Palmer's disclosure counted 303 endpoints across 170 projects with inadequate RLS, traced them to policies misaligned between client and backend, and reports sensitive user data read through them, Escape found 175 instances of exposed personal data and names missing RLS among its critical findings, and Wiz reports RLS left off or permissive and authentication done in the browser. Astra found broken access control almost always the most severe failure, and InfoWorld's report of the Tenzai study puts API authorization logic among the most serious. OWASP's cheat sheet adds that security-critical tests are written by hand. OWASP's logging cheat sheet and Android say personal data, tokens and passwords are not logged directly. Those sources say "should" or "usually", so the logging rule is SHOULD; it covers logs only, because personal data stored where anyone can read it is the open-rules defect the database rule blocks.
- **Input and injection.** OWASP prefers parameterized queries and says concatenating untrusted values before preparing defeats them; OpenSSF says to check input format and length. Veracode measured failures against cross-site scripting and log injection in 86% and 88% of relevant cases, and Sabra et al. found path traversal and hard-coded passwords among critical issues. For an app with a model feature, OWASP's LLM Top 10 names model output passed to a shell, `exec` or `eval` as a vulnerability, says to parameterize database operations on it and to treat the model as any other user, defines indirect prompt injection through websites and files, and says to keep the model's privileges minimal; OWASP's Secure Coding with AI cheat sheet treats the issues, pull requests, comments and READMEs an agent processes as untrusted input. The research states both rules at SHOULD. The Tenzai study's report of server-side request forgery in every agent's apps rests on one secondary source that the second check found only partly supports it, so the guideline writes no rule on it.
- **Dependencies.** Spracklen et al. measured at least 5.2% (commercial) and 21.7% (open-source) of packages hallucinated across 576,000 samples, with 205,474 unique invented names, most of them not typos, so a registry's typosquat checks (npm) do not catch them; Socket reports that 43% of hallucinated names recur on every re-run, which makes them predictable to an attacker (slopsquatting). OWASP, its npm cheat sheet and OpenSSF say to confirm a suggested package exists before installing it. OWASP says to pin versions, update through the normal process and fail CI on known vulnerabilities, and OSV-Scanner matches dependencies to them. The author's rules on adding packages are in [adc.guideline.implementing.security.dependency-security](cookbook:b712c766-af1f-4716-b8fb-34bf0bbb13eb).
- **Factoring.** GitClear measured cloned lines rising from 8.3% to 12.3% of changed lines (2020 to 2024), refactoring falling from 25% to under 10%, and block duplication rising every year to 2026; Thoughtworks cites the same trend; Ghosh Paul et al. found 63.34% more code smells in generated code than in reference solutions. GitClear is a vendor, and one study that reported fewer issues in generated code was seen but not fetched, so the rule is SHOULD. The research holds no claim on oversized files, dead code or inconsistent patterns beyond code smells; dead code a change leaves has its home in code-hygiene.
- **Failure paths.** Ren et al. name incomplete exception handling, incorrect handling and abuse of try-catch in generated code; Li et al. found 35.2% of outputs less robust than human code, over 90% of that from missing conditional checks; MITRE CWE-1069 names the empty exception block. No study counted empty catch blocks in generated code, so the rule is SHOULD.
- **Tests.** Banik et al. found 80.2% of 86,156 agent-written test patches with weak or no oracle, and cite suites that mock the module under test so they pass by construction. OWASP's cheat sheet requires review of generated test changes for deleted tests, weakened assertions, new mocks and tests of generated behaviour, warns that a 100% pass rate means nothing when tests assert broken behaviour, and recommends CI rules that flag test deletions and assertion-count drops. Stryker notes that a test with no assertion still raises coverage; GitHub says generated tests still need review, as they may not cover all scenarios; Thoughtworks recommends reinforcing TDD.
- **Configuration.** Django says never deploy with `DEBUG` on and Flask says its debugger executes arbitrary code from the browser and must not run in production; OWASP A05 lists stack traces shown to users, and OpenSSF says errors expose no internal details, so that rule is MUST. A05 also lists unnecessary pages, services, ports and accounts left enabled, which a reviewer flags at SHOULD; a framework's debug mode or debugger is left out of that rule because the MUST above already blocks it. A05 lists missing security headers too. OWASP A01 lists CORS that allows untrusted origins, OWASP's HTML5 cheat sheet says to allow specific domains, and MDN documents that `*` lets any origin read the resource. OWASP API4 says to rate-limit and calls an API vulnerable when any resource limit is missing. No source measured debug modes, CORS or exposed admin endpoints in generated apps at scale; the rate-limit, header and CSRF figures (1 of 15 apps rate-limited, none with headers or CSRF protection) come from a practitioner write-up of the Tenzai study, so those rules rest mainly on OWASP and stand at SHOULD. No source fixes the value of a rate or resource limit, which is the team's.
- **Gaps.** Most measured sources are vendor reports with an interest in their finding; every claim has one publisher; Apiiro's figures rest on news coverage, CVE-2025-48757 on a mirror of the record and Palmer's statement on a third-party mirror; no Apple or Windows guidance on client secrets was fetched; figures for any one model age quickly.

## References

This section is informative; every reference below is informative, and none is normative.

- Pearce et al., *Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions* (2021): https://arxiv.org/abs/2108.09293
- Perry, Srivastava, Kumar and Boneh, *Do Users Write More Insecure Code with AI Assistants?* (2022): https://arxiv.org/abs/2211.03622
- Khoury et al., *How Secure is Code Generated by ChatGPT?* (2023): https://arxiv.org/abs/2304.09655
- Ren et al., exception handling in LLM code generation (2023): https://arxiv.org/abs/2309.15606
- Spracklen et al., package hallucinations by code-generating LLMs (2024): https://arxiv.org/abs/2406.10279
- Li et al., robustness of LLM-generated code (2025): https://arxiv.org/abs/2503.20197
- Sabra, Schmitt and Tyler, quality and security of LLM-generated Java (2025): https://arxiv.org/abs/2508.14727
- Ghosh Paul, Zhu and Bayley, code smells in LLM-generated code (2025): https://arxiv.org/abs/2510.03029
- Banik, Chowdhury and Shamim, test oracles in agent-authored pull requests (2026): https://arxiv.org/abs/2606.18168
- Georgetown CSET, *Cybersecurity Risks of AI-Generated Code* (2024): https://cset.georgetown.edu/publication/cybersecurity-risks-of-ai-generated-code/
- Veracode, 2025 GenAI Code Security Report: https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Escape, vulnerabilities in apps built with vibe coding: https://escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding/
- CVE-2025-48757 (Tenable): https://www.tenable.com/cve/CVE-2025-48757
- Matt Palmer, statement on CVE-2025-48757: https://welcome-b52.pages.dev/posts/2025/05/statement-on-CVE-2025-48757
- GitGuardian, *The State of Secrets Sprawl 2026*: https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/
- GitClear, AI code quality research 2025: https://www.gitclear.com/ai_assistant_code_quality_2025_research
- GitClear, write-only mode research 2026: https://www.gitclear.com/write_only_mode_ai_research
- InfoWorld, report of the Tenzai study: https://www.infoworld.com/article/4116937/output-from-vibe-coding-tools-prone-to-critical-security-flaws-study-finds-2.html
- DEV Community, write-up of the Tenzai study: https://dev.to/hari_prakash_b0a882ec9225/vibe-coding-security-69-vulnerabilities-found-in-ai-generated-apps-is-yours-safe-5hcn
- SiliconANGLE, report of Apiiro's research: https://siliconangle.com/2025/09/04/apiiro-report-finds-ai-code-assistants-increase-developer-speed-heighten-security-risk/
- Astra, vibe coding security risks study: https://www.getastra.com/reports/vibe-coding-security-risks-study
- Wiz Research, common security risks in vibe-coded apps: https://www.wiz.io/blog/common-security-risks-in-vibe-coded-apps
- OpenSSF, Security-Focused Guide for AI Code Assistant Instructions: https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions
- OWASP cheat sheets: [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html), [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [Error Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html), [HTML5 Security](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html), [NPM Security](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html)
- OWASP Top 10:2021: [A01 Broken Access Control](https://top10.owasp.org/2021/A01_2021-Broken_Access_Control/index.html), [A05 Security Misconfiguration](https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/index.html)
- OWASP API Security Top 10 2023, [API4 Unrestricted Resource Consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption)
- OWASP Top 10 for LLM Applications 2025: [LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), [LLM05 Improper Output Handling](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/), [LLM09 Misinformation](https://genai.owasp.org/llmrisk/llm092025-misinformation/)
- MITRE CWE: [CWE-798 Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798.html), [CWE-1069 Empty Exception Block](https://cwe.mitre.org/data/definitions/1069.html)
- Supabase: [Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security), [API keys](https://supabase.com/docs/guides/api/api-keys), [Storage access control](https://supabase.com/docs/guides/storage/security/access-control)
- Firebase: [Insecure rules](https://firebase.google.com/docs/rules/insecure-rules), [Cloud Firestore security rules](https://firebase.google.com/docs/firestore/security/get-started)
- [Next.js: Environment variables](https://nextjs.org/docs/app/guides/environment-variables); [Vite: Env variables and modes](https://vite.dev/guide/env-and-mode)
- [Vercel: Sensitive environment variables](https://vercel.com/docs/environment-variables/sensitive-environment-variables); [Netlify: Secrets controller](https://docs.netlify.com/build/environment-variables/secrets-controller/)
- [Android: Security tips](https://developer.android.com/privacy-and-security/security-tips); [Secrets Gradle Plugin](https://github.com/google/secrets-gradle-plugin)
- [Django: Settings](https://docs.djangoproject.com/en/stable/ref/settings/); [Flask: Debugging](https://flask.palletsprojects.com/en/stable/debugging/)
- [MDN: Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin)
- [npm: Threats and mitigations](https://docs.npmjs.com/threats-and-mitigations); [Socket: Slopsquatting](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks)
- Tools: [Gitleaks](https://github.com/gitleaks/gitleaks), [TruffleHog](https://github.com/trufflesecurity/trufflehog), [GitHub push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection), [OSV-Scanner](https://google.github.io/osv-scanner/), [jscpd](https://github.com/kucherenko/jscpd), [CodeQL](https://codeql.github.com/docs/codeql-overview/about-codeql/), [Stryker](https://stryker-mutator.io/docs/)
- GitHub Copilot: [code completion responsible use](https://docs.github.com/en/copilot/responsible-use/copilot-code-completion), [cloud agent responsible use](https://docs.github.com/en/copilot/responsible-use/copilot-cloud-agent); Anthropic, security documentation for its coding agent (listed in the front-matter references)
- Simon Willison, *Not all AI-assisted programming is vibe coding* (2025): https://simonwillison.net/2025/Mar/19/vibe-coding/
- Addy Osmani, *The 70% problem* (2024): https://addyo.substack.com/p/the-70-problem-hard-truths-about
- Birgitta Böckeler, *To vibe or not to vibe* (2025): https://www.martinfowler.com/articles/exploring-gen-ai/to-vibe-or-not-vibe.html
- Thoughtworks Technology Radar, *Complacency with AI-generated code*: https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-12-13 | Mike Fullerton | Initial creation from research |

# Research: vibe-code-antipatterns

Researched 2026-12-13 against base commit `96dfae3dbda4c89410e37a979a4247c231460507`. The topic is new and has
no rules to check, so every verdict in `research.json` is `new`. Each finding below names its claim id; the
scores, independence and citations are in `research.json`. The strength given for each rule is the strength
its sources support.

## Best practices

**What a reviewer checks first, and what blocks.** Across the standards bodies, the model vendors and the
practitioners, the first practice is the same: AI-generated code is reviewed and tested before it merges, and
the person who accepts it answers for it.

- **review-ai-code-before-merge** (SHOULD, with the OWASP cheat sheet stating it as a requirement). OWASP's
  Secure Coding with AI Cheat Sheet requires explicit developer approval before AI-generated code merges
  (owasp-ai-cs-approval-before-merge) and a review of every file in an agent's pull request
  (owasp-ai-cs-review-every-file). OpenSSF holds the developer responsible for harm from code they accept
  (openssf-developer-responsible) and says to evaluate it as you would a colleague's code
  (openssf-evaluate-like-colleague). The vendors agree: GitHub (copilot-review-test,
  copilot-agent-review-before-merge), Anthropic (claude-code-user-responsible), and OWASP's LLM Top 10
  (owasp-llm09-human-oversight). The reason this is not optional: in a controlled study, assistant users wrote
  less secure code (perry-assistant-users-less-secure) *and* were more confident it was secure
  (perry-assistant-users-overconfident).
- **do-not-accept-working-code-as-secure** (SHOULD). Functional success does not predict security: no
  correlation between a model's pass rate and its code's quality and security (sabra-no-correlation-functional-quality);
  models are improving at correctness, not at security (veracode-security-not-improving); the vendor's own
  documentation says correct-looking suggestions may not be secure (copilot-may-not-be-secure).
- **Blocking defects.** The sources treat as blocking the defects that expose data or credentials to anyone on
  the internet: secrets in client code or the repository, access control missing or enforced only in the
  client, database rules left open, and injection sinks. These are the families with platform-owner "never"
  statements (see Platform guidelines) and with measured exposure in deployed vibe-coded apps (see Known
  solutions). Maintainability findings (duplication, weak tests, swallowed errors) are treated as
  should-fix, not blocking: no source treats them as release-blocking on their own.

**Secrets.** OpenSSF says AI output must never include API keys, passwords or secrets
(openssf-no-secrets). This supports **flag-committed-secrets** and **flag-secrets-in-client-code** (see
Platform guidelines for the owners' MUST-level wording).

**Dependencies.** Both OpenSSF and OWASP tell the developer to confirm a suggested package exists before
installing it (openssf-no-hallucinated-deps, owasp-ai-cs-verify-package), supporting
**verify-every-dependency-exists** (SHOULD). OWASP adds that CI should fail on known-vulnerable dependencies
(owasp-ai-cs-dependency-audit) and that versions should be pinned and updated through the normal process
(owasp-ai-cs-pin), supporting **audit-and-pin-dependencies** (SHOULD).

**Injection.** OpenSSF says input should be checked for expected format and length and database access should
use parameterized queries (openssf-validate-input), part of
**require-parameterized-queries-and-validated-input**.

**Error handling.** OpenSSF says errors must not expose internal details or secrets
(openssf-no-internal-details-errors), part of **flag-debug-mode-and-verbose-errors**.

**Tests.** OWASP's cheat sheet requires human review of AI-generated test changes, looking for deleted tests,
weakened assertions, new mocks that replace the dependency under test, and tests that assert generated rather
than correct behaviour (owasp-ai-cs-new-mocks); it warns that 100% passing means nothing if the tests assert
broken behaviour (owasp-ai-cs-pass-rate); and it recommends CI rules that flag test deletions or
assertion-count drops in agent PRs (owasp-ai-cs-flag-test-deletions). Together these support
**flag-tests-that-assert-nothing** (SHOULD). OWASP also says security-critical tests for authentication,
authorization, input validation and cryptography are written by hand (owasp-ai-cs-manual-security-tests),
cited under **enforce-authorization-server-side**.

**Prompt injection.** OWASP says repository content an agent reads is untrusted input
(owasp-ai-cs-untrusted-repo-content), part of **treat-llm-output-as-untrusted-input**.

## Known solutions

### The measured studies, compared

The studies measure different things, on different models and tasks, and their rates are not comparable.
A reviewer weighs each by its design: a figure from CWE-seeded prompts is an upper bound for that design; a
scan of deployed apps measures exposure, not rate per line of code; a vendor report carries the vendor's
interest; secondary coverage of a study is weaker than the study.

| Study (claim) | What was measured | Sample and models | Date | Main finding |
|---|---|---|---|---|
| Pearce et al. (pearce-copilot-40-percent-vulnerable) | Vulnerable completions in CWE-seeded scenarios | 89 scenarios, 1,689 programs, GitHub Copilot | 2021 | about 40% vulnerable |
| Perry et al. (perry-assistant-users-less-secure, perry-assistant-users-overconfident) | Security of code written by users with vs without an assistant | Controlled user study | 2022 | less secure, more confident |
| Khoury et al. (khoury-chatgpt-not-robust) | Security of generated programs | ChatGPT, small program set | 2023 | often not robust to attacks |
| Fu et al. (fu-copilot-github-snippets-weaknesses) | Weaknesses in Copilot code found in GitHub projects | 733 snippets | 2023 | 29.5% Python, 24.2% JavaScript; 43 CWEs incl. CWE-79 |
| Spracklen et al. (spracklen-package-hallucination-rates, spracklen-unique-hallucinated-names) | Nonexistent packages in generated code | 576,000 samples, 16 LLMs | 2024 | ≥5.2% commercial, 21.7% open-source; 205,474 unique names |
| CSET (cset-half-snippets-bugs) | Exploitable bugs in generated snippets | 5 LLMs, same prompts | 2024 | almost half contain bugs |
| Veracode (veracode-45-percent-owasp, veracode-xss-log-injection, veracode-security-not-improving) | Insecure choices on curated tasks | 80 tasks, 100+ LLMs | 2025 | 45% OWASP Top 10 flaws; XSS 86%, log injection 88%; no improvement with newer models |
| Sabra et al. (sabra-no-correlation-functional-quality, sabra-hardcoded-passwords-path-traversal) | SonarQube defects in generated Java | 4,442 assignments, 5 LLMs | 2025 | pass rate does not predict quality/security; hard-coded passwords, path traversal |
| Li et al. (li-robustness-less-robust, li-robustness-missing-checks) | Robustness vs human code | CoderEval, 4 code LLMs | 2025 | 35.2% less robust; >90% from missing conditional checks |
| Ghosh Paul et al. (ghosh-paul-smells) | Code smells vs reference solutions | Gemini Pro, ChatGPT, Codex, Falcon | 2025 | more smells (avg +63.34%) |
| GitClear (gitclear-2025-cloned-lines, gitclear-2025-refactoring-decline, gitclear-2026-block-duplication) | Clone and refactoring share of changed lines | 211M lines 2020–24; 623M changes 2023–26 | 2025, 2026 | cloned lines 8.3%→12.3%; refactoring 25%→<10%; block duplication up every year |
| Escape (escape-vibe-apps-scan, escape-secrets-and-pii, escape-service-keys-in-bundles, escape-missing-rls) | Exposure in deployed vibe-coded apps | 5,600+ apps on Lovable, Base44, Create.xyz and others | 2025 | 2,000+ vulnerabilities, 400+ secrets, 175 PII exposures; service keys in bundles; missing RLS |
| Palmer / CVE-2025-48757 (palmer-lovable-rls-endpoints, palmer-client-backend-misaligned, palmer-sensitive-user-data, cve-2025-48757-lovable-rls) | Open database rules in generated sites | 170 Lovable projects, 303 endpoints | 2025 | unauthenticated read/write of tables |
| GitGuardian (gitguardian-2026-claude-code-commits, gitguardian-2025-public-repo-baseline) | Secret-leak rate in commits | Public GitHub commits, 2025 | 2026 | 3.2% for Claude Code-assisted commits vs 1.5% baseline |
| Apiiro via SiliconANGLE (apiiro-tenfold-findings, apiiro-cloud-credentials, apiiro-design-flaws) | Security findings among assistant users | 7,000+ developers, 62,000 repos | 2025 | tenfold findings; more cloud credentials; more design-level flaws |
| Tenzai via SecurityWeek, InfoWorld, DEV (tenzai-no-sqli-xss, tenzai-ssrf-all-agents, tenzai-improper-authorization, tenzai-authz-most-serious, tenzai-security-controls-failed, tenzai-no-security-headers, tenzai-no-csrf, tenzai-rate-limiting-1-of-15) | Vulnerabilities in agent-built apps | 15 apps from Cursor, Claude Code, Codex, Replit, Devin | 2025 | no exploitable SQLi/XSS; SSRF in all five agents; authorization the most serious; no security headers, no CSRF, 1 of 15 with rate limiting |
| Astra (astra-137-findings, astra-broken-access-control-most-severe) | Vulnerabilities in builder-made apps | 4 apps, one prompt | 2026 | 137 findings; broken access control the most severe |
| Banik et al. (banik-weak-oracles, banik-mock-module-under-test) | Oracle strength of agent-written tests | 86,156 test patches, 5 agents | 2026 | 80.2% weak or no oracle; mocks of the module under test |
| Ren et al. (ren-exception-handling-challenges) | Exception-handling defects | LLM code generation | 2023 | incomplete, incorrect handling, abuse of try-catch |

What the comparison shows: the classic injection classes appear in prompt-level studies (Pearce, Fu, Veracode)
but were absent from Tenzai's framework-based agent apps (tenzai-no-sqli-xss), while the failures that
survive into deployed apps are missing controls: authorization, database rules, secrets in bundles, rate
limits, headers, SSRF. That supports **do-not-accept-working-code-as-secure**,
**enforce-authorization-server-side**, **flag-open-database-access-rules**, **flag-secrets-in-client-code**,
**flag-committed-secrets**, and the families the research adds:

- **flag-ssrf-in-server-side-fetches** (new family, SHOULD; one secondary-source claim): every agent in the
  Tenzai study introduced SSRF (tenzai-ssrf-all-agents).
- **flag-missing-security-headers-and-csrf** (new family, SHOULD): none of 15 apps set security headers or
  CSRF protection (tenzai-no-security-headers, tenzai-no-csrf), weak evidence alone, carried by OWASP A05 for
  headers (owasp-a05-security-headers) and OWASP's CSRF Prevention Cheat Sheet for CSRF
  (owasp-csrf-tokens-state-changing).

Prevalence weighting for a reviewer: none of the figures sets a threshold; together they say the defect
families are common enough that every AI-generated change is checked for them.

### Scanners and checkers, by family

- **Secrets** (**scan-for-secrets-before-merge**, SHOULD): Gitleaks finds passwords, API keys and tokens in
  repos and files (gitleaks-detects-secrets) and runs as a pre-commit hook or GitHub Action
  (gitleaks-pre-commit-ci). TruffleHog also checks whether a found secret is live
  (trufflehog-verifies-live), which also serves **revoke-exposed-secrets**. GitHub push protection blocks
  pushes containing secrets (github-push-protection). Netlify fails a build whose output contains a secret
  (netlify-secret-scanning-fails-build). Pattern scanners find candidates, verifiers confirm them, and
  push or build gates stop them.
- **Injection and general security** (**run-static-analysis-on-generated-code**, SHOULD): CodeQL's variant
  analysis finds code that resembles a known vulnerability (codeql-variant-analysis); Sabra et al. found
  static analysis a valuable check on generated code (sabra-static-analysis); GitHub's agent runs CodeQL,
  secret scanning and dependency analysis on its own output (copilot-agent-scans); Claude Code offers a
  branch-wide /security-review (claude-code-security-review).
- **Dependencies**: OSV-Scanner matches dependencies to known vulnerabilities
  (osv-scanner-finds-vulnerable-deps), supporting **audit-and-pin-dependencies**. Hallucinated names are a
  separate check: 43% of hallucinated names recur on every re-run of the prompt (socket-43-percent-repeat),
  which is why attackers can pre-register them; that supports **verify-every-dependency-exists**.
- **Factoring**: jscpd detects copy/paste across 220+ languages (jscpd-copy-paste-detector), supporting
  **flag-duplication-and-unrefactored-growth** (SHOULD).
- **Tests**: mutation testing (Stryker) inserts bugs and runs the tests against them
  (stryker-mutation); coverage alone rewards a test with no assertion
  (stryker-test-without-assertion). Supports **flag-tests-that-assert-nothing**.
- **Error handling**: no scanner page was fetched; CWE-1069 names the empty catch block (see Platform
  guidelines). The measured evidence is Ren et al. (ren-exception-handling-challenges) and Li et al.
  (li-robustness-less-robust, li-robustness-missing-checks), supporting
  **flag-swallowed-errors-and-missing-failure-paths** (SHOULD).

## Platform guidelines

**Web application standards (OWASP, MITRE).**

- Access control: OWASP A01 says access control is only effective in trusted server-side code
  (owasp-a01-server-side) and to deny by default except for public resources (owasp-a01-deny-by-default).
  Supports **enforce-authorization-server-side** (MUST-level in the standard's wording, a safety duty).
- CORS: A01 lists CORS that allows untrusted origins (owasp-a01-cors); OWASP's HTML5 cheat sheet says to
  allow specific domains, not `*` or a reflected Origin (owasp-html5-cors-specific-domains); MDN documents
  that `*` lets any origin read the resource (mdn-acao-wildcard). Supports **flag-permissive-cors** (SHOULD).
- Misconfiguration: A05 lists stack traces shown to users (owasp-a05-stack-traces), unnecessary features,
  pages and accounts left enabled (owasp-a05-unnecessary-features), and missing security headers
  (owasp-a05-security-headers). OWASP's error-handling cheat sheet says to return a generic response and log
  details server-side (owasp-error-handling-generic). Supports **flag-debug-mode-and-verbose-errors** and
  **flag-missing-security-headers-and-csrf**.
- CSRF: OWASP's Cross-Site Request Forgery Prevention Cheat Sheet says to use a framework's built-in CSRF
  protection and, where there is none, to add CSRF tokens to all state-changing requests and validate them on
  the backend (owasp-csrf-tokens-state-changing). Supports the CSRF half of
  **flag-missing-security-headers-and-csrf** (SHOULD).
- Rate limiting: OWASP API4:2023 says to limit how often a client can call the API (owasp-api4-rate-limiting)
  and calls an API vulnerable when any resource limit is missing (owasp-api4-limits-missing). Supports
  **require-rate-limiting** (SHOULD). The value of any limit is the team's to set; no source fixes one.
- Injection: OWASP prefers parameterized queries (owasp-sqli-parameterized) and says concatenating untrusted
  values before preparing defeats them (owasp-sqli-concatenation), the code sign a reviewer looks for.
- Secrets: OWASP notes secrets hardcoded in source (owasp-secrets-hardcoded), recommends detection before
  commit (owasp-secrets-pre-commit), and says exposed keys are revoked immediately (owasp-secrets-revoke);
  supports **revoke-exposed-secrets** (SHOULD; the cheat sheet's rotation wording is "must"). MITRE CWE-798
  names hard-coded credentials (cwe-798-hardcoded-credentials).
- Error handling: MITRE CWE-1069 names the empty exception block (cwe-1069-empty-catch).
- Personal data: OWASP's logging cheat sheet says sensitive personal data, tokens and passwords should
  usually not be logged directly (owasp-logging-pii). Supports
  **flag-personal-data-in-logs-and-exposed-stores** (SHOULD).

**LLM applications (OWASP Top 10 for LLM Applications 2025).** Models suggest insecure or nonexistent
libraries (owasp-llm09-nonexistent-libraries), so **verify-every-dependency-exists**. An app that ships an LLM
feature must not pass model output to a shell, exec or eval (owasp-llm05-exec), must parameterize database
operations on it (owasp-llm05-parameterize), and treats the model as any other untrusted user
(owasp-llm05-zero-trust); indirect prompt injection arrives through websites and files (owasp-llm01-indirect)
and the model's privileges are kept to the minimum (owasp-llm01-least-privilege). Supports
**treat-llm-output-as-untrusted-input** (new family, SHOULD).

**Databases and backends.**

- Supabase: enable RLS on every table in an exposed schema (supabase-rls-every-table); the publishable key is
  public and reaches only what RLS allows (supabase-publishable-key-rls); a secret key bypasses every RLS
  policy (supabase-secret-bypasses-rls) and is never put in a browser, shipped app or source control
  (supabase-secret-key-never-browser); a public bucket exposes every file to anyone with its path
  (supabase-public-bucket).
- Firebase: open rules let anyone who guesses the project ID steal, modify or delete data
  (firebase-open-rules); never use allow-all rules in production (firestore-never-allow-all).
- These support **flag-open-database-access-rules** (MUST-level wording from both owners, a safety duty)
  and **flag-secrets-in-client-code**.

**Front-end frameworks and hosting.**

- Next.js inlines every `NEXT_PUBLIC_` variable into the browser bundle (nextjs-public-inlined) and says `.env`
  files should almost never be committed (nextjs-env-gitignore). Vite exposes every `VITE_` variable in client
  source (vite-prefix-exposed). A reviewer treats any secret behind those prefixes as published.
- Vercel says passwords, API keys and tokens go in write-only Secret variables (vercel-secret-type). Netlify
  scans build output for secrets and fails the build (netlify-secret-scanning-fails-build), and warns that
  code can easily inject secrets into client code (netlify-secrets-in-client-code).

**Mobile (Android).** Never commit API keys (android-never-commit-keys); keys compiled into an app can be
recovered by decompiling it (android-decompile, secrets-gradle-decompile); do not log PII and limit logging in
production (android-logs-pii). No Apple or Windows owner guidance was fetched (see limitations).

**Runtimes.** Django: never deploy with `DEBUG` on (django-debug). Flask: the debugger executes arbitrary
Python from the browser and is never run in production (flask-debugger). Supports
**flag-debug-mode-and-verbose-errors** (MUST-level wording from both owners).

**Package registries.** npm names typosquatting as a threat and blocks some lookalike publications
(npm-typosquat); OWASP's npm cheat sheet says to confirm any AI-suggested package exists before installing it
(owasp-npm-confirm-ai-package-exists). Most hallucinated names are not typos, so the registry's typosquat
checks do not cover them (spracklen-unique-hallucinated-names).

**Model and agent vendors.** GitHub: always review and test generated code (copilot-review-test); it may not
be secure (copilot-may-not-be-secure); generated tests still need review (copilot-generated-tests-reviewed);
the agent scans its own output with CodeQL, secret scanning and dependency analysis (copilot-agent-scans) and
its output is reviewed before merge (copilot-agent-review-before-merge). Anthropic: the user reviews proposed
code before approval (claude-code-user-responsible); /security-review runs a security pass over the branch
(claude-code-security-review).

## The expert's view

**What to do.**

- Distinguish vibe coding from AI-assisted development. Karpathy's definition, as Willison quotes it, is
  forgetting the code exists (willison-forget-code-exists); Willison says code you reviewed, tested and can
  explain is software development (willison-reviewed-not-vibe). Osmani: review every line
  (osmani-review-every-line). Supports **review-ai-code-before-merge**.
- Scale review to risk. Böckeler weighs probability, impact and detectability
  (bockeler-three-factors): no review is fine for low-risk, easily detected work
  (bockeler-low-risk-no-review), and high review where errors are likely, damaging and hard to see
  (bockeler-high-review). Thoughtworks adds that agents produce larger change sets that are harder to review
  (thoughtworks-larger-change-sets). Supports **scale-review-depth-to-risk** (SHOULD). A reviewer applies it
  to the app as shipped: anything public, holding user data or credentials sits at the high end.
- Reinforce TDD and static analysis (thoughtworks-tdd-static-analysis), supporting
  **run-static-analysis-on-generated-code** and **flag-tests-that-assert-nothing**.
- Vet every dependency before adding it (socket-vet-dependencies); the attack has a name, slopsquatting
  (socket-slopsquatting-coined).

**What people get wrong.**

- Trusting the browser: vibe-coded apps put authentication in client JavaScript
  (wiz-browser-not-trusted) and ship keys in client bundles (wiz-keys-in-client-js); RLS is left off or
  permissive (wiz-permissive-rls). These match the measured findings (escape-service-keys-in-bundles,
  escape-missing-rls, palmer-lovable-rls-endpoints).
- Trusting code that runs: less experienced developers miss security and performance issues they cannot see
  (osmani-miss-security), matching the measured overconfidence (perry-assistant-users-overconfident).
- Letting duplication pile up: duplicate code and churn rise while refactoring falls
  (thoughtworks-duplication-churn, from the GitClear data).
- Exposing password-shaped values and private data (willison-password-shaped, willison-private-data).

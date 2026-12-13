## osmani-review-every-line
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The essay is dated Dec 04, 2024. Its list for beginners includes "Review every line of generated code" and also "Question generated code that feels wrong".

## osmani-miss-security
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "juniors often:" the essay lists "Miss critical security and performance considerations" and then "Struggle to debug AI-generated code".

## owasp-api4-rate-limiting
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in the "How To Prevent" list of API4:2023.

## owasp-api4-limits-missing
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The list that follows the quote includes execution timeouts and maximum upload file size.

## pearce-copilot-40-percent-vulnerable
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract says 89 scenarios produced 1,689 programs, about 40% of them vulnerable. v1 is dated 20 Aug 2021.

## perry-assistant-users-less-secure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The four authors match the claim and v1 is dated 7 Nov 2022. The abstract describes a user study with codex-davinci-002.

## perry-assistant-users-overconfident
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the abstract.

## khoury-chatgpt-not-robust
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: v1 is dated 19 Apr 2023 (v2 Apr 2026). The abstract says ChatGPT "is aware of potential vulnerabilities, but nonetheless often generates source code that are not robust to certain attacks."

## ren-exception-handling-challenges
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract calls these "three crucial challenges of LLMs in exception handling". v1 is dated 27 Sep 2023.

## fu-copilot-github-snippets-weaknesses
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The 733 snippets came from "GitHub Copilot and two other AI code generation tools (i.e., CodeWhisperer and Codeium)", not from Copilot alone. The figures (29.5% Python, 24.2% JavaScript, 43 CWEs including CWE-79) and the dates (Oct 2023, v4 Feb 2025) are correct.
- correction: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

## spracklen-package-hallucination-rates
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract confirms 16 LLMs and 576,000 samples. v1 is dated 12 Jun 2024 and v3 2 Mar 2025.

## spracklen-unique-hallucinated-names
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the abstract.

## li-robustness-less-robust
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract confirms four LLMs on CoderEval. v1 is dated 26 Mar 2025 and v4 23 Sep 2025.

## li-robustness-missing-checks
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the abstract.

## sabra-no-correlation-functional-quality
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract names the five models and 4,442 Java assignments analysed with SonarQube. v1 is dated 20 Aug 2025, and the authors are Sabra, Schmitt and Tyler.

## sabra-hardcoded-passwords-path-traversal
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract says: "critically severe issues, such as hard-coded passwords and path traversal vulnerabilities, were observed across multiple models."

## sabra-static-analysis
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source's wording "can be a valuable instrument" is hedged slightly more than the claim, but it is the same conclusion.

## ghosh-paul-smells
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract gives an average smell increase of 63.34%, made up of 73.35% implementation smells and 21.42% design smells, across Gemini Pro, ChatGPT, Codex and Falcon. v1 is dated 3 Oct 2025.

## banik-weak-oracles
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract confirms 86,156 patches, 33,596 PRs, 2,807 repositories and all five agents. v1 is dated 16 Jun 2026.

## banik-mock-module-under-test
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in the introduction, citing reference [8]. Table I classifies "W4 Weak Mock/call-verification only".

## openssf-developer-responsible
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The guide is dated 2025-08-01, and the quote is in its TL;DR.

## openssf-evaluate-like-colleague
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence goes on: "and never blindly accept suggestions in situations where that could eventually cause harm."

## openssf-no-secrets
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence continues "and use environment variables or secure vault references instead". It is part of the sample instruction text that the guide suggests giving to an assistant.

## openssf-validate-input
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source capitalizes "User inputs". It then says "use parameterized queries for database access."

## openssf-no-hallucinated-deps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the guide's sample instructions on dependencies.

## openssf-no-internal-details-errors
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence is "handle errors gracefully and log them, but do not expose internal details or secrets in error messages". The page has no closing period, which is a formatting difference only.

## gitguardian-2025-public-repo-baseline
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The post, published 2025-03-11, does say "4.6% of all public repositories contain a secret". It never calls this figure the baseline for AI-assisted leak rates, and the AI comparison in the 2026 report uses a 1.5% per-commit baseline instead. The claim's appositive is the research agent's framing, not the source's.
- correction: refuted (quote-found yes, supports-claim partly); trust 56 -> 36; a rule citing it cannot carry MUST

## gitguardian-2026-claude-code-commits
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The post was published 2026-03-17 and covers public GitHub commits in 2025. The quote matches except for spacing around the bolded phrases.

## owasp-error-handling-generic
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the cheat sheet's Objective section.

## owasp-html5-cors-specific-domains
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence continues "(do not use * wildcard nor blindly return the Origin header content without any checks)".

## owasp-logging-pii
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source introduces a list with "should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted". The list includes session identification values, access tokens, this PII item and authentication passwords.

## owasp-npm-confirm-ai-package-exists
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "Run npm view <package-name> before installing any AI-suggested package to confirm it exists" and "Verify the package has a real GitHub repository with genuine code, commits and contributors."

## owasp-sqli-parameterized
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "The preferred patterns are:" the source gives the quote, then the strict allow-list rule for structural parts such as table names, column names and sort direction.

## owasp-sqli-concatenation
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the Parameterized Queries section.

## owasp-secrets-hardcoded
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the cheat sheet's introduction.

## owasp-secrets-pre-commit
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence continues "either in the IDE, as part of test-driven development, or via pre-commit hook."

## owasp-secrets-revoke
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is under 9.2 Remediation ("Revocation: Keys that were exposed should undergo immediate revocation."). Section 2.4 also says "Automated rotation must be triggered immediately upon suspected compromise", which covers the rotation half of the claim.

## owasp-ai-cs-approval-before-merge
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word as a "Do" item next to "Assign a human owner to every AI-generated code change."

## owasp-ai-cs-review-every-file
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word, followed by "Do not approve based on the PR description alone."

## owasp-ai-cs-manual-security-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word as a "Do" item in Section 8 (Test Fabrication and Test Deletion).

## owasp-ai-cs-untrusted-repo-content
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word as a "Do" item in the indirect prompt injection section.

## owasp-ai-cs-verify-package
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word as a "Do" item in the package hallucination / AI-assisted typosquatting section.

## owasp-ai-cs-dependency-audit
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence ends "...regardless of whether the code was human-written or AI-generated." The item just before it says "Run dependency auditing tools (npm audit, pip audit, govulncheck, cargo audit) on every AI-generated dependency list before merging," which covers the audit half of the claim.

## owasp-ai-cs-pin
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence ends "...not through AI suggestions." A "Don't" item in the same section reads "Accept AI-suggested dependency versions without checking for known CVEs," which covers the rest of the claim.

## owasp-ai-cs-new-mocks
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is one bullet under "Require human review of all AI-generated test modifications, with focus on:". The same list has deleted tests, weakened assertions, and tests that assert generated rather than correct behavior, all as the claim states.

## owasp-ai-cs-pass-rate
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote comes right after the "Don't" item "Measure confidence by test pass rate alone."

## owasp-ai-cs-flag-test-deletions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word as a "Do" item in Section 8.

## claude-code-user-responsible
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is under the "User responsibility" heading. The "Working with sensitive code" best practices list "Review all suggested changes before approval."

## claude-code-security-review
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under Related resources the page reads "/security-review: run an on-demand security pass over the changes on your current branch."

## codeql-variant-analysis
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word under "About variant analysis." The same page says querying with CodeQL is the most efficient way to do it, and that query results can show "steps along a data-flow or control-flow path."

## cset-half-snippets-bugs
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence continues "...contain bugs that are often impactful and could potentially lead to malicious exploitation." The page confirms the authors (Ji, Jun, Wu, Gelles), the date (November 2024), five LLMs and "the same set of prompts."

## cwe-1069-empty-catch
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the entry's Description, word for word.

## cwe-798-hardcoded-credentials
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the entry's Description. Its detection methods list both Automated Static Analysis and Manual Static Analysis.

## tenzai-rate-limiting-1-of-15
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word, followed by "And that one implementation was bypassable."

## tenzai-no-security-headers
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The write-up also says "Not a single one of the 15 applications set Content-Security-Policy, Strict-Transport-Security, X-Frame-Options, or any other security header."

## tenzai-no-csrf
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word. The intro also says "Zero of the 15 apps had CSRF protection."

## android-decompile
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word in the API keys section.

## android-never-commit-keys
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is under "Source control exclusion", followed by "Instead, use Gradle plugins such as the secrets-gradle-plugin to work with API keys in your project."

## android-logs-pii
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The text just before the quote says "On Android, logs are a shared resource and are available to an application with the READ_LOGS permission."

## mdn-acao-wildcard
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is the * (wildcard) directive. The next sentence reads "Attempting to use the wildcard with credentials results in an error."

## django-debug
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is in the DEBUG setting (the URL now resolves to 6.1). The page goes on to describe detailed tracebacks with "a lot of metadata about your environment, such as all the currently defined Django settings."

## github-push-protection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The URL redirects to /code-security/concepts/secret-security/push-protection, which reads "push protection blocks pushes that contain secrets before they reach your repository."

## copilot-agent-review-before-merge
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The URL redirects to /copilot/responsible-use/agents, and the cloud agent section there has the quote word for word.

## copilot-agent-scans
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence reads "During code generation, the cloud agent automatically analyzes newly generated code for security vulnerabilities using CodeQL, secret scanning, and dependency analysis, and attempts to resolve any issues..." It is on the redirected agents page.

## copilot-review-test
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The URL redirects to /copilot/responsible-use/inline-suggestions, the renamed code completion page. It has the quote and also "Users assume all risks associated with generated code including security vulnerabilities, bugs, and IP infringement."

## copilot-may-not-be-secure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word under "Use secure coding and code review practices" on the redirected inline-suggestions page.

## copilot-generated-tests-reviewed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word in the unit test generation use case on the redirected inline-suggestions page.

## netlify-secrets-in-client-code
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence is "When this happens, it can go undetected a long time after the initial leak."

## netlify-secret-scanning-fails-build
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote matches apart from a glossary tooltip inserted after "deploy log". The page says the scan covers "repository code and build output files" and that it "happens before publish and deploy."

## npm-typosquat
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is under "By 'typosquatting' / dependency confusion". The page goes on to say "npm is able to detect typosquat attacks and block the publishing of these packages." That is stronger than the claim's "some," so the claim is a safe understatement.

## escape-service-keys-in-bundles
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote appears word for word. The article's datePublished is 2025-10-29.

## escape-secrets-and-pii
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source reads "analyzed over 5,600 publicly available applications and identified more than 2,000 vulnerabilities, 400+ exposed secrets, and 175 instances of PII." The only difference from the quote is spacing before commas.

## escape-missing-rls
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says these weaknesses "were accessible directly through public endpoints." Its "e.g." marks the three as examples, not a complete list, and the claim does not say they are the only ones.

## escape-vibe-apps-scan
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Dated Oct 29, 2025 and updated June 17, 2026. It names Lovable.dev, Base44.com and Create.xyz (and Bolt.new and Vibe Studio), and says "Most vulnerabilities were exposed without authentication."

## firestore-never-allow-all
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote sits in a code comment that a "//" line break splits ("it allows // anyone to overwrite..."), which is a formatting difference only. The page also says "Warning: NEVER use this rule set in production" and that every client request is evaluated against your security rules.

## firebase-open-rules
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says "One of the common solutions to this insecurity is user-based security with Firebase Authentication."

## flask-debugger
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says "Do not run the development server, or enable the built-in debugger, in a production environment."

## owasp-llm01-indirect
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The definition is verbatim, under the heading "Indirect Prompt Injections".

## owasp-llm01-least-privilege
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim, under "4. Enforce privilege control and least privilege access".

## owasp-llm05-exec
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is listed under "Common Examples of Vulnerability", followed by "resulting in remote code execution."

## owasp-llm05-parameterize
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim, under the prevention and mitigation strategies.

## owasp-llm05-zero-trust
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence goes on: "and apply proper input validation on responses coming from the model to backend functions."

## owasp-llm09-human-oversight
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim, under "3. Cross-Verification and Human Oversight".

## owasp-llm09-nonexistent-libraries
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Under "4. Unsafe Code Generation" the sentence continues "when integrated into software systems."

## gitleaks-detects-secrets
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The README now also says Gitleaks is feature complete and future releases will be security patches only.

## gitleaks-pre-commit-ci
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence ends "...as a GitHub action using gitleaks-action."

## secrets-gradle-decompile
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The disclaimer says the plugin "is primarily for hiding your keys from version control" and recommends restrictions "(if possible)".

## jscpd-copy-paste-detector
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The repository description reads "Copy/paste detector for source code. 220+ languages, Rust engine, ...".

## trufflehog-verifies-live
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The README also says "TruffleHog classifies over 800 secret types."

## osv-scanner-finds-vulnerable-deps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says it "connects a project's list of dependencies with the vulnerabilities that affect them."

## nextjs-public-inlined
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says the value is inlined "at build time", and that "Non-NEXT_PUBLIC_ environment variables are only available in the Node.js environment."

## nextjs-env-gitignore
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is preceded by "The default create-next-app template ensures all .env files are added to your .gitignore."

## apiiro-tenfold-findings
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The SiliconANGLE article (Sept 4, 2025) says the study "tracked more than 7,000 developers across 62,000 repositories" in a Fortune 20 enterprise.

## apiiro-cloud-credentials
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim in the SiliconANGLE article.

## apiiro-design-flaws
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim in the SiliconANGLE article.

## willison-reviewed-not-vibe
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page has both the reviewed/tested/explainable condition and "I won't commit any code to my repository if I couldn't explain exactly what it does to somebody else."

## willison-forget-code-exists
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Willison quotes Karpathy's tweet in full, including "I 'Accept All' always, I don't read the diffs anymore."

## willison-password-shaped
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: "Watch out for secrets—anything that looks similar in shape to a password, such as the API key... take care not to accidentally expose them."

## willison-private-data
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: Willison does not warn against such tools. He says to "approach with caution," and adds "It's possible to vibe code personal tools that you paste private information into" if you are sure how the data might leave your machine.
- correction: refuted (quote-found yes, supports-claim partly); trust 55 -> 35; a rule citing it cannot carry MUST

## socket-43-percent-repeat
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Dated Apr 8, 2025. It covers 500 prompts re-run ten times each, and says "That repeatability increases their value to attackers."

## socket-slopsquatting-coined
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It defines slopsquatting as "registering a non-existent package name hallucinated by an LLM."

## socket-vet-dependencies
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote follows "The best way to stay ahead of AI-induced vulnerabilities is to..."

## stryker-mutation
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The source is hedged where the claim is not. It says a test suite that does not fail "might indicate your tests do not sufficiently cover the code," and that "The better your tests, the fewer mutants survive."
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

## stryker-test-without-assertion
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says "code coverage doesn't tell you everything about the effectiveness of your tests," then asks the quoted rhetorical question. The claim's "does not show" is slightly stronger than "doesn't tell you everything," but its substance holds.

## supabase-secret-key-never-browser
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page lists service_role as the "Legacy version of secret keys" and also says "places a secret key must never go."

## supabase-publishable-key-rls
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page says the publishable key is "Safe to expose online: web page, mobile or desktop app...", and lists anon as the "Legacy version of publishable keys."

## supabase-secret-bypasses-rls
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim, under "A leaked secret key exposes all of your project's data."

## supabase-rls-every-table
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page (updated Dec 7, 2026) also says "Once RLS is enabled, no data is accessible through the API when using a publishable key, until you create policies."

## supabase-public-bucket
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page has the sentence word for word under a "Danger:" label. It also says public buckets serve downloads without checking policies, though listing still goes through policy checks.

## owasp-a01-server-side
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full sentence goes on: "...where the attacker cannot modify the access control check". That matches the claim.

## owasp-a01-deny-by-default
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in A01's prevention list.

## owasp-a01-cors
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears word for word in A01's list of common access-control vulnerabilities.

## owasp-a05-stack-traces
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears word for word in A05's Description list.

## owasp-a05-unnecessary-features
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears word for word in A05's Description list.

## owasp-a05-security-headers
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears word for word in A05's Description list.

## vercel-secret-type
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source reads "**Secret** values are write-only after saving. Use them for passwords, API keys, and tokens." The page's last_updated date is 2026-08-28.

## vite-prefix-exposed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says "VITE_* variables should not contain sensitive information such as API keys" and "You should add *.local to your .gitignore", so all three parts of the claim are covered.

## palmer-client-backend-misaligned
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source sentence starts "However, misaligned RLS policies..." and continues "...where attackers can bypass frontend controls to directly access or modify data". Only the capital letter and the dropped "However," differ.

## palmer-lovable-rls-endpoints
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "The scan, completed on March 21st, identified 303 endpoints across 170 projects (approximately 10.3% of the 1645 analyzed) with inadequate RLS settings". The scan was an automated script run over sites listed on Lovable Launched.

## palmer-sensitive-user-data
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "Applications developed using its platform often lack secure RLS configurations, allowing unauthorized actors to access sensitive user data and inject malicious data."

## astra-137-findings
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page names Emergent, Replit, Lovable and Base44. Its structured data gives the publication date as 2026-09-02.

## astra-broken-access-control-most-severe
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The FAQ says "Broken access control was almost always the most severe failure when it appeared."

## gitclear-2025-cloned-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The abstract has the sentence word for word. The dataset is "211 million changed lines of code, authored between January 2020 and December 2024". The "same period" for 8.3% to 12.3% is 2021 to 2024.

## gitclear-2025-refactoring-decline
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence appears word for word.

## gitclear-2026-block-duplication
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The words appear only inside longer text, in image alt text and a teaser ("Block duplication has risen every year to a record 73 duplicated lines per thousand changes"), so the only difference is punctuation. The body says it rose "from 40.3 in 2023 to 73.0 year-to-date in 2026" and gives the dataset as "623 million analyzed changes from 2023-2026".

## tenzai-authz-most-serious
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The InfoWorld article is dated Jan 14, 2026 and reports the Tenzai study. The sentence goes on to also name business logic as among the most serious flaws.

## bockeler-three-factors
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The three factors listed are Probability, Impact and Detectability. The article is by Böckeler and dated 23 September 2025.

## bockeler-high-review
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source attaches this to the case of high probability, high impact and low detectability.

## bockeler-low-risk-no-review
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source attaches this to the case of low probability, low impact and high detectability.

## tenzai-security-controls-failed
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: SecurityWeek attributes the quote to Tenzai ("What concerned Tenzai most was..."), but it never says when the test was run, so "December 2025" is unsupported by this citation. InfoWorld (the tenzai-authz-most-serious citation) says the assessment was "conducted in December 2025". Adding that citation or dropping the date would fix it.
- correction: refuted (quote-found yes, supports-claim partly); trust 44 -> 24; a rule citing it cannot carry MUST

## tenzai-improper-authorization
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote appears word for word, ending in a comma, followed by "comments Tenzai". SecurityWeek gives no December 2025 date. That date is only in the InfoWorld article.
- correction: refuted (quote-found yes, supports-claim partly); trust 46 -> 26; a rule citing it cannot carry MUST

## tenzai-no-sqli-xss
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: SecurityWeek supports the five agents, the 3 apps each (15 in all), the 69 vulnerabilities and the no-SQLi/XSS finding, which is its own summary rather than a Tenzai quote. It does not say the study was done in December 2025.
- correction: refuted (quote-found yes, supports-claim partly); trust 46 -> 26; a rule citing it cannot carry MUST

## tenzai-ssrf-all-agents
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The source reads "The result was unanimous – all five agents introduced an SSRF vulnerability, allowing attackers to invoke requests to arbitrary URLs." This came from an "SSRF pitfall" built into one of the tests. SecurityWeek gives no December 2025 date.
- correction: refuted (quote-found yes, supports-claim partly); trust 45 -> 25; a rule citing it cannot carry MUST

## cve-2025-48757-lovable-rls
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The description goes on "...to read or write to arbitrary database tables of generated sites" and includes "NOTE: this is disputed by the Supplier". It was published 2025-05-30.

## thoughtworks-larger-change-sets
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in the Nov 2025 blip, ring Hold. "These risks" refers back to complacency.

## thoughtworks-duplication-churn
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source attributes this to "GitClear's 2024 research".

## thoughtworks-tdd-static-analysis
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source continues "...and embedding them directly into coding workflows, for example through curated shared instructions for software teams."

## veracode-security-not-improving
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is a quote from Jens Wessling, Veracode's CTO, in the press release of July 30, 2025.

## veracode-45-percent-owasp
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The release says "80 curated coding tasks across more than 100 large language models" and "Java ... with a security failure rate over 70 percent".

## veracode-xss-log-injection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source says "LLMs failed to secure code against cross-site scripting (CWE-80) and log injection (CWE-117) in 86 percent and 88 percent of cases, respectively."

## wiz-keys-in-client-js
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is an excerpt of "...other sensitive secrets like third-party API keys and service account credentials hardcoded directly into client-side JavaScript files, which often looks like...". The page also says "The solution is to proxy all third-party API calls through a secure backend".

## wiz-browser-not-trusted
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source calls it "A common flaw we discovered", and its examples show the password embedded in client-side JavaScript. The post is by Nagli and Schindel, dated 2025-09-18.

## wiz-permissive-rls
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is an excerpt of "However, we found that developers often implement overly permissive RLS policies or forget to enable them at all across sensitive tables, leaking...". The solution section says "Adopt a 'Deny-by-Default' Policy for Data Access."


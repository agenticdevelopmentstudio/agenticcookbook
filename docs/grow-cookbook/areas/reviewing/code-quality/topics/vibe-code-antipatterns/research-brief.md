# Research brief: vibe-code-antipatterns

- **Area:** `reviewing/code-quality`
- **Topic:** `vibe-code-antipatterns` (new topic: no folder, no rules yet, never researched)
- **Artifact:** `cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns`
- **Base commit:** `96dfae3dbda4c89410e37a979a4247c231460507` (`base.txt`)
- **Research type:** Technology / software (intent Evaluate; domain the security and maintainability of AI-generated application code; method published empirical studies and vendor security reports that measured such code, platform owners' security guidance, practitioner sources).
- **Research bar:** Technology / software, no escalation (owner approval 2026-12-13, Owner question 1). Each figure on how often an antipattern occurs in generated code takes the *Scientific / empirical* and *Statistical* bars: name the study, its sample, its models and its date in the claim, and score it by its method.

## The topic

The antipatterns of vibe-coded and AI-generated applications, stated so a **reviewer** can apply them: for
each antipattern, what the evidence says about how often generated code shows it, the rule a reviewer
applies, and the concrete signs in code and configuration (file names, patterns, settings, scanner findings)
that find it. "Vibe coding" here means building an app by prompting a model and accepting what it writes with
little or no reading of the code; "AI-generated code" is any code an assistant or agent wrote.

The cookbook states general practice for any team that reviews code. No claim, finding, rule name or new rule
carries a team's words: no team or specialist names, no team-specific setting.

### The antipattern families this research must cover

Every family below needs **at least one claim, with a fetched citation and a verbatim quote**, and should have
both a measured claim (a study or report that counted it in generated code) where one exists and a claim on what
a reviewer checks:

- (a) **Secrets**: secrets and credentials committed to the repo or shipped in client-side code (API keys in
  front-end bundles, `.env` files committed, keys in mobile apps).
- (b) **Access control**: authentication or authorization that is missing or enforced only in the client,
  including database access rules left open (Supabase row-level security off, Firebase rules open, public
  storage buckets).
- (c) **Injection**: unvalidated input and injection (SQL, OS command, cross-site scripting, path traversal).
- (d) **Dependencies**: package names that do not exist (package hallucination, "slopsquatting"), and unpinned,
  outdated or vulnerable packages.
- (e) **Factoring**: poorly factored code: duplication (copy-paste), oversized files and functions, dead code,
  inconsistent patterns for the same job, churn.
- (f) **Error handling**: swallowed errors (empty catch, log-and-continue) and missing failure paths.
- (g) **Tests**: tests that are missing, or tests that assert nothing (or assert on mocks only).
- (h) **Insecure configuration and deployment defaults**: debug modes left on, permissive CORS, no rate
  limiting, verbose error output (stack traces), exposed admin or debug endpoints.
- (i) **Personal data**: personal data logged or stored unprotected.

A family the research finds beyond these (for example prompt injection into an LLM feature the app ships,
outdated cryptography, missing security headers) is added as its own claims and `new` verdicts too.

### Depth this research must reach

- The citations together name **at least 25 distinct URLs**. Aim for 30 or more, so that dropping a citation the
  second check refutes does not take the count below 25.
- **At least 5, better 8 or more, of the sources are measured studies or security reports** that counted defects
  in AI-generated or vibe-coded code (academic studies of assistant-written code such as the Copilot CWE studies,
  package-hallucination measurements, code-quality churn and duplication analyses, vendor reports that scanned
  generated code or deployed vibe-coded apps). Each such claim's `source_type` says it is a measured study or
  security report (e.g. `peer-reviewed empirical study`, `vendor security report (measured)`), and its claim
  text names what was measured, the sample and the date.
- Opinion pieces and practitioner posts are welcome for the expert's view, but are scored and labelled as such.

### Research questions (from the approved area plan, verbatim)

1. Best practices: what do the sources say a reviewer of a vibe-coded or AI-generated app should check first, and which defects do they treat as blocking?
2. Known solutions: how do the published studies of AI-generated code (the academic studies of assistant-written code, and the vendor security reports that scanned generated code or deployed vibe-coded apps) compare on what they measured, on which models and tasks, and on the defect classes they found; and which scanners and checkers (secret scanners, static analysers, dependency checkers) find each class?
3. Platform guidelines: what do the platform and standards owners say about each class: OWASP (the Top 10, the Top 10 for LLM applications, the cheat sheets), the app-builder and backend platforms vibe-coded apps are deployed on (Supabase and Firebase on access rules, Vercel and Netlify on environment variables and client bundles), the package registries (npm, PyPI) on nonexistent and malicious names, and the model vendors' own guidance on reviewing generated code?
4. The expert's view: what do security researchers and senior engineers say teams get wrong when they ship vibe-coded apps (trusting code that runs, skipping review, client-side checks taken for security, no tests), and what to do instead?
5. **Secrets antipatterns in vibe code**: find what the studies and reports measured about secrets and credentials committed to the repository or shipped in client-side code by generated apps, and state the rule a reviewer applies and the signs that find it.
6. **Access control antipatterns in vibe code**: find what the sources measured about authentication or authorization that is missing or enforced only in the client, and about database access rules left open (row-level security off, public buckets), and state the rules a reviewer applies.
7. **Injection antipatterns in vibe code**: find how often the studies found unvalidated input and injection (SQL, command, cross-site scripting) in generated code, and state the rules a reviewer applies.
8. **Dependency antipatterns in vibe code**: find what the sources measured about package names that do not exist and about unpinned, outdated or vulnerable packages in generated code, and state the rules a reviewer applies; a figure on how often a model invents a package takes the *Statistical* bar.
9. **Factoring antipatterns in vibe code**: find what the studies measured about duplication, oversized files and functions, dead code and inconsistent patterns for the same job in generated code, and state the rules a reviewer applies.
10. **Error handling antipatterns in vibe code**: find what the sources say and measured about swallowed errors and missing failure paths in generated code, and state the rules a reviewer applies.
11. **Test antipatterns in vibe code**: find what the sources say and measured about generated apps with no tests, or with tests that assert nothing, and state the rules a reviewer applies.
12. **Deployment configuration antipatterns in vibe code**: find what the sources measured about insecure configuration and deployment defaults in generated apps (debug modes, permissive CORS, no rate limiting, verbose error output, exposed admin or debug endpoints), and state the rules a reviewer applies.
13. **Personal data antipatterns in vibe code**: find what the sources say and measured about personal data logged or stored unprotected by generated apps, and state the rules a reviewer applies.
14. **Measured prevalence of vibe code antipatterns**: list each study or security report that measured AI-generated or vibe-coded code, with what it measured, its sample and its date, apart from the opinion pieces; state how much weight a reviewer gives each figure, and add any antipattern family the measurements show beyond those above.
15. **Reviewer signs of vibe code antipatterns**: for each antipattern, find the concrete signs in code and configuration that the sources name (file names, patterns, settings, scanner findings), and state what a reviewer looks for to find it.

Questions 5 to 15 are answered inside the four sections below, each finding under the section it belongs to
(a measurement under Known solutions, a platform owner's statement under Platform guidelines, and so on).

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source
  catalogue for the domain. Primary sources (standards such as OWASP and CWE, the platform owners' and vendors'
  own documentation, the studies themselves rather than articles about them) come before secondary ones.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`,
  applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`,
  `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Fetch every page you cite and copy each quote from the page as fetched. Never write a quote from memory,
  and never put a figure in a claim that its quote does not hold.
- Find what the topic is missing: practice the research finds that no rule covers.

## Rules to verify

None. The topic is new: it has no rules at the base commit, and no devteam speciality claims it (the plan's
*Proposed topics* row and its Owner question 7). Every verdict is therefore `new`, one per rule the research
supports, named in kebab-case for what the reviewer checks (e.g. `flag-secrets-in-client-code`). There is no
`-prior` claim.

The neighbouring author-side rules the plan lists under **Overlaps** are not this topic's to verify: the new
topic states each antipattern as a rule for the reviewer and links the author-side rule, never restating it
(Owner question 4). For orientation only, never as a source, they are in
`cookbook/guidelines/implementing/security/` (dependency-security, secure-storage, authorization,
input-validation, cors, sensitive-data, pii-handling, privacy), `cookbook/principles/fail-fast`,
`cookbook/principles/errors-as-values`, `cookbook/guidelines/testing/properties-of-good-tests`,
`cookbook/guidelines/implementing/feature-management/debug-mode`,
`cookbook/guidelines/implementing/networking/rate-limiting`,
`cookbook/guidelines/reviewing/code-quality/code-hygiene` and
`cookbook/guidelines/implementing/code-quality/atomic-commits` and `linting`. Database access rules (row-level
security, public buckets) and server-side rate limiting have no author-side home; this topic rules on them for
the reviewer (Owner question 5).

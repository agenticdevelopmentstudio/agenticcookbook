# reviewing/code-quality: area plan

What a reviewer checks about the quality of code. The area holds two accepted
guidelines written before research-first,
`cookbook/guidelines/reviewing/code-quality/code-hygiene` (v1.0.0) and
`cookbook/guidelines/reviewing/code-quality/law-of-demeter` (v1.0.0), both
listed in `cookbook/research-exempt.json` with no `research/`. This plan adds
one new topic, `cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns`:
the antipatterns of vibe-coded and AI-generated apps, stated as named rules a
reviewer can apply, from web research into the studies and security reports
that measured such code. The new topic is the reason for this plan and is the
only topic the present run takes through stages 2 to 5; the two existing
topics are measured and planned here so the area's plan is whole, and their
research waits for a later run (Owner question 2).

## Topics

| Topic | Path | Survivor | Copies | Specialities | Research type |
|---|---|---|---|---|---|
| vibe-code-antipatterns | `cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns` (new) | itself | none | none | Technology / software (intent Evaluate; domain the security and maintainability of AI-generated application code; method published empirical studies and vendor security reports that measured such code, platform owners' security guidance, practitioner sources); each figure on how often an antipattern occurs takes the *Scientific / empirical* and *Statistical* bars |
| code-hygiene | `cookbook/guidelines/reviewing/code-quality/code-hygiene` (existing, v1.0.0, research-exempt) | itself | none | `hygiene/code-hygiene`, `hygiene/stale-names` | Technology / software (intent Evaluate; domain dead code and stale names left by a change; method published studies of dead code and refactoring, tool owners' documentation, practitioner sources) |
| law-of-demeter | `cookbook/guidelines/reviewing/code-quality/law-of-demeter` (existing, v1.0.0, research-exempt) | itself | none | `code-quality/law-of-demeter` | Technology / software (intent Evaluate; domain coupling between objects; method the original Demeter papers, the refactoring literature, practitioner sources) |

The worklist (`docs/grow-cookbook/worklist.json`) has no row for any of the
three topics and maps no building speciality to the area. The speciality map
places three specialities on the two existing topics (`A/reference.json`, three
rows, format 3). No topic has a copy, so nothing is folded.

## Gaps

`run_gaps.py` measured both existing topics (`A/run_gaps.json`): `why_empty` is
null, `building` is empty, and `unmeasured.py` lists no row (no new topic claimed
by a speciality, no building speciality, nothing marked here, no mark conflict).
The figures below are pieces, as cookr cuts them, not sentences. Every row
has a recorded verdict in `A/held.json`, judged by the G160 table.

This area's gaps: 12

### law-of-demeter, against `code-quality/law-of-demeter`

`own`: 7 pieces, 6 held, 1 lacking as measured; 2 counted after the verdicts
(`topic_totals`: measured 2, short 0).

- Sentence 3, lacking, counted: "feature-envy computations moved onto the owning object;" The topic says "The computation **SHOULD** likely live on that object instead", weaker than the piece, which has no modal: not held.
- Sentence 4, held by cookr, overturned, counted: "Do NOT flag fluent builders/DSLs (self-returning), immutable map/filter/reduce pipelines, boundary DTOs/config/response models, or stdlib value types (dates/paths/URIs);" The topic's rule is "A method chain is **acceptable** and **SHOULD NOT** be flagged when", a weaker modal: not held.
- Sentences 1, 2, 3 (two pieces) and 4 (second piece), held: the topic lists train wrecks, feature envy and ask-then-act as its signals, states "A reviewer **MUST** treat a train wreck as a *refactor signal*, not an automatic defect", gives the delegating method and Tell, Don't Ask as the fixes, and states "A reviewer **MUST NOT** demand a wrapper method whose only job is to relay one call to a stable data object".
- Short sentence 2, "SHOULD-level:", a label: held ("this guideline is SHOULD-level").

### code-hygiene, against `hygiene/code-hygiene`

11 pieces, 8 held, 3 lacking as measured.

- Sentence 2, held by cookr, overturned, counted: "unused dependencies removed from the manifest;" The topic's rule is "Dependencies that your change makes unused SHOULD be removed from the manifest", weaker than the piece (`modal_differs`): not held.
- Short sentence 1, counted: "drop now-unused dependencies;" Not held, for the same reason.
- Sentence 1, lacking by wording, held in other words, not counted: "stay in scope — note (don't delete) pre-existing dead code, and never delete code you can't confirm is unused." The topic states "You MUST remove only what *this* change superseded or orphaned" with "**note it** for the user", and "You MUST NOT delete code you do not understand or cannot confirm is unused".
- Sentence 2, two pieces lacking by wording, held in other words, not counted: "every reference to renamed/moved symbols updated (no dangling imports/exports/paths);" and "no code deleted without a confirming reference search." The topic states "you MUST update or remove every reference; no path, import, or export may point at the thing that no longer exists" and "confirm with a reference search first".
- The other seven measured pieces and short sentence 2 ("zero commented-out code blocks;") are held at MUST.

### code-hygiene, against `hygiene/stale-names`

8 pieces, 0 held, 8 lacking, all counted: the topic holds no rule on stale
names. Its rules cover superseded code, orphans and scope only (Missing
subject 12).

- Sentence 1: "Check that every name the change touches, or leaves behind in code it made stale, still says what the thing is and does."
- Sentence 2: "A name goes stale when the type, meaning or behavior moved but the identifier did not:" and "`isDisplayed` on a `Bool?` (a tri-state is not a yes/no question), `userList` that now holds a dictionary, `cache` that no longer caches, `legacyX` that is now the only path, a function whose name promises one effect and delivers another, a file or directory whose name describes the old contents."
- Sentence 3: "Report the stale name, what it now means, and the name that fits;" and "do not report taste or style preferences about names that are still accurate (that is code-quality)."
- Sentence 4: "Each finding names the identifier (file and line), says what it claims against what it now is, and proposes the accurate name;", "no finding rests on style preference alone;" and "renames the change already made are not re-reported."

In a `reviewing/` area a finding format is something the topic holds, so
sentences 3 and 4 count like any other.

Totals: law-of-demeter 2; code-hygiene 10 (9 measured, 1 short); 12 in all.

### vibe-code-antipatterns (new)

No speciality claims the topic, so there is no speciality text to quote.
`run_gaps.py` lists the topic in `r9_missing` (`A/run_gaps.json`), because it
is `new` and the worklist has no row for it. No R9 measure was run: an R9
measure sets a claimed speciality's reference text against a candidate
survivor, and this topic has no reference text to set against one, so a file
written for it would measure nothing. The row stays listed, never hidden
(Owner question 7). Its gaps are Missing subjects 1 to 11, judged by hand
against what a reviewer of a vibe-coded app needs.

Neighbours were found by a whole-cookbook search: `grep` over `cookbook/` for
vibe-coded, AI-generated, slopsquatting and hallucinated, and over every
`rules.md` for secrets, hardcoded, authorization, injection, dependencies,
duplication, swallowed errors, empty catch, assertions, CORS, rate limiting,
debug, stack traces, row-level security and PII. The hits that touch the new
topic are listed under **Overlaps**.

## Missing subjects

1. **Secrets antipatterns in vibe code**: no artifact says, from evidence, how often AI-generated apps commit API keys and credentials to the repository or ship them in client-side code, or what a reviewer checks to find them.
2. **Access control antipatterns in vibe code**: no artifact says, from evidence, how AI-generated apps leave authentication or authorization missing or enforced only in the client, or leave database access rules open (row-level security off, public storage buckets).
3. **Injection antipatterns in vibe code**: no artifact says, from the studies that measured generated code, how often it takes unvalidated input into SQL, shell commands or HTML (SQL injection, command injection, cross-site scripting).
4. **Dependency antipatterns in vibe code**: the cookbook rules against a hallucinated package name in one place and for pinning in another; no artifact gathers, from evidence, what generated code does with dependencies: package names that do not exist, and unpinned, outdated or vulnerable packages.
5. **Factoring antipatterns in vibe code**: no artifact says, from the studies that measured it, how generated code is poorly factored: duplication, oversized files and functions, dead code, and inconsistent patterns for the same job.
6. **Error handling antipatterns in vibe code**: no artifact says, from evidence, how generated code swallows errors or leaves failure paths out.
7. **Test antipatterns in vibe code**: no artifact says, from evidence, how generated apps lack tests or carry tests that assert nothing.
8. **Deployment configuration antipatterns in vibe code**: no artifact gathers, from evidence, the insecure defaults generated apps ship with: debug modes, permissive CORS, no rate limiting, verbose error output, exposed admin or debug endpoints.
9. **Personal data antipatterns in vibe code**: no artifact says, from evidence, how generated apps log personal data or store it unprotected.
10. **Measured prevalence of vibe code antipatterns**: no artifact names the studies and security reports that measured AI-generated or vibe-coded code, what each measured, and how far its figures can be trusted.
11. **Reviewer signs of vibe code antipatterns**: no artifact says what a reviewer looks for in code and configuration to find each antipattern; the neighbouring guidelines state what an author must do, not what marks its absence in a generated app.
12. **Stale name hygiene**: code-hygiene holds none of the `hygiene/stale-names` speciality's text (8 pieces lacking): what makes a name stale after a change, how a reviewer reports it, and how it differs from a style preference.
13. **Hygiene rule strength**: code-hygiene states removal of unused dependencies at SHOULD and its other rules at MUST, with no research for either; no artifact says, from evidence, which hygiene rules are mandated and which recommended.
14. **Demeter rule strength**: law-of-demeter states its do-not-flag exceptions at SHOULD NOT and the feature-envy move at SHOULD, with no research; no artifact says, from evidence, how strongly each Demeter signal and each exception holds.

## Overlaps

The area has no copy, so `copy_check.py` lists nothing to fold. The overlaps
below are topics whose rules cover ground the new topic reviews. Each is the
author's rule in its own home; by `one-home-per-concept` the new topic links
to it and states only what a reviewer looks for in a generated app, never a
second copy of the rule.

- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/security/dependency-security`: "Before adding a candidate package, the agent **SHOULD** confirm it actually exists and is actively maintained (verify existence and maintenance: anti-slopsquatting)" (`should-verify-package-exists-and-is-maintained`), "An agent MUST NOT install a hallucinated or abandoned name" (`must-not-install-hallucinated-or-abandoned-packages`), "Lockfiles MUST be committed" (`must-commit-lockfiles`) and "Dependencies **SHOULD** be pinned: exact versions or narrow ranges" (`should-pin-dependencies`) are the author's side of Missing subject 4. dependency-security is research-exempt and not in this plan.
- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/security/secure-storage`: "You **MUST NOT** store secrets in plaintext configuration files, app settings, or unencrypted preference stores" (`must-not-store-secrets-in-plaintext`) is the author's side of Missing subject 1; `cookbook/guidelines/implementing/security/privacy` adds "Server-rendered output MUST NOT embed secrets, credentials, or internal-only data" (`must-not-embed-secrets-in-server-rendered-output`).
- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/security/authorization`: "All access control **SHOULD** be enforced server-side" (`should-enforce-all-access-control-server-side`), "Client-side checks (hiding buttons, disabling fields) are UX conveniences and **MUST NOT** be used as security controls" (`must-not-use-client-side-checks-as-security-controls`) and "If no explicit permission grants access, the request MUST be denied (deny by default)" (`must-deny-by-default`) are the author's side of Missing subject 2. No artifact rules on database access rules (row-level security) or public storage buckets.
- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/security/input-validation`: "Client input **MUST NOT** be trusted" (`must-not-trust-client-input`), "Parameterized queries MUST be used" (`must-use-parameterized-queries`) and "User input MUST NOT be concatenated into queries" (`must-not-concatenate-input-into-queries`) are the author's side of Missing subject 3.
- **vibe-code-antipatterns** and **code-hygiene**: code-hygiene's intro names the failure in generated work ("a recurring failure of AI-generated work (\"deletion phobia\")") and rules on dead code a change leaves; Missing subject 5 covers dead code as one sign among duplication, size and inconsistency in a whole generated app. The new topic links code-hygiene for the rule on a change's own leftovers.
- **vibe-code-antipatterns** and `cookbook/principles/fail-fast`, `cookbook/principles/errors-as-values`: "MUST NOT use empty catch blocks" (`must-not-use-empty-catch-blocks`) and "MUST NOT swallow: log-and-continue, a silent `null`, or a default that masks failure is the documented failure mode" (`must-not-swallow-failures`) are the author's side of Missing subject 6.
- **vibe-code-antipatterns** and `cookbook/guidelines/testing/properties-of-good-tests`: "A team SHOULD NOT treat a high code coverage figure as showing that its tests would detect faults in the code they execute, since tests can run code without asserting anything about it" (`do-not-equate-coverage-with-predictiveness`) touches Missing subject 7.
- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/security/cors`, `cookbook/guidelines/implementing/security/sensitive-data`, `cookbook/guidelines/implementing/feature-management/debug-mode`: "The Origin header MUST NOT be reflected back as `Access-Control-Allow-Origin`" (`must-not-reflect-origin`), "No internals in API responses: internal IDs, stack traces, or database error messages **MUST NOT** be exposed in production" (`must-not-expose-internals-in-api-responses`) and debug-mode's `release-exclusion-guard` are the author's side of Missing subject 8. `cookbook/guidelines/implementing/networking/rate-limiting` rules for clients only ("Clients SHOULD respect server rate limits"); no artifact rules that a server limits its own endpoints.
- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/security/sensitive-data`, `cookbook/guidelines/implementing/security/pii-handling`: "No PII in logs: tokens, passwords, credit card numbers, or PII **MUST NOT** be logged" (`must-not-log-pii`) and "Every field holding personal data MUST carry a sensitivity tier" (`classify-fields`) are the author's side of Missing subject 9.
- **vibe-code-antipatterns** and `cookbook/guidelines/implementing/code-quality/atomic-commits`, `cookbook/guidelines/implementing/code-quality/linting`: "AI-generated (agent-generated) code SHOULD receive more per-line scrutiny than hand-written code, not less" (`should-scrutinize-agent-code-more`) and "After code generation, AI-generated code MUST pass linting before being accepted" (`must-lint-generated-code`) state that generated code is reviewed harder; the new topic says what that review looks for.
- **code-hygiene** and `cookbook/guidelines/implementing/code-quality/scope-discipline`: code-hygiene's scope rule points at it ("see scope-discipline"). Checked; no shared rule restated.

copy_check.py reviewing/code-quality: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result 27c7055c3923

## Proposed topics

| Topic | Action | Artifact | Why |
|---|---|---|---|
| vibe-code-antipatterns | new | `cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns` | No artifact tells a reviewer what to look for in a vibe-coded or AI-generated app; Missing subjects 1 to 11. No worklist row and no speciality claims it, so no candidate survivor is measured; its nearest neighbours are the author-side topics under Overlaps, which it links and does not restate. |
| code-hygiene | kept | `cookbook/guidelines/reviewing/code-quality/code-hygiene` | Research-exempt; 10 counted gaps, 8 of them the stale-names speciality's text it does not hold; researched so each rule holds at its supported strength and stale names get rules. |
| law-of-demeter | kept | `cookbook/guidelines/reviewing/code-quality/law-of-demeter` | Research-exempt; 2 counted gaps, both a rule weaker than its speciality's; researched so each signal and exception holds at its supported strength. |

## Research questions

The research brief of each existing topic quotes every rule the artifact holds
now, verbatim, and the research gives each a verdict by
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. Old
cookbook text is input to the research, never its evidence. A citation is
never written from memory: its page is fetched and its quote is found on that
page. No rule carries a team's words.

### vibe-code-antipatterns (new)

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

### code-hygiene

1. Best practices: what is current best practice for removing the code, files, references and dependencies a change supersedes, and for the names it leaves stale?
2. Known solutions: how do dead-code and unused-dependency finders (knip, ts-prune, vulture, depcheck, the compilers' own unused warnings) and rename refactoring tools compare, and what does each miss?
3. Platform guidelines: what do the language and tool owners (TypeScript, Swift, Python, Go, the linters' rule documentation) say about dead code, commented-out code, unused dependencies and naming?
4. The expert's view: what do the refactoring and clean-code authors say teams get wrong about leftovers and names (old and new side by side, commented-out code, names that lie), and what to do instead?
5. **Stale name hygiene**: find what the sources say makes a name stale after a change and how a reviewer reports one, and state the rules, the finding's form, and the line between a stale name and a style preference; the `hygiene/stale-names` sentences are quoted verbatim in the brief.
6. **Hygiene rule strength**: for each rule the topic holds, find whether the sources mandate or recommend it, and state the strength each rule takes; weigh removal of unused dependencies, which the topic holds at SHOULD.

### law-of-demeter

1. Best practices: what is current best practice on the Law of Demeter and Tell, Don't Ask in code review?
2. Known solutions: how do the original Demeter formulations, Fowler's refactorings (Hide Delegate, Remove Middle Man, Feature Envy) and the linters that flag message chains compare on what counts as a violation?
3. Platform guidelines: what do language and framework owners say about chains their own APIs invite (fluent builders, stream and LINQ pipelines, optional chaining, SwiftUI modifiers)?
4. The expert's view: what do practitioners say reviewers get wrong about Demeter (counting dots, demanding wrappers), and what to do instead?
5. **Demeter rule strength**: for each signal and each exception the topic holds, find whether the sources state it as a requirement or a judgment, and state the strength each rule takes; weigh the do-not-flag exceptions, which the topic holds at SHOULD NOT, and the feature-envy move, which it holds at SHOULD.

## Owner questions

1. Research bar for every topic: no escalation is proposed. Each stays at the *Technology / software* bar, intent *Evaluate*; each figure on how often an antipattern occurs in generated code takes the *Scientific / empirical* and *Statistical* bars.
2. Which topics this run takes: the present run takes only vibe-code-antipatterns through stages 2 to 5 (`--topic vibe-code-antipatterns`). code-hygiene and law-of-demeter are planned here as `kept`, with their gaps and research questions, and their research waits for a later run; until then `stage_status.py` shows each owing research. Approve that order, or say the two existing topics leave this plan.
3. The new topic's place: `cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns`, a reviewer's guideline, though seven of its eleven subjects are security defects. Approve the place, or name another (such as `cookbook/guidelines/reviewing/security/`).
4. Rule homes between the new topic and the author-side topics under Overlaps: the plan proposes that vibe-code-antipatterns states each antipattern as a rule for the reviewer, with what to look for, and links the author-side rule where one exists (dependency-security, secure-storage, authorization, input-validation, cors, sensitive-data, pii-handling, fail-fast, errors-as-values), never restating it. Those topics are research-exempt and outside this plan. Approve these homes, or say a rule moves.
5. Two subjects the research may show need an author-side home the cookbook lacks: database access rules left open (row-level security, public buckets) and server-side rate limiting. This plan rules on them for the reviewer only, inside vibe-code-antipatterns, and proposes no author-side topic. Approve that, or ask for the topics.
6. The stale-names speciality: `hygiene/stale-names` stands on code-hygiene, which holds none of its text. The plan carries it into code-hygiene as Missing subject 12. Approve that, or ask for a topic of its own.

7. The R9 measure `run_gaps.py` lists as missing for vibe-code-antipatterns (`r9_missing`): the topic is new with no worklist row, and no speciality claims it, so there is no reference text to measure against a candidate survivor and none was run. Approve going on without it, or add a worklist row for the topic (a `kind` of `none` owes no R9).

## Step-4 re-check

### On 1.7.2

First plan for this area: nothing to back up and no older digest to compare.
The area has specialities (three reference rows, format 3) and no building
speciality, no copy and no R9 file.

First check (`stage_status.py --first-check`, `A/first-check.txt`), run on the
saved reports after the plan was first written:

- unmeasured.py reviewing/code-quality: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check reviewing/code-quality: changed, exit 1; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 12; counted_rows_differ 0; changes 2; gap_total_rows 0; measured_total 12; missing_subjects 14; not_compared 0; counted_with_prior_verdict 12; counted_never_judged 0; stated 12 -> measured 12 (+0: counted_with_prior_verdict 12, counted_never_judged 0, verdict_changes 0); hints on (flag); report c3193fa3bf9f8362e8f0532a620e743c64f1eb9a
- stage_status.py reviewing/code-quality: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

First check's `new_keys` 0, `changes` 2, `cleared` 0. Both changes are this
plan's own: `missing_subjects` went from 0 to 14 (the **Missing subjects**
above), and `r9_missing` gained vibe-code-antipatterns, the plan's `new` row
with no worklist entry. What the plan did: the R9 row is explained under
**Gaps** and handed to the owner as Owner question 7; step 1.3 was re-run
(`run_gaps.py --hints`), which saved the report again with both. The 29
verdicts in `A/held.json` (14 `held_by_wording` rows, 12 `lacking_pieces`
rows, 3 `short_sentences` rows) were recorded with `mark.py --held-file`
before the plan was written.

Hand-off check, after the plan's final edit:

- unmeasured.py reviewing/code-quality: check unchanged; changes 0; new_keys 0; stale_reference 0; result a7c23a7e7fca
- run_gaps.py --check reviewing/code-quality: unchanged, exit 0; would_clear 0; failed 0; unplaced 0; stale_reference 0; r9_stale 0; verdict_changes 0; counted_rows 12; counted_rows_differ 0; changes 0; gap_total_rows 0; measured_total 12; missing_subjects 14; not_compared 0; counted_with_prior_verdict 12; counted_never_judged 0; stated 12 -> measured 12 (+0: counted_with_prior_verdict 12, counted_never_judged 0, verdict_changes 0); hints on (flag); report 655248c30399e421080d53289fbe8ed8c70ebdbf
- run_gaps.py --check-homes reviewing/code-quality: check_homes [] (exit 0)
- run_gaps.py --check-verdicts reviewing/code-quality: check_verdicts [] (exit 0)
- copy_check.py reviewing/code-quality: copies 0; identical 0; moved 0; unreadable 0; twin_differs 0; differ_uncarried none; result 27c7055c3923
- stage_status.py reviewing/code-quality: next approve; plan_sections 0; stale_reference 0; r9_stale 0; stale_copy_check 0; host_check 0; cite_moved 0; stale_verdicts 0; result 0785eeb62840

This plan cites no other area plan, so no plan hash is recorded
(`stage_status.py --record-others` prints no line).

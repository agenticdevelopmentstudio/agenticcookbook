# Write brief: file-naming

Today is 2026-12-30.
Artifact: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/file-naming (new topic)
Research: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/implementing/language/file-naming/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/second-check.md (its corrections are below).
Owner list: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/owner-list.md.
Routing: /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/routing.md (what the rules settled; below).
cookbook-project, run exactly as: /Users/mfullerton/.local/bin/cookbook-project -p /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook <command>

Review criteria. Stage 4 reviews against exactly these, and the author writes to them:

1. Every guideline in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/recipe-quality/:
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
   size limit (cookbook-project cuts the compiled description at 1,024 characters): its
   length is never a finding. `version`, `modified` and Change History are left for stage
   5's `cookbook-project guidelines bump`: a stale version, modified date or history is never a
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
- records every rule it renames or merges away in /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/docs/grow-cookbook/areas/implementing/language/topics/file-naming/renames.json,
  one `"old-name": "new-name"` entry each, the merged-away name mapping to the
  survivor; a rule kept under its own name is not listed;
- follows /Users/mfullerton/Development/projects/myagenticteams/agenticcookbook/.claude/worktrees/quickfix-policies-into-cookbook/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookbook-project guidelines roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookbook-project check` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- updates `summary` (one line that says what the new text covers and when it applies, with no size limit: cookbook-project cuts it at 1,024 characters), `tags`, `platforms` and `related` to match the new text, and leaves `version`, `modified` and Change History to stage 5's `cookbook-project guidelines bump`.

Edit only the draft and renames.json. Never edit research, the owner list,
the routing or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
- must-use-names-tools-require: new (claims: rails-file-names-must-match-constants, powershell-module-directory-must-match, nextjs-page-and-route-files, go-file-name-suffix-is-a-constraint, rust-module-file-mirrors-path, java-host-may-enforce-file-name, unicorn-tool-required-exceptions)
- should-follow-language-file-conventions: new (claims: pep8-module-names, project-guide-beats-pep8, kotlin-single-class-file-name, android-kotlin-file-name, ruby-snake-case-files, angular-hyphenated-file-names, google-swift-file-names, dotnet-conventions-are-adaptable)
- should-name-files-for-their-contents: new (claims: kotlin-name-describes-file, angular-name-describes-contents, cpp-specific-file-names)
- should-keep-one-file-name-style: new (claims: pep8-project-consistency, cpp-follow-project-file-convention, js-follow-project-file-convention, reviewer-style-matches-codebase, angular-consistency-over-guide)
- should-match-existing-names-for-new-files: new (claims: google-docs-match-existing-directory, wordpress-match-existing-names, cpp-follow-project-file-convention, js-follow-project-file-convention, google-js-new-files-use-guide)
- should-not-differ-only-by-case: new (claims: windows-do-not-assume-case-sensitivity, azure-avoid-case-conflicts, case-only-second-file-overwrites, git-clone-loses-colliding-file, apfs-case-insensitive-default, linux-case-sensitive-by-default, ext4-casefold-per-directory, go-modules-forbid-case-collisions, atlassian-rename-colliding-path, hanselman-linux-only-build-failure)
- should-match-case-in-references: new (claims: typescript-consistent-import-casing, vercel-import-case-fails-on-linux, python-import-is-case-sensitive, eslint-import-case-check)
- should-make-case-only-renames-through-git: new (claims: git-ignorecase-remembers-old-name, git-mv-records-case-rename, two-step-directory-case-rename, vercel-temporary-name-rename)
- should-not-change-core-ignorecase: new (claims: git-do-not-modify-ignorecase, wsl-ignorecase-false-warning, vercel-ignorecase-does-not-repair)
- should-check-case-conflicts-automatically: new (claims: azure-avoid-case-conflicts, pre-commit-check-case-conflict, git-clone-loses-colliding-file, typescript-consistent-import-casing, eslint-import-case-check)
- may-lint-file-names: new (claims: dotnet-tools-enforce-conventions, unicorn-filename-case, biome-filenaming-convention, rubocop-filename, swiftlint-file-name-opt-in, stylecop-sa1649, ruff-invalid-module-name, ls-lint-any-language, rails-zeitwerk-check)
- should-choose-a-file-name-style: slot (claims: cpp-follow-project-file-convention, js-follow-project-file-convention, google-docs-lowercase-hyphens, google-docs-lowercase-names, wordpress-lowercase-names, google-ts-files-snake-case, angular-hyphenated-file-names, unicorn-filename-case, biome-filenaming-convention)

Second-check corrections, refuted (criteria 3 applies to these claims):
- powershell-module-directory-must-match: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- go-file-name-suffix-is-a-constraint: refuted (quote-found yes, supports-claim partly); trust 88 -> 68; a rule citing it cannot carry MUST
- java-host-may-enforce-file-name: refuted (quote-found yes, supports-claim partly); trust 90 -> 70; a rule citing it cannot carry MUST
- unicorn-tool-required-exceptions: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- kotlin-single-class-file-name: refuted (quote-found yes, supports-claim partly); trust 87 -> 67; a rule citing it cannot carry MUST
- android-kotlin-file-name: refuted (quote-found yes, supports-claim partly); trust 85 -> 65; a rule citing it cannot carry MUST
- ruby-snake-case-files: refuted (quote-found yes, supports-claim partly); trust 76 -> 56; a rule citing it cannot carry MUST
- kotlin-name-describes-file: refuted (quote-found yes, supports-claim partly); trust 86 -> 66; a rule citing it cannot carry MUST
- atlassian-rename-colliding-path: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- typescript-consistent-import-casing: refuted (quote-found yes, supports-claim partly); trust 90 -> 70; a rule citing it cannot carry MUST
- python-import-is-case-sensitive: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- git-ignorecase-remembers-old-name: refuted (quote-found yes, supports-claim partly); trust 92 -> 72; a rule citing it cannot carry MUST
- git-mv-records-case-rename: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST
- dotnet-tools-enforce-conventions: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST
- unicorn-filename-case: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST
- biome-filenaming-convention: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST
- rubocop-filename: refuted (quote-found yes, supports-claim partly); trust 86 -> 66; a rule citing it cannot carry MUST
- swiftlint-file-name-opt-in: refuted (quote-found yes, supports-claim partly); trust 84 -> 64; a rule citing it cannot carry MUST
- ls-lint-any-language: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST
- google-docs-lowercase-hyphens: refuted (quote-found yes, supports-claim partly); trust 70 -> 50; a rule citing it cannot carry MUST
- google-ts-files-snake-case: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
none

Owner list:
Only a real split reaches the owner: research settles strength (rule 2) and values (rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). Each split's rule stands at SHOULD naming both sides until the owner answers.

## Real splits

none

## Open questions

none

Routing:
The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **should-choose-a-file-name-style** (slot `file-name-style`): declare `file-name-style` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Google's C++ guide allows underscores or dashes in file names, tells the author to follow the project's convention, and prefers the underscore only where there is no local pattern. (Google; claim `cpp-follow-project-file-convention`)
  - from: Google's JavaScript guide allows lowercase names with underscores or dashes and tells the author to follow the project's convention. (Google; claim `js-follow-project-file-convention`)
  - from: Google's documentation guide recommends lowercase names with hyphens, so that files are easier to find and search engines read the words. (Google for Developers; claim `google-docs-lowercase-hyphens`)
  - from: Google's documentation guide recommends lowercase file and directory names, with exceptions for consistency. (Google for Developers; claim `google-docs-lowercase-names`)
  - from: WordPress's documentation guide recommends lowercase file, folder and directory names, separated by hyphens. (WordPress.org; claim `wordpress-lowercase-names`)
  - from: Google's TypeScript guide uses snake_case file names, where Angular, also from Google, uses hyphens. (Google; claim `google-ts-files-snake-case`)
  - from: Angular's style guide separates words in a file name with hyphens. (angular.dev; claim `angular-hyphenated-file-names`)
  - from: eslint-plugin-unicorn's filename-case rule checks the case of file and directory names, with kebab-case as its default and the case, the directories and ignored names configurable. (sindresorhus/eslint-plugin-unicorn repository; claim `unicorn-filename-case`)
  - from: Biome's useFilenamingConvention rule is off until enabled, and by default accepts camelCase, kebab-case, snake_case or the name of an export, so it does not hold a repository to one style until configured. (biomejs.dev; claim `biome-filenaming-convention`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none

## Owner decisions (area plan approved 2026-12-30)

- **Homes** (Owner questions 4, 5 and 6). .NET identifier casing stays in `cookbook/guidelines/implementing/code-quality/naming`, and what belongs together in a directory stays in `cookbook/guidelines/implementing/code-quality/shared-components-and-tiers`: link both, restate neither. A language's own file-name convention belongs to its language's topic where this area has one; here, name conventions only as examples. This guideline is the general home for names that differ only by case; the WSL topic keeps its own rule in this run, unedited.
- **Swift** (Owner question 7). One main type per file, and that file's name, are rules of `cookbook/guidelines/implementing/language/swift` (`should-keep-one-main-type-per-file`, `should-name-file-for-main-type`), which has passed review: link it and restate neither.
- **The style slot** (Owner question 11): separator and case, where no convention applies, are the team's value with a stated range and no default.
- Never propose as a rule: kebab-case as the default, a ban on hyphens in directory names, or a fixed list of allowed root files (Owner question 10). Names unsafe for reasons other than case are left for a later run (Owner question 15).
- The author role file is read from the teams source repository, because the installed copy is missing (approved by the owner 2026-12-30).

## Lessons from swift's reviews (same area, same run)

- Every word of a rule is covered by a claim it cites; a claim the second check refuted cannot carry MUST, and its uncovered half is not leaned on.
- Each rule's look-for, review-bar and build-bar lines say the same thing at the same width as the rule, in its own words. A bar narrower than its rule was a finding twice.
- A rule must not forbid ordinary, legal practice: test each MUST against a counterexample.
- No two rules require the same practice; every SHOULD rule has its reason for departing in the rule or the rationale.

## Round 1 findings

Verdict: fail. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

- R1.1: `intro.md`, first paragraph ("then the name its language's published convention gives it, and only then the team's own style"): this order contradicts `should-follow-language-file-conventions`, which lets the project's own style guide replace the published convention, as `project-guide-beats-pep8` says and as step 2 of `naming-a-new-file-or-directory.md` repeats. A reader who takes only the intro would never let a project guide outrank PEP 8. This is the only place that states the order without the exception. Fix: add it, for example "then the name its language's published convention gives it, unless the project's own style guide replaces that, and only then the team's `file-name-style`".
- R1.2: `rules.md`, `should-make-case-only-renames-through-git`: the SHOULD covers the method as well as the outcome ("so that Git records it: with `git mv` for a file, and in two renames through a temporary name for a directory…"), but `rationale.md` says "Any other way that leaves the new name recorded in Git serves the same end", so the method is not required. The rule's lines in `what-a-reviewer-looks-for.md`, `a-complete-review-must-establish.md` and `a-build-must-establish.md` test only the outcome, so all three are narrower than the rule: a rename recorded another way passes them and departs from the rule. A keyword that imposes a method nobody requires is also against `keywords-impose-no-method` and `must-describe-observable-behavior`. Fix: require only that Git records the rename, and give the commands as examples ("such as with `git mv` for a file, or in two renames through a temporary name for a directory or for a change Git has already missed"). The three lines then match as they stand.
- R1.3: Lines that test less than their rule, two instances. (1) `should-name-files-for-their-contents`: the rule and its look-for line rule out an empty word such as `Util`, but the lines in `a-complete-review-must-establish.md` and `a-build-must-establish.md` leave that out, so a name such as `http_header_util.h` passes both bars and breaks the rule. Fix: add "and has no empty word such as `Util`" to both bars. (2) `should-check-import-case-automatically`: the rule and both bars want the check on, but the line in `what-a-reviewer-looks-for.md` catches only a check "the project turns off", so it misses one that the project's tools offer and nobody has enabled. Fix: "a check of import case that the project's tools offer and that is not on".
- R1.4: `rationale.md`, **Existing names** ("Google's JavaScript guide has brand new files follow its style whatever their neighbors do, which is why the permission stops where renaming is feasible"): the reason is attributed to the wrong source. `google-js-new-files-use-guide` says nothing about whether renaming is feasible. The limit comes from `google-docs-match-existing-directory` ("not feasible to change everything") and `wordpress-match-existing-names` ("If you cannot change existing filenames"). The research also says the JavaScript statement is about code style as a whole and does not change the advice on names. Fix: credit the limit to the two documentation guides, and give the JavaScript guide as the source that pulls the other way, about code style in general, and so a reason not to make matching the neighbors a recommendation.

## Round 2 findings

Verdict: pass. Fix each finding, or dispute it in disputes.md (`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. A disputed lossless finding (an `L` id) is recorded in lossless.json in the same turn, never left for a review to accept: a `moved` entry with `follows` when the sentence left with a rule the routing returned or replaced, a `moved` entry with `revised` (its reason naming the claim ids that support the new wording) for a research-backed partial change, or a `dropped` entry whose reason names the claim ids for a removal.

none

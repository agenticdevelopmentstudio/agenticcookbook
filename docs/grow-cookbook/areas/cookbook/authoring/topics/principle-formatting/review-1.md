# Review: principle-formatting

## Findings

- `how-to-keep-the-rules.md` bullet 2 and `rationale.md` (`pf-single-title`, last sentence) both treat Q12 as an open owner question. Q12 is not open. The area plan records it as ruled (`docs/grow-cookbook/areas/cookbook/authoring/area-plan.md`, line 118: "Ruled (Q12): where research on principle-formatting or guideline-formatting finds against `conventions.md`, `conventions.md` changes to match the research"). The two places say different wrong things:
  - The how-to says the conventions keep both a front-matter `title` and an H1 "until the owner decides (research Q12)". It also tells the author to set MD025's front-matter option for that case. That switches off the check that `pf-single-title` and `pf-format-checks-tool-enforced` name, so the informative part contradicts two normative rules. This also breaks the guideline's own `no-conflicting-instructions`.
  - The rationale calls the clash "the owner's open question (Q12)".
  - **Fix:** say that Q12 is ruled and the research governs. In the how-to, tell the author to give a principle its one title in the front matter, with no `# Title` H1, and to keep MD025 at its default. Drop the advice to change the option. In the rationale, replace "the owner's open question" with the ruling.
  - **Routed by the orchestrator, not this topic's to fix:** `guide/introduction/conventions.md` (line 84, "~120 chars"; line 103, "intro.md the `# Title`") and cookr's compile, which emits the `# Title` H1 from `intro.md`, change to match under Q12.
- `rules.md` has three pairs of rules that require the same practice but were left as separate rules. All are SHOULD, so a merge keeps SHOULD. The instances:
  - **(a)** `pf-bullet-list-shape` ("two to seven fairly short items of one structure") repeats `pf-bullet-sentence-form` ("Every bullet of a principle SHOULD share one structure"). Both cite `ms-list-consistent-structure` and `google-list-parallel`. The repeat also appears in their lines in `a-build-must-establish.md` and `what-a-reviewer-looks-for.md` ("of mixed structure").
  - **(b)** `pf-only-what-the-agent-lacks` repeats `pf-format-checks-tool-enforced` ("not left to the principle's prose or to a reviewer"). The repeated clauses are "leaving formatting and lint checks to tools rather than to the agent, and its text SHOULD hold only guidance no tool can check". This is the merged-in `pf-text-holds-untooled-guidance`.
  - **(c)** `standard-one-source-per-topic` repeats `standard-link-detail-not-copy` ("be linked from the principle, not copied in"). The repeated clause is "other artifacts SHOULD point to that copy, so the same guidance is never stated twice". It is the same practice seen from the other side, and both cite `wtd-pointers-not-copies` and `rules-reference-not-copy`.
  - **Fix:** state each practice in one rule.
    - (a): drop "of one structure" from `pf-bullet-list-shape`, together with its `ms-list-consistent-structure` and `google-list-parallel` citations, and from its build and reviewer lines.
    - (b): drop the two tool clauses from `pf-only-what-the-agent-lacks`, and move `context-eng-formatting-less-important` and `rules-linter-not-style-guide` to `pf-format-checks-tool-enforced` where they back it.
    - (c): limit `standard-one-source-per-topic` to one folder per topic, and leave linking to `standard-link-detail-not-copy`.
    - Map any name merged away in `renames.json`.
- `rules.md` `standard-roled-parts` says a principle "SHOULD give each part a role". `roles-intro-history-unroled` says the intro and change history "SHOULD NOT carry a role". The how-to already says "every part but the intro and the change history". The rule text contradicts its sibling rule, and the build line ("each part of a principle ... has a role") repeats the contradiction. **Fix:** write "each part but the intro and the change history" in `standard-roled-parts` and in its line in `a-build-must-establish.md`.

## Checked

- **Ruling on the first open question: `pf-single-title` stands as written.** A front-matter `title` counts as the H1, and a principle SHOULD NOT carry both.
  - `markdownlint-md025-front-matter-title` (confirmed by the second check) says MD025 treats a front-matter title as the top-level heading and reports a later H1.
  - `google-unique-h1` and `markdownlint-md025-single-title` require one title.
  - Together they support "no front-matter title plus H1" at SHOULD. That is the strength stated, and the routing's Replace entry for `pf-title-heading` named exactly these three claims.
  - The compiled docs, `conventions.md` and the draft's own `intro.md` all carry both titles. That clash is settled by owner ruling Q12: `conventions.md` (and so cookr's compile) changes to match the research. It is not a reason to weaken the rule.
  - The draft is a guideline, governed by guideline-formatting, so its own H1 is not a breach of `pf-single-title`. The only defect here is the how-to and rationale wording in the first finding.
- **Ruling on the second open question: setting no `summary` length in `pf-summary-what-and-when` is right.**
  - No claim in research.json gives a length. The 1,024-character figure appears only in research.md's prose, not as a claim.
  - The routing made no slot for it, and `recipe-quality/source-fidelity` forbids inventing a requirement to fill a gap.
  - The length the conventions set still applies through `pf-frontmatter-complete` ("each meeting that field's stated rules"). Research's finding that ~120 characters is tight goes to `conventions.md` under Q12. The rationale already notes it.
- Every rule ends with exactly one `(claim: …)` or `(claims: …)` citation. Each of the 33 rules' cited ids exists in research.json and is named by some verdict. No rule cites a `-prior` claim.
- Every claim named by a `supported` or `new` verdict is cited by some rule (none left without a rule).
- **Strengths:**
  - `pf-frontmatter-complete` is the only MUST. It cites `skills-frontmatter-required` (a stated requirement) and `json-schema-required`, which research.md says support MUST.
  - Every other rule is SHOULD, SHOULD NOT or MAY, at or below its weakest claim.
  - `exceptionless-rules-enforced-outside-text` cites the refuted `claude-code-important-wont-fix` and is SHOULD, not MUST.
  - No claim lost a citation ("citation dropped": none).
- **Replace:** `pf-title-heading` (merged into `pf-single-title`), `pf-statement`, `pf-bullet-for-a-repeated-mistake` (now `pf-bullet-for-an-observed-gap`), `pf-change-history` and `roles-principle-skill-names` are written afresh from their routed claims at SHOULD. None keeps its prior wording: the fixed heading and columns, the "only", the 1–3 sentence statement and the fixed naming scheme are all gone.
- **Leave out:** `pf-no-domain-field`, `pf-type-field`, `standard-research-cited`, `roles-vocabulary`, `roles-every-part-roled`, `roles-four-skills` and `roles-principle-routing` are absent, as routed.
- **Slots:** `bullet-sentence-form` and `principle-body-line-cap` are declared in `## Slots`. `pf-bullet-sentence-form` and `pf-brevity` name them and fix no value. The old full-sentence and ~50-line values appear nowhere.
- **renames.json** maps all seven names that were renamed or merged away to rules that exist. The merges are `pf-statement-before-bullets` into `pf-statement`, `pf-no-copied-conventions` and `pf-text-holds-untooled-guidance` into `pf-only-what-the-agent-lacks`, and `test-against-agent-behaviour` into `pf-bullet-for-an-observed-gap`. Each merge combined rules at SHOULD and stays at SHOULD.
- **New verdicts** each have a rule: `no-conflicting-instructions`, `consistent-terminology`, `no-time-sensitive-content`, `exceptionless-rules-enforced-outside-text` and `link-detail-one-level-deep`. `test-against-agent-behaviour` is merged into `pf-bullet-for-an-observed-gap`.
- **Owner list:** there are no real splits and no open questions, and the text settles none.
- `cookr roles check` is ok. It reports 33 rules, no findings, and one `a-build-must-establish` line per rule. It produces four skills, the largest 110 lines.
- **Template conformance:** intro, Rules, Slots, How to keep the rules, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References and Change History are present in that order. Every part but the intro and the history is roled.
- **Frontmatter:**
  - The `summary` is 158 characters and describes the new text.
  - `tags` and `platforms` (empty) fit.
  - `related` resolves to `skill-checklist`, `requirement-keywords`, `guideline-formatting` and `authoring-skills-and-rules`, all on-topic.
  - `references` lists the research's sources.
  - Version, modified date and history are left for `cookr bump`, which is not a finding.
- **Example:** `examples.md` has one title (front-matter only), a leading statement with its reason, three parallel bullets, a linked detail and a dated, newest-first history. It matches the rules once `conventions.md` follows Q12.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/principle-formatting` (compiled with cookr as instructed; compiled doc deleted afterwards):

- PASS FM-01 to FM-13 (frontmatter, UUID, index entry, type, semver, required fields, MIT, copyright, ISO dates, summary length, H1 matches title, `cookr validate` reports nothing against this artifact, Change History present with dated rows, no placeholders)
- PASS GF-01 to GF-03 (statement after H1, structured Rules/Slots/Examples, RFC 2119 keywords in rules)
- WARN GF-04: no `## Compliance` heading; the review-focus, review-bar and build-bar parts do that job
- Repo-wide `cookr validate` fails only on unrelated `guidelines/testi…` rules ("cites no research claim"); none in this artifact

```
Pass: 17 | Warn: 1 | Fail: 0
RESULT: CLEAN
```

lint: clean

verdict: fail

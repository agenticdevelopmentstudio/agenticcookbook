# Review: principle-formatting

## Findings

- `rules.md` and `a-build-must-establish.md`: rules that require the same practice are left as separate rules (criteria 5). Every instance:
  - (a) `pf-no-copied-conventions` ("SHOULD NOT copy in common style conventions the agent already knows or a linter can check") is the union of `pf-only-what-the-agent-lacks` (hold only what the agent could not work out for itself) and `pf-text-holds-untooled-guidance` (hold only guidance no tool can check).
  - (b) `pf-bullet-for-an-observed-gap` ("a bullet SHOULD be added when agents show a gap without it") and `test-against-agent-behaviour` ("tested against what the agent does without it, so each bullet answers an observed failure or missing context") require the same practice. Both cite `skills-identify-gaps`, and their build lines say the same thing.
  - (c) `pf-statement-before-bullets` is entailed by `pf-statement`. A statement "immediately after the title, before any other heading" already comes before the bullets.
  - (d) `pf-brevity`'s clause "detailed guidance belongs in guidelines" is a requirement: its build line checks "detailed guidance is in guidelines". It duplicates `standard-link-detail-not-copy`. It also makes `pf-brevity` a compound rule (conciseness, the line cap and where detail lives), against recipe-quality `must-not-bundle-behaviors-into-one-requirement`.
  - Fix: write each group as one SHOULD rule citing the union of its claims. Drop the merged-away rules' build lines. Map each merged-away name to its survivor in `renames.json` and in `artifact.json` `rule_aliases`. For (d), strike the detail clause, and its `diataxis-explanation-absorbs` citation, from `pf-brevity`; `standard-link-detail-not-copy` already cites that claim.
- `rules.md`: rules state more than the claims they cite (criteria 2). Every instance:
  - `standard-roled-parts` ends "so it compiles to a builder, a reviewer and their two verifiers". That is the content of `roles-four-skills`, which the routing left out as unsupported. None of the claims it cites (`skills-progressive-disclosure`, `skills-metadata-at-startup`, `claude-md-skills-load-on-demand`) says anything about four skills or verifiers. Fix: end the rule at "each skill loading only the parts its task needs".
  - `pf-statement-before-bullets` and `pf-key-guidance-first` both give the reason "models use the start of their context best". `lost-in-the-middle` finds the start or the end best. research.md (The expert's view) and the research.json limitations say only `ifscale-earlier-bias` favours the start, and only among instructions. Fix: reword both to "models under many instructions favour the earlier ones", or similar.
  - `pf-key-guidance-first` gives the reason "the first screen is the most read", which none of its cited claims says. Fix: drop that reason, or cite `nng-first-lines-more-gazes` and say "the first lines of a page get the most gazes".
- `rules.md` `pf-statement` and `how-to-keep-the-rules.md`: a contradicted rule is still in its prior words (criteria 5, criteria 4).
  - The rule reads "A concise statement paragraph SHOULD appear immediately after the title…". The prior text was "A concise statement paragraph MUST appear immediately after the H1 heading. … typically 1-3 sentences". Only the keyword and the heading word changed.
  - The how-to keeps the prior value word for word ("typically in one to three (1-3) sentences"). research.md says no source fixes that length (Main point first, Title and statement). The rationale says it outright: "the one to three sentences stay in the how-to".
  - `pf-brevity`, a slot rule, likewise keeps its prior sentence "Principles are philosophical anchors, not exhaustive guides".
  - Fix: write `pf-statement` afresh from `ms-lead-with-most-important`, `nng-most-important-first-two-paragraphs` and `google-heading-followed-by-content`, for example "The paragraph after the title SHOULD hold the principle's main point, most important first, before any other heading". Drop the 1-3 sentence figure from the how-to and the rationale. Reword `pf-brevity` without the prior phrasing.
- `rules.md` `standard-roled-parts` vs `roles-intro-history-unroled`: the guideline contradicts itself, against its own `no-conflicting-instructions`. `standard-roled-parts` says to "give each part a role", and its build line says "gives each part a role". `roles-intro-history-unroled` says the intro and the history SHOULD NOT carry a role. Fix: write `standard-roled-parts` and its build line as "each part but the intro and the history".
- `examples.md`: the example is introduced as "a principle written to the rules", but it breaks `pf-single-title`. It has a front-matter `title` and an H1, and the part's own closing sentence says `pf-single-title` counts that as two titles. The builder skill gets a rule and an example that contradict each other, and the how-to's "this cookbook does not keep the rule" adds a third voice. Fix: either show the example with one title, or introduce it as following every rule except `pf-single-title` and name that deviation as the cookbook's documented exception. Whether conventions.md should change is the owner's (research Q12), not this topic's.
- `rationale.md`, `references.md` and `artifact.json` `meta.references`: these cite evidence that is not in research.json, though the guideline is written from the research alone (criteria 2, criteria 4).
  - Rationale statements with no research claim:
    - `pf-frontmatter-complete`: PEPs' fixed preamble, JSON Schema `const`, Astro's collection schemas, and "so the rule stays MUST" reasoned from tool checkability. The research grounds the MUST in `skills-frontmatter-required`.
    - `pf-single-title`: MD041 (both mentions) and the markdownlint custom rule.
    - `pf-statement`: "Google's weight on the opening sentence", "PEP 1's ~200-word abstract" and "readers welcome paragraphs of three to five sentences".
    - `pf-statement-before-bullets`/`pf-key-guidance-first`: "Microsoft finds the first screen the most read" and "Google treats the opening sentence as the most important".
    - The bullets group: "Nygard allows bullets only for visual style, never for fragments".
    - The tool-enforcement group: "OpenAI reserves formatting and lint checks for CI", "AGENTS.md shows that an agent reads the text whatever its headings", markdownlint custom rules and Vale `script`.
    - `standard-roled-parts` group: "Anthropic's evaluator-optimizer pattern".
    - `standard-named-rules`: "Cursor splits large rules into composable ones".
  - URLs in `meta.references` and `references.md` that are not research sources and are not redirect aliases of one:
    - PEP 1
    - Astro content collections
    - Building effective agents
    - agents.md
    - agentskills.io/specification
    - Google tech-writing paragraphs
    - Microsoft scannable-content
    - JSON Schema `const`
    - markdownlint MD041, MD013 and CustomRules
    - vale.sh checks metric, occurrence and script
    - GitHub Copilot repository instructions
    - NN/g inverted-pyramid
  - Fix: rewrite each rationale item from the claims its rules cite, and remove the listed references from both places. The redirect originals (cursor.com, developers.openai.com, raw md025/md043, research.trychroma.com) may stay beside their researched targets.
- `rules.md`: some rules use unanchored relative terms, against recipe-quality `should-not-use-unanchored-relative-terms`. Every instance:
  - `pf-statement` "A concise statement paragraph", and its build line "a concise statement paragraph".
  - `pf-bullet-list-shape` "two to seven short items", and its build line.
  - Fix: drop "concise" from `pf-statement`, or anchor it (for example, the paragraph a reader who stops there still acts on). Anchor or drop "short" in `pf-bullet-list-shape`. `pf-brevity`'s "concise" is anchored by its slot and is fine.
- Whole guideline: it uses mixed terms for one concept, against its own `consistent-terminology` and recipe-quality `must-use-consistent-sibling-terminology`. Every instance:
  - "frontmatter" (`pf-frontmatter-complete`, `pf-summary-what-and-when`, `pf-brevity`, intro) vs "front-matter" (`pf-single-title`, how-to, examples, review parts) vs "meta fields" (`pf-frontmatter-complete`).
  - The statement is called "statement", "core idea" (intro, `pf-statement`) and "main point" (`roles-intro-history-unroled`, rationale).
  - Fix: pick one term for each concept and use it throughout. Keep "front-matter" only inside a direct description of markdownlint's behaviour.

## Checked

- Every named rule ends with exactly one citation and nothing after it. Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim (checked by script).
- Every claim named by a `supported` or `new` verdict is cited by at least one rule (checked by script).
- Every `supported` and `new` verdict has a rule: 25 supported and 6 new.
- The seven `unsupported` rules (`pf-no-domain-field`, `pf-type-field`, `standard-research-cited`, `roles-vocabulary`, `roles-every-part-roled`, `roles-four-skills`, `roles-principle-routing`) are left out.
- The contradicted rules `pf-change-history`, `roles-principle-skill-names` and `pf-title-heading` are rewritten from their routed claims at SHOULD. `pf-title-heading` is merged into `pf-single-title`, which states the same practice (one title).
- Strength: the only MUST is `pf-frontmatter-complete`, and research.md supports it at MUST (claims 80/85). `roles-principle-may-be-roled` is MAY and every other rule is SHOULD. No rule is above its weakest claim.
- The refuted claim `claude-code-important-wont-fix` is cited only by `exceptionless-rules-enforced-outside-text`, which is SHOULD.
- Slots: `bullet-sentence-form` and `principle-body-line-cap` are declared in `## Slots` in the required form. `pf-bullet-sentence-form` and `pf-brevity` name them and fix no value. The old values appear only as the team's setting, as the routing returns them.
- No real split and no open question are on the owner list, and the text settles none.
- `renames.json` maps `pf-title-heading`, `pf-bullet-full-sentence` and `pf-bullet-for-a-repeated-mistake` to their survivors. `artifact.json` `rule_aliases` matches it.
- `## A build must establish` has exactly one line per named rule (37) and no stray line. `cookr roles check` is ok, with 37 rules and four skills.
- The parts are present in order and roled: intro, rules, slots, how-to, examples, review-focus, review-bar, build-bar, rationale, references, history. The intro and history are unroled.
- Frontmatter: `summary` is 158 characters and describes the new text, including slots and roled parts. `tags` and `platforms` fit. All three `related` UUIDs resolve. `cookr validate` reports nothing for this artifact.
- Recipe-quality `must-explain-rationale-for-should-requirements`: every rule has a rationale entry in `rationale.md`.
- `pf-always-loaded-budget`, `pf-format-checks-tool-enforced` and the history rules follow from the claims they cite.

## Lint

/lint-artifact on `cookbook/guidelines/cookbook/authoring/principle-formatting` (cookr run as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/.local/bin/cookr -p <repo>`):

- FAIL conformance-statement (MUST): no conformance statement says what following the guideline requires.
- FAIL guideline-defines-scope (MUST): there is no scope statement, so `scope-at-beginning`, `scope-holds-no-requirements` and `scope-states-facts` fail too. The intro is a summary only.
- WARN single-h1: the compiled doc has both a front-matter `title` and an H1. The how-to says this is deliberate.
- WARN keep-rule-lists-short: the 37 rules are one flat list under one heading.
- WARN test-assertion-per-rule / rule-has-rationale: the lint did not trace each rule one by one.
- WARN informative-part-says-so: `a-build-must-establish.md` and `rationale.md` need a manual check.
- WARN FM-11: the double title, as above.
- Passes: FM-01 to FM-13 (FM-11a resolves); index entry; heading levels; consistent roles; slots declared; rule names unique and kebab-case; `rule_aliases` keeps the retired names; history per version, dated, newest first.

```
=== LINT SUMMARY ===
Artifact: principle-formatting
Type: guideline
Pass: 40 | Warn: 5 | Fail: 2
RESULT: NOT CLEAN — 2 failing checks.
```

lint: fail 2

verdict: fail

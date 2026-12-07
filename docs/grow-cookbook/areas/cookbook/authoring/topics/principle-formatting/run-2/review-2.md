# Review: principle-formatting

## Findings

- `rationale.md`, the `pf-format-checks-tool-enforced`, `exceptionless-rules-enforced-outside-text` item: it says Claude Code "says emphasis will not fix a line the model keeps ignoring". That is a factual error against `claude-code-important-wont-fix`. The second check refuted that claim because "emphasis will not fix it" is stronger than the source, which says "adding IMPORTANT probably won't fix it". The previous draft said "probably won't fix"; this round dropped the hedge. The item's own closing sentence, "The second check refuted the emphasis claim in part", now contradicts the sentence before it. This is the only instance in the changed text. Fix: "says adding emphasis probably won't fix a line the model keeps ignoring".
- `intro.md`, first paragraph (changed this round): it states conditional or optional rules as if they held for every principle, against the guideline's own `no-conflicting-instructions`. Every instance:
    - "follows with specific bullets that say why they hold". `pf-state-why` asks the principle to say why it holds, not each bullet. The how-to puts the reason "in it [the statement] or in the bullet it explains", and the example's bullets give no reasons.
    - "it is sized against everything an agent always loads". `pf-always-loaded-budget` applies only to "principles that load on every task".
    - "its parts carry roles". `roles-principle-may-be-roled` is a MAY, and `standard-roled-parts` covers only a principle the cookbook adds or rewrites.
    - Fix: "follows with specific bullets, says why it holds", "when it loads on every task, it is sized against everything an agent always loads", and "a roled principle's parts carry roles so…" (or wording to the same effect).

## Checked

- The compiled doc of the folder (`cookr compile --out` to a scratch directory) matches `draft.md` byte for byte.
- `cookr roles check`: ok, 33 rules, no findings, four skills compiled.
- Every citation in `rules.md` names a claim in research.json that some verdict names. No rule cites a `-prior` claim.
- Every claim a `supported` or `new` verdict names is cited by some rule.
- Strength: the only MUST, `pf-frontmatter-complete`, cites `skills-frontmatter-required` and `json-schema-required`, both unrefuted. The one refuted claim, `claude-code-important-wont-fix`, is cited only by `exceptionless-rules-enforced-outside-text`, which is at SHOULD.
- The merges are each written at SHOULD with the union of their claims, and their build lines are dropped. Each merged-away name maps to its survivor, identically, in `renames.json` and in `artifact.json` `rule_aliases`:
    - `pf-no-copied-conventions` and `pf-text-holds-untooled-guidance` into `pf-only-what-the-agent-lacks`
    - `test-against-agent-behaviour` into `pf-bullet-for-an-observed-gap`
    - `pf-statement-before-bullets` into `pf-statement`
- `pf-brevity` no longer carries the detail clause or the Diátaxis citations. `standard-link-detail-not-copy` keeps `diataxis-explanation-absorbs`.
- The slots `bullet-sentence-form` and `principle-body-line-cap` are declared in `## Slots`, and their rules name them without fixing a value.
- Each rule's reasons follow from its cited claims:
    - the position reasons match `ifscale-earlier-bias` and `lost-in-the-middle`
    - "skimmable writing puts the key point first" matches `wtd-skimmable`
    - "the first lines of a page get the most gazes" matches `nng-first-lines-more-gazes`
- The rationale items read against the research claims, apart from the emphasis wording above.
- `meta.references` and `references.md` list only research sources, plus the redirect originals (cursor.com, developers.openai.com, the raw md025 and md043 URLs, research.trychroma.com).
- The routing's left-out rules are absent: `pf-no-domain-field`, `pf-type-field`, `standard-research-cited`, `roles-vocabulary`, `roles-every-part-roled`, `roles-four-skills` and `roles-principle-routing`. The owner list has no splits.
- Frontmatter: the `summary` is 152 characters and describes the new text. `related` adds requirement-keywords, which the intro links. `tags` and `platforms` fit.
- The how-to's FM-11 statement matches the `/lint-artifact` skill's FM-11 check ("H1 heading matches `title`").
- "front-matter" now appears only where the text describes markdownlint's behaviour. "core idea", "main point" and "meta fields" are gone.

## Rulings

- R1.1: fixed — all four groups are merged, at SHOULD with the union of their claims. The merged-away build lines are dropped and the names are mapped in `renames.json` and `rule_aliases`. `pf-brevity` drops the detail clause and `diataxis-explanation-absorbs`.
- R1.2: fixed — `standard-roled-parts` ends at "each skill compiled from it loading only the parts its task needs". The position reason reads "models under many instructions favour the earlier ones" in both rules, plus the middle-worst finding that `lost-in-the-middle` states. "The first screen is the most read" is gone, and `pf-statement` now cites `nng-first-lines-more-gazes` for "the first lines of a page get the most gazes".
- R1.3: fixed — `pf-statement` is written afresh from the routed claims. The how-to and rationale drop the one-to-three-sentence figure, and the rationale says no source fixes the length. `pf-brevity` drops "philosophical anchors, not exhaustive guides".
- R1.4: fixed — `standard-roled-parts`, its build line, and the review-focus and review-bar items now say "each part but the intro and the history".
- R1.5: fixed — the example is introduced as keeping every rule but `pf-single-title`, and it names that departure as the recorded exception the how-to gives. The how-to, the example and the review focus now say the same thing.
- R1.6: fixed — each listed rationale statement is removed or rewritten from cited claims, and every listed URL is gone from both `meta.references` and `references.md`. One rewritten sentence now overstates a refuted claim, raised above as a new finding.
- R1.7: fixed — "concise" is dropped from `pf-statement` and its build line, and "short" from `pf-bullet-list-shape` and its build line.
- R1.8: fixed — "frontmatter" is used throughout, and "front-matter" appears only where the text describes markdownlint. "Statement" replaces "core idea" and "main point", and "meta fields" is gone.

## Lint

`/lint-artifact` on adc.guideline.cookbook.authoring.principle-formatting (type guideline, guideline-formatting checks):

- PASS: FM-01 through FM-13, including FM-11 (the H1 "Principle Formatting" matches the title; the example's headings are inside a code fence) and FM-11a (links resolve), and GF-01, GF-02 and GF-03.
- WARN: GF-04, no `## Compliance` section. The checks live in "What a reviewer looks for" and "A complete review must establish".
- Summary: Pass 17, Warn 1, Fail 0 (0 errors, 1 warning). RESULT: CLEAN.
- Note: a whole-cookbook `cookr validate` fails on other artifacts' rows, none of which name principle-formatting.

lint: clean

verdict: fail

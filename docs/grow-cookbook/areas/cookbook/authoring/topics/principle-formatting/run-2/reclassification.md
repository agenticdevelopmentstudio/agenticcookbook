# principle-formatting: lossless-4 failures re-classified

Record: `<T>/lossless-4.md` (106 failures, no ids, so numbered L4.1 to L4.106 in order).
Base b4b0dac6; current artifact `<A>`; research `<A>/research/research.json`.

Classes: **a**, **b** and **c** as in the brief. Two labels mark what the brief's classes leave out:
- **n**: the sentence's content is carried by the current text. The failure is only a stale or unjudged
  verdict, a matcher artifact or an unstripped base citation. Strictly it is neither (a) nor (b), so it
  maps to (c) under the brief's default.
- **m**: a mixed sentence. Part restates a returned or replaced rule's prior text, and the rest is
  carried by a kept rule or part. Nothing is lost, but neither one `follows` entry nor one `moved`
  entry covers it. Strictly it maps to (c), since it says more than the routed rule.

The why column starts with the failure's own status: stale, unjudged, judged fail, content-words or drop.

| id | short sentence | class | routed rule (a) / why (b, c, n, m) |
|---|---|---|---|
| L4.1 | `pf-no-domain-field`: the frontmatter has no `domain` field | a | content-words: pf-no-domain-field (returned) |
| L4.2 | `pf-type-field`: `type` is `principle` | a | judged fail: pf-type-field (returned) |
| L4.3 | `pf-title-heading`: the first H1 matches the frontmatter `title` exactly | a | stale: pf-title-heading (replaced) |
| L4.4 | `pf-statement`: a concise statement paragraph of the principle's core idea, t... | a | content-words: pf-statement (replaced): concise, core idea, 1-3 sentences, right after H1 is its prior text |
| L4.5 | `pf-statement-before-bullets`: the statement comes before the bullets | n | stale: pf-statement-before-bullets merged into pf-statement, which says the statement comes before the bullets; carried |
| L4.6 | `pf-bullet-list-shape`: the list holds two to seven short items of one structure | n | drop: carried in pf-bullet-list-shape; the dropped '1' is 'one structure' matched to the wrong clause (matcher artifact) |
| L4.7 | `pf-only-what-the-agent-lacks`: the principle holds only what the agent could... | n | stale: carried by the pf-only-what-the-agent-lacks build line |
| L4.8 | `pf-no-copied-conventions`: no bullet copies a common style convention the ag... | n | unjudged: carried: pf-only-what-the-agent-lacks SHOULD NOT copy conventions the agent knows or anything a linter checks |
| L4.9 | `pf-bullet-for-a-repeated-mistake`: each bullet answers a mistake agents repe... | a | stale: pf-bullet-for-a-repeated-mistake (replaced) |
| L4.10 | `pf-brevity`: the body, without frontmatter and Change History, is concise an... | a | unjudged: pf-brevity (returned as slot); ~50 also survives as the slot setting |
| L4.11 | `pf-change-history`: the file ends with a `## Change History` table whose col... | a | content-words: pf-change-history (replaced) |
| L4.12 | `pf-history-dated`: each history row shows its version's date | n | stale: carried: 'each history entry shows its version's date' |
| L4.13 | `pf-text-holds-untooled-guidance`: the principle's text holds only guidance n... | n | stale: carried by the pf-only-what-the-agent-lacks build line ('no tool or linter checks') |
| L4.14 | `standard-roled-parts`: a principle added or rewritten gives each part a role | n | stale: carried: standard-roled-parts build line, intro/history excepted as roles-intro-history-unroled already said |
| L4.15 | `standard-research-cited`: each named rule cites the claims it stands on | a | content-words: standard-research-cited (returned) |
| L4.16 | `roles-vocabulary`: every role given is one of `rules`, `how-to`, `examples`,... | a | content-words: roles-vocabulary (returned) |
| L4.17 | `roles-every-part-roled`: every other part of a roled principle has a role, e... | a | stale: roles-every-part-roled (returned) |
| L4.18 | `roles-four-skills`: a roled principle compiles to a builder, a build-verifie... | a | content-words: roles-four-skills (returned) |
| L4.19 | `roles-principle-skill-names`: the skills of `principles/t` are `principle-t`... | a | content-words: roles-principle-skill-names (replaced) |
| L4.20 | `roles-principle-routing`: each skill has its own description and routes unde... | a | stale: roles-principle-routing (returned) |
| L4.21 | Every required frontmatter field was checked against `guide/introduction/conv... | m | stale: domain/type = pf-no-domain-field, pf-type-field (returned); required-field check carried |
| L4.22 | The first H1 was compared with the frontmatter `title`, and the body was chec... | m | stale: H1-vs-title = pf-title-heading (replaced); other-level-1 check carried |
| L4.23 | The statement was confirmed to follow the H1 directly, to hold the core idea ... | m | content-words: H1/core idea/1-3 sentences = pf-statement (replaced); before-bullets carried in pf-statement |
| L4.24 | Each bullet was read for being specific yet usable as a heuristic and for bei... | n | stale: carried: bullet-sentence-form plus slot value 'full sentence', list length/structure, order |
| L4.25 | Each bullet was weighed for whether the agent could work it out alone, whethe... | m | stale: repeated mistake = pf-bullet-for-a-repeated-mistake (replaced); work-out-alone, conventions/lint carried |
| L4.26 | The Change History was checked for being last, for its four columns, for a ro... | m | content-words: last + four columns = pf-change-history (replaced); row, date, newest-first carried |
| L4.27 | The principle's `research/` folder was checked for being present, and each na... | m | stale: citing claims = standard-research-cited (returned); research/ presence carried |
| L4.28 | For a roled principle: the role of every part, the unroled intro and history,... | m | content-words: citation, routes/hosts, four skills' names/routes are four routed rules; roles, names, keywords, placement carried |
| L4.29 | Start from the frontmatter block in `guide/introduction/conventions.md`, set ... | n | stale: how-to keeps the line; 'idea' became 'principle's subject' |
| L4.30 | Write the H1 as the frontmatter `title`, word for word, and use no other leve... | m | stale: H1 = title word for word is pf-title-heading (replaced); no other H1 carried |
| L4.31 | Write the statement first, typically in one to three sentences, as the paragr... | m | content-words: 'typically one to three sentences' = pf-statement (replaced); rest of how-to line carried |
| L4.32 | Write each bullet as a full sentence naming a concrete action, most important... | n | stale: carried: bullet-sentence-form 'in this cookbook, a full sentence', concrete action, most important first |
| L4.33 | Before adding a bullet, ask whether the agent already gets this right without... | n | stale: carried: how-to runs the task without the bullet; review asks whether the agent could work it out alone |
| L4.34 | Keep the reviewer for whether the statement holds the core idea and whether t... | m | stale: 'holds the core idea' = pf-statement prior (replaced by 'leads with most important point'); rest carried |
| L4.35 | For a roled principle, give every part but the intro and the history one role... | m | drop: 'the four skills' = roles-four-skills (returned); roles set/check carried. '4' is literal text, not a code span |
| L4.36 | Record each new version with `cookr bump <folder> --summary "<what changed>"`... | n | stale: carried: 'adds a dated entry to the change history' |
| L4.37 | Give it its required frontmatter with `type: principle`, one title, its core ... | m | content-words: type: principle = pf-type-field (returned); 'core idea first' = pf-statement (replaced); rest of intro carried |
| L4.38 | Keep it to what the agent cannot work out for itself, size it against the alw... | n | stale: carried: intro keeps first two clauses; tool-decided checks in pf-format-checks-tool-enforced |
| L4.39 | `pf-frontmatter-complete`, `pf-no-domain-field`, `pf-type-field`: Standards-p... | b | content-words: PEP 1, Astro, JSON Schema const are no research claim (R1.6); domain/type rules returned |
| L4.40 | `pf-summary-what-and-when`: The Agent Skills specification loads only a skill... | n | stale: carried via skills-metadata-at-startup; only attribution moved off the retired Agent Skills spec |
| L4.41 | The sources state this as advice, so the rule is a SHOULD. | n | stale: carried: 'The authoring guide states this as advice, so the rule is a SHOULD.' |
| L4.42 | `pf-title-heading`: Kept as written for the owner to decide. | b | stale: 'kept as written for the owner' with an empty owner list; routing replaced pf-title-heading |
| L4.43 | No outside source requires the H1 to equal the frontmatter title. | n | stale: carried: 'No source requires an H1 that repeats the frontmatter title' |
| L4.44 | With default settings MD041 accepts a front-matter title in place of an H1 wi... | b | content-words: MD041 and markdownlint custom rules are no research claim (R1.6); MD025 half carried |
| L4.45 | `pf-single-title`: Google's style guide uses one level-1 heading per page, MD... | b | drop: MD041 is no research claim (R1.6); Google, MD025 parts and SHOULD carried. '1' is level-1/h1 matcher noise |
| L4.46 | `pf-statement`: Kept as written for the owner to decide. | b | stale: 'kept as written for the owner' with an empty owner list; routing replaced pf-statement |
| L4.47 | NN/g's inverted pyramid, Microsoft's "lead with what's most important" and Go... | b | content-words: inverted pyramid, Google opening sentence, PEP 1, paragraph length: no research claim (R1.6); MS lead + SHOULD carried |
| L4.48 | `pf-statement-before-bullets`, `pf-key-guidance-first`: Models use informatio... | b | content-words: 'Microsoft first screen', 'Google opening sentence' are no research claim (R1.6); LitM and IFScale carried |
| L4.49 | The IFScale claim was only partly confirmed by the second check, and the othe... | b | stale: second-check.md records no partial confirmation of IFScale |
| L4.50 | `pf-actionable-guidance`, `pf-bullet-right-altitude`, `pf-bullet-full-sentenc... | b | drop: 'Nygard ... never for fragments' is no research claim; rest carried; 'only'/'1' are matcher noise |
| L4.51 | `pf-state-why`, `standard-research-kept`, `standard-research-cited`: Anthropi... | b | drop: 'motivation one of the hardest things to track' (adr-motivation-lost) is no research claim |
| L4.52 | The second check confirmed the Nygard claim only in part, so none of these ru... | b | content-words: second-check.md records no partial confirmation of a Nygard claim |
| L4.53 | `pf-only-what-the-agent-lacks`, `pf-no-copied-conventions`, `pf-bullet-for-a-... | n | drop: carried in pf-only-what-the-agent-lacks rationale, 'only' included; the 'only' drop is a wrong-clause match |
| L4.54 | The skill-authoring claim was only partly confirmed, and the rest is advice, ... | b | stale: second-check.md records no partial confirmation of a skill-authoring claim |
| L4.55 | `pf-brevity`, `pf-always-loaded-budget`: `pf-brevity` is kept as written for ... | b | content-words: 'kept as written for the owner' with an empty owner list; routing made pf-brevity a slot |
| L4.56 | The length evidence sets budgets, not a per-principle number: Claude Code tar... | n | stale: carried: rationale gives 200 lines, 32 KiB, attention per line, accuracy falling with count |
| L4.57 | Which figure a principle's own cap should name depends on whether principles ... | b | content-words: calls the cap 'the owner's question'; owner list empty, routing makes it the team's slot |
| L4.58 | `pf-change-history`, `pf-history-row-per-version`, `pf-history-dated`, `pf-hi... | b | content-words: 'kept as written for the owner' with an empty owner list; pf-change-history replaced |
| L4.59 | These are recommendations, so the outside evidence holds them at SHOULD. | n | stale: carried: 'These are recommendations, so the rules are SHOULD' |
| L4.60 | `pf-format-checks-tool-enforced`, `pf-text-holds-untooled-guidance`: Docs-as-... | b | stale: OpenAI lint-in-CI, AGENTS.md headings, custom rules, Vale script are no research claim (R1.6) |
| L4.61 | Several of these claims were only partly confirmed, so the rule is a SHOULD. | b | drop: second-check records one partial (claude-code-important-wont-fix), not 'several' |
| L4.62 | `standard-roled-parts`, `roles-principle-may-be-roled`, `roles-four-skills`, ... | b | content-words: evaluator-optimizer has no claim; Agent Skills spec retired (R1.6); roles-four-skills returned |
| L4.63 | `standard-named-rules`: Headed bullets are easier for an agent to follow than... | b | stale: 'Cursor splits large rules into composable ones' is no research claim (only <500 lines is) |
| L4.64 | `standard-one-source-per-topic`, `standard-link-detail-not-copy`: When two in... | n | stale: carried: contradiction, reference-not-copy, Diataxis instruction in its own place |
| L4.65 | `roles-intro-history-unroled`: The main point comes first and reaches every r... | n | stale: carried: rule says intro holds the statement every skill gets; history-for-people rationale kept |
| L4.66 | `roles-vocabulary`, `roles-every-part-roled`, `roles-principle-skill-names`, ... | b | content-words: 'kept as written for the owner' with an empty owner list; three returned, one replaced |
| L4.67 | They are the cookbook's own role mechanics, and no outside source bears on them. | b | content-words: says no source bears on four routed rules; no claim, false now for roles-principle-skill-names |
| L4.68 | [Inverted Pyramid: Writing for Comprehension](https://www.nngroup.com/article... | b | content-words: reference: NN/g Inverted Pyramid is not a research source (R1.6) |
| L4.69 | [PEP 1](https://raw.githubusercontent.com/python/peps/main/peps/pep-0001.rst)... | b | content-words: reference: PEP 1 is not a research source (R1.6) |
| L4.70 | markdownlint: [MD041](https://raw.githubusercontent.com/DavidAnson/markdownli... | b | judged fail: reference: MD041, MD013, Custom Rules are not research sources (R1.6); MD025, MD043 kept |
| L4.71 | Vale: [metric](https://vale.sh/docs/checks/metric), [occurrence](https://vale... | b | stale: reference: Vale metric/occurrence/script pages are not research sources; Vale Styles kept |
| L4.72 | JSON Schema: [object](https://json-schema.org/understanding-json-schema/refer... | b | judged fail: reference: JSON Schema const is not a research source; object kept, enum added |
| L4.73 | [Content collections](https://docs.astro.build/en/guides/content-collections/... | b | content-words: reference: Astro Content collections is not a research source (R1.6) |
| L4.74 | [Building effective agents](https://www.anthropic.com/engineering/building-ef... | b | judged fail: reference: Building effective agents is not a research source; Effective context engineering kept |
| L4.75 | [Adding repository custom instructions for GitHub Copilot](https://docs.githu... | b | content-words: reference: GitHub Copilot custom instructions is not a research source (R1.6) |
| L4.76 | Google: [Headings and titles](https://developers.google.com/style/headings), ... | b | content-words: reference: Google Paragraphs is not a research source; Headings and titles kept |
| L4.77 | Microsoft: [Top 10 tips for Microsoft style and voice](https://learn.microsof... | b | judged fail: reference: Microsoft Scannable content is not a research source; Top 10 tips and Lists kept |
| L4.78 | **pf-frontmatter-complete**: All required meta fields (the frontmatter of the... | n | content-words: MUST and every required field carried; misses are old claim ids left unstripped (citation defect) |
| L4.79 | **pf-single-title**: A principle SHOULD have exactly one level-1 heading, the... | n | stale: carried in merged pf-single-title, front-matter title counted per MD025 |
| L4.80 | **pf-statement-before-bullets**: A principle SHOULD put its statement before ... | n | stale: carried in pf-statement: before bullets, first lines most read, start of context best |
| L4.81 | **pf-key-guidance-first**: A principle SHOULD put the bullets that matter mos... | n | stale: rule carried; 'first screen most read' now in pf-statement as 'first lines get most gazes' |
| L4.82 | **pf-actionable-guidance**: When the statement alone is not self-evident in p... | n | stale: carried near verbatim in pf-actionable-guidance |
| L4.83 | **pf-bullet-list-shape**: The list of bullets SHOULD hold two to seven short ... | n | drop: carried; '1' is 'one structure' matched to the wrong clause; old citation unstripped |
| L4.84 | **pf-only-what-the-agent-lacks**: A principle SHOULD hold only what the agent... | n | stale: carried in pf-only-what-the-agent-lacks |
| L4.85 | **pf-no-copied-conventions**: A principle SHOULD NOT copy in common style con... | n | unjudged: carried: pf-only-what-the-agent-lacks SHOULD NOT clause |
| L4.86 | **pf-always-loaded-budget**: Principles that load on every task SHOULD be siz... | n | stale: verbatim apart from the citation; fails only because the base citation is not stripped |
| L4.87 | **pf-history-row-per-version**: The Change History SHOULD have a row for ever... | n | stale: carried: 'an entry (a row, in a table) for every version' |
| L4.88 | **pf-history-dated**: Each Change History row SHOULD show its version's date.... | n | stale: carried: 'Each change history entry SHOULD show its version's date' |
| L4.89 | **pf-history-newest-first**: The Change History SHOULD list the latest versio... | n | stale: verbatim apart from case and citation; fails only because the base citation is not stripped |
| L4.90 | **pf-format-checks-tool-enforced**: Each format check a script can decide (th... | m | stale: 'H1 against the front-matter title' = pf-title-heading (replaced); rest of the check list carried |
| L4.91 | **pf-text-holds-untooled-guidance**: A principle's text SHOULD hold only the ... | n | unjudged: carried across pf-only-what-the-agent-lacks, its rationale and pf-format-checks-tool-enforced |
| L4.92 | **standard-roled-parts**: A principle the cookbook adds or rewrites SHOULD gi... | m | content-words: 'builder, reviewer and their two verifiers' = roles-four-skills (returned); rest carried |
| L4.93 | **standard-named-rules**: Each rule of a roled principle SHOULD be its own bu... | n | stale: verbatim apart from the citation; fails only because the base citation is not stripped |
| L4.94 | A missing required frontmatter field, a `domain` field, or a `type` other tha... | m | stale: domain and type = pf-no-domain-field, pf-type-field (returned); missing-field carried |
| L4.95 | A `summary` that names the topic but not when the principle applies | n | stale: carried: 'names the subject but not when the principle applies' |
| L4.96 | An H1 that differs from the frontmatter `title`, a second level-1 heading, or... | m | stale: H1 differs from title = pf-title-heading (replaced); second H1, heading before title carried |
| L4.97 | A body that does not open with the statement, or a statement that is not the ... | m | content-words: 'not the core idea', 'one to three sentences' = pf-statement (replaced); open-with-statement carried |
| L4.98 | Bullets placed before the statement, or the most important bullets buried bel... | n | stale: carried in two reviewer lines |
| L4.99 | Bullets that are vague platitudes or brittle hard-coded steps, bullets that a... | n | drop: carried: fragments via bullet-sentence-form + slot value; '1' is 'one structure' matcher noise |
| L4.100 | Text the agent already knows: copied style conventions, lint rules, or bullet... | m | stale: 'no mistake agents make' = pf-bullet-for-a-repeated-mistake (replaced); conventions, lint rules carried |
| L4.101 | A body past ~50 lines, or principles whose always-loaded total is not weighed... | n | drop: carried: '(in this cookbook, ~50 lines)'; the 50 sits in a parenthesis the matcher skipped |
| L4.102 | Detailed guidance copied in from a guideline instead of linked, or the same g... | n | stale: carried in the reviewer line |
| L4.103 | A Change History that is not last, lacks the Version, Date, Author and Summar... | m | content-words: not last, four columns = pf-change-history (replaced); skips, date, oldest-first carried |
| L4.104 | A check a script can decide left to prose or to the reviewer, or principle te... | n | stale: carried: reviewer lines on scripts left to prose and text a tool can check |
| L4.105 | Research missing from the principle's `research/` folder, or a named rule tha... | m | stale: 'named rule that cites no claim' = standard-research-cited (returned); research/ presence carried |
| L4.106 | In a roled principle: a part with no role or an unknown role, an intro or his... | m | content-words: unknown role, no claim, routes/hosts, names/routes = 5 routed rules; rest carried |

## Counts

- (a): 13
- (b): 31
- (c), strictly a genuine loss of content: 0
- n, content carried and failure only stale/unjudged/matcher/citation: 41
- m, a routed rule's prior text plus carried content: 21
- Under the brief's strict default (n and m fall to (c)): a 13, b 31, c 62
- The failures' own status: content-words 33, drop 10, judged fail 5, stale 54, unjudged 4

## Three (b) sentences, verbatim

- L4.42: "`pf-title-heading`: Kept as written for the owner to decide."
- L4.49: "The IFScale claim was only partly confirmed by the second check, and the others are advice, so both rules are SHOULD."
- L4.69: "[PEP 1](https://raw.githubusercontent.com/python/peps/main/peps/pep-0001.rst), Python Software Foundation"

## Known cookr defects (apart from the classes)

- A rule name inside a code span lending a number or negation (9e51bece): none found. L4.35's '4' is the
  literal word 'four' in 'the four skills'.
- A citation not stripped (63b488e8 family): base rule sentences keep their old `(claim: ...)` ids, which
  are not in research.json, so they count as missing content words. They alone decide L4.78, L4.83, L4.86, L4.89, L4.93.
- Other matcher artifacts, not on the brief's list: the number word 'one' read as 1 against the wrong clause (L4.6, L4.45, L4.50, L4.51, L4.83, L4.99, L4.105); 'only' matched to the wrong clause (L4.50, L4.53, L4.61); a number inside a parenthesis skipped (L4.101).

## Void verdict

The test: "a stop is void only if none of its deciding failures is (c), counting (b) as genuine unless
the rules route it."

**Not void.** 31 failures are (b), and no rule routes them. The eight rules route
returned and replaced rules, not rationale or reference sentences whose source has no claim, and not
'kept for the owner' or 'partly confirmed' text. So each (b) counts as genuine, and that alone keeps the
stop. Strictly, the n and m rows also fall to (c). On content alone, though, no sentence loses a
supported number, keyword, condition or item. Every substantive loss traces to a routed rule or to
evidence that research.json does not hold.

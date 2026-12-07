# Review: guideline-formatting

## Findings

- rules.md, `consistent-requirement-style` (new this round) and `gf-structured-guidance` (changed this round): two rules require the same practice. One says "A guideline MUST write its requirements in one consistent style". The other says "A guideline SHOULD make its key rules easy to identify by keeping the style of its requirements the same throughout". A consistent style and a style kept the same throughout are one practice. The W3C quotes behind both come from the same Requirement 07: w3c-consistent-requirement-style says "Use a consistent style for conformance requirements…", and w3c-stick-to-style, the technique under it, says "Whatever descriptive style is chosen, stick to it." Leaving the practice in two rules at two strengths breaks criterion 5 (an unmerged overlap). The same split repeats in three other places: the build bar's two `Requirement style` lines (`consistent-requirement-style`: "one consistent style"; `gf-structured-guidance`: "the requirement style stays the same throughout"), the rationale's "Rules are told apart from everything else" bullet ("keeping the style throughout is advice … the rule that asks for both stands at SHOULD"), and the reviewer's "Requirements in no consistent style" item. **Fix:** keep the style practice only in `consistent-requirement-style` at MUST, which already requires one consistent style (a consistent style is by definition the same throughout). Reduce `gf-structured-guidance` to the practice it holds by its alias `key-rules-identifiable`: "A guideline SHOULD make its key rules easy to identify (claims: agree-key-recommendations-identifiable, w3c-rfc-keywords-easy-to-spot)". Change its build-bar line to "each key rule is easy to pick out". In the rationale bullet, drop the "keeping the style throughout is advice" half, and name w3c-stick-to-style and w3c-differentiate-requirements there as the reasons for the MUST style rule. A rule cannot cite them, because w3c-stick-to-style is advice and would lower the MUST.
- what-a-reviewer-looks-for.md, two checks added this round restate no rule. The intro says "The reviewer and build parts restate the rules as checks", so each of these is a check with no normative source:
  - "A build bar that misses the line for a rule, has two lines for one rule, or has a line naming something that is not a rule." No rule in `## Rules` asks for one build-bar line per rule. `test-assertion-per-rule` asks only that each rule have a test assertion, so it covers "misses the line for a rule" at most. "Two lines for one rule" and "a line naming something that is not a rule" are cookr mechanics that only the how-to's "Write the build bar from the rules" describes.
  - In the citation item, "a citation before its end". `gf-rule-cites-research` asks only for an explicit link to the claims, not where it sits. Its position is the how-to's "Cite at the end" convention, which `cookr roles check` enforces.

  **Fix:** remove the build-bar item, and the words "a citation before its end", from the reviewer. Record lossless entries L2.28 and L2.29 as moved to `how-to-keep-the-rules`, whose "Cite at the end", "Write the build bar from the rules" and "Let the tools check it" bullets already carry both points. The other option is to keep the checks and phrase them as the cookbook's tool checks reported under `check-guidelines-automatically`.

## Checked

- The live folder agrees with draft.md. `cookr roles check cookbook/guidelines/cookbook/authoring/guideline-formatting` returns ok with 53 rules (52 last round, plus `consistent-requirement-style`) and no findings. The new rule is in rules.md, in the review bar's MUST line and in the build bar.
- `consistent-requirement-style` is right to be a MUST. w3c-consistent-requirement-style has trust 87, its basis is "a requirement of the QA Framework, not a good practice", and its quote is verbatim from Requirement 07. second-check.md does not list it as refuted. The verdict on `gf-structured-guidance` names it. It is a new rule, not an alias, so leaving renames.json and `rule_aliases` unchanged is right.
- The intro's added words ("with an RFC 2119 keyword", "recommended SHOULD rule") match `gf-rfc-keywords` and the conformance statement. The summary (159 characters), `tags` and `related` still fit the text.
- The how-to's new and changed bullets are informative and use no requirement keyword:
  - "Keep the research in the folder" matches guide/introduction/conventions.md (Research): the research.json/research.md shape, every cited claim named by a verdict, and research-exempt.json.
  - The skill-routing sentence added to "Lay out the parts in order" describes `conv-four-skills`, which was returned to the team, as this cookbook's practice and links conventions.md for the rest. It reads as a description, not a rule.
  - "Cite at the end", "Write the build bar from the rules" and "Record each version" match what cookr does.
- Rationale, "The summary comes first": the added "placing important words near the beginning so they are easy to spot" is what ms-lead-with-most-important quotes. The base's "first screen is most likely to be read" reason has no claim behind it in research.json.
- Every lossless.json drop for L2.12 and L2.22 to L2.27 was checked against the research:
  - No claim in research.json or research.md mentions WCAG, and none describes test assertions as "measurable or testable statements" (L2.12).
  - The claim-record fields, the verdict values and the unsupported-rule procedure are in guide/introduction/conventions.md (lines 186–201) and in adc.guideline.researching.evidence.research-results-document, both of which the scope links (L2.22–L2.24).
  - The triggers sentence (L2.5) belongs to `gf-triggers-field`, which routing.md returns to the team.
- lossless.json L2.3 now lists `gf-triggers-field` under `follows`, a rule routing.md returns to the team. Criterion 5 says its absence is never a finding.

## Rulings

- L2.1: fixed — the how-to's "Keep the research in the folder" now carries research.json and research.md in their documented shape, with every claim a rule cites named by a verdict.
- L2.2: fixed — the review bar's MUST line now names `gf-summary-statement`, `consistent-requirement-style` (which carries gf-structured-guidance's old MUST), `keywords-impose-no-method` and `released-versions-immutable`. The rest of the base list is followed through routed or returned rules. The author's dispute on L2.2 is accepted.
- L2.3: fixed — the entry now lists `gf-triggers-field` under `follows`. routing.md returns that rule to the team, so under criterion 5 its absence from the review bar is never a finding.
- L2.4: fixed — "Write the build bar from the rules" now carries "exactly one line per named rule and no other line naming anything else".
- L2.5: fixed — dropped with a reason the routing bears out: it restates `gf-triggers-field`, which was returned to the team, and "or [] when none fits" goes beyond even that rule's prior text.
- L2.6: fixed — "Cite at the end" now says every id a rule cites is a claim in research/research.json named by some verdict.
- L2.7: fixed — the same how-to bullet as L2.4 carries it.
- L2.8: fixed — "Record each version" now says `cookr bump` writes the version and the `modified` date and adds a dated entry with a summary a reader can follow.
- L2.9: fixed — the entry now moves to `gf-summary-statement` as well as the intro, and the intro names the RFC 2119 keyword.
- L2.10: fixed — the research-exempt.json exception is carried by "Keep the research in the folder", and the role half by "Lay out the parts in order".
- L2.11: fixed — the reason is revised to the one ms-lead-with-most-important quotes ("so they're easy to spot"). No claim supports the "first screen" reason.
- L2.12: fixed — dropped with a reason the research bears out: no WCAG source or "measurable or testable statements" quote is in research.json. Its NASA, IOM and W3C test-assertion halves are carried.
- L2.13: fixed — the MUST is restored as `consistent-requirement-style` on w3c-consistent-requirement-style. The author's dispute is accepted on the strength and on the need for a new rule, since `rule_aliases` maps the SHOULD `key-rules-identifiable` onto `gf-structured-guidance`. The overlap the split leaves is new finding 1.
- L2.14: fixed — the how-to now says the intro, which holds the summary statement, goes to every skill. The rest follows `conv-four-skills`, which was returned to the team.
- L2.15: fixed — a follows entry that names `conv-four-skills`, which was returned to the team, for the "goes to" column. `gf-roled-parts` and `gf-named-rules` carry the rest.
- L2.16: fixed — the "goes to" column follows `conv-four-skills` (returned), and the how-to links conventions.md for it. The role is carried by `gf-roled-parts`.
- L2.17: fixed — as L2.16.
- L2.18: fixed — as L2.16.
- L2.19: fixed — as L2.16. "Exactly one line per named rule and no line naming anything else" is now in the how-to's build-bar bullet.
- L2.20: fixed — the how-to now says the rationale and references go to each skill's references rather than its body.
- L2.21: fixed — the how-to now says the history goes to no skill.
- L2.22: fixed — dropped with a reason the sources bear out. The claim-record fields are in conventions.md (Research) and in research-results-document, which the scope links, and `link-instead-of-repeating` keeps them out of this guideline.
- L2.23: fixed — dropped on the same grounds. Its verdict clause is carried informatively by "Cite at the end" and "Keep the research in the folder".
- L2.24: fixed — dropped as process. conventions.md and rule-ownership-and-strength hold it, and the scope links both.
- L2.25: fixed — "Keep the research in the folder" now carries the research-exempt.json exception.
- L2.26: fixed — dropped with a reason the routing bears out: `gf-rule-cites-research` was replaced from agree-explicit-evidence-link and iom-evidence-and-gaps, which allow no exception for a guideline without research. The exemption is carried by the how-to.
- L2.27: fixed — dropped as cookr mechanics. The unroled half is `conv-legacy-keeps-working`, which was returned to the team, and the roled half is carried by `gf-named-rules` and "Group a long rules part".
- L2.28: fixed — the citation check now names "a cited claim that no verdict names". The "citation before its end" half it added is new finding 2, which moves it to the how-to.
- L2.29: fixed — the text is carried. Its placement in the reviewer is new finding 2, which moves it to the how-to's build-bar bullet.

Disputes (disputes.md):
- R1.2 (#36): ruled in review-2 (disputed-accepted). Unchanged.
- L2.13: accepted. w3c-consistent-requirement-style is a W3C requirement (trust 87, "not a good practice"), so it supports a MUST. The alias of `key-rules-identifiable` (SHOULD) onto `gf-structured-guidance` means the MUST needs a rule of its own. The overlap the split leaves is new finding 1.
- L2.2: accepted. The review bar's MUST line now names `consistent-requirement-style`, which carries the base list's `gf-structured-guidance` MUST.

## Lint

/lint-artifact v2.0.2 ran read-only on the guideline folder with the cookr command given above. It compiled the folder to the scratchpad and ran `cookr validate`, which ended "Validation passed." Pass 16, Warn 1, Fail 0. RESULT: CLEAN.
- FM-01 to FM-13 pass, FM-11a included.
- GF-01 to GF-03 pass.
- GF-04 is a WARN, not an error: there is no `## Compliance` section. The review bar and build bar stand in its place, and `gf-compliance-section` was returned to the team.

lint: clean

verdict: fail

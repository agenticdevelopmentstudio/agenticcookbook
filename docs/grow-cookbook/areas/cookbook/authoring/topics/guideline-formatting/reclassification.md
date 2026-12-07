# Re-classification: guideline-formatting, lossless-3 (L3.1 to L3.102)

Deciding record: `<T>/lossless-3.md` (102 failures, run JSON `<T>/lossless-run.json`, base b37bf7e8).

## Basis

- **Routed in this run** (routing.md, cross-checked with the run JSON and research.json verdicts):
  - returned (left out): no-domain-field, gf-type-field, conv-roled-artifact-complete, conv-no-roles-under-reviewing, conv-four-skills, conv-skill-names, conv-legacy-keeps-working, gf-compliance-section, gf-triggers-field.
  - slot (old value "returns as the team's setting"; the run JSON lists gf-research-folder under `returned`, so these count as returned): gf-frontmatter-complete, gf-research-folder, gf-change-history.
  - replaced (contradicted): gf-title-heading, gf-rfc-keywords, gf-named-rules, gf-roled-parts, conv-role-values, gf-rule-cites-research.
  - The pre-fix run JSON's `returned` list misses no-domain-field, gf-type-field, conv-no-roles-under-reviewing and conv-legacy-keeps-working. routing.md has them.
  - Renamed or merged only, so **not** routed: conv-named-rules, conv-roled-parts, conv-research-cited, conformance-and-scope-statement, key-rules-identifiable, mark-normative-and-informative.
- **"Prior text"** means the routed rule's `-prior` quote in research.json, which is the same as routing.md's "prior text". Three quotes stop short of the base rule:
  - `gf-roled-parts-prior` leaves out the role table (with its build-bar row).
  - `gf-research-folder-prior` leaves out paragraph 2 (the claim record fields, verdicts, "every claim a rule cites MUST be named by a verdict", owner-decides) and the Applies-when.
  - `gf-rule-cites-research-prior` leaves out the code example and the Applies-when.

  Sentences that restate only those leftover parts are marked **quote-scope**. They are (c) under a strict reading, and they would become (a) only if `follows` compared against the whole base rule.
- **"restored r4"** means review-4 ruled the entry "fixed": the round-4 draft (the current artifact) carries it. These were still genuine losses when the round-3 record was written, so they count as (c) for the stop.
- **Defect tags:**
  - **D-cite**: a routed rule's citation was not stripped (fixed in adtoolkit 63b488e8).
  - **D-span**: a rule name inside a code span lends a number or negation (fixed in 9e51bece).

## Table

| id | short sentence | class | routed rule (a) / why (b, c) |
|---|---|---|---|
| L3.1 | `gf-summary-statement`: a summary statement appears immediately after the H1. | c | Bar line of the kept gf-summary-statement; restored r4. Review-4 finding 1 says its "H1" wording must move to the how-to. |
| L3.2 | `summary-complete-in-itself`: the summary is a concise overview… | c | Bar line of a kept rule; restored r4. |
| L3.3 | `stable-rule-identifiers`: rule names are unchanged across revisions. | c | Bar line of a kept rule; restored r4. |
| L3.4 | `gf-roled-parts`: every part but intro/history has a role… four required roles… | a | gf-roled-parts (replaced). Its prior quote holds the role per part, the four required roles and no routes/hosts. |
| L3.5 | `conv-roled-parts`: each part is labelled with the form of documentation… | c | conv-roled-parts was only renamed into gf-roled-parts, not routed; restored r4. |
| L3.6 | `conv-four-skills`: a roled artifact compiles to the builder, build-verifier… | a | conv-four-skills (returned). D-span (number 4 from `conv-rationale-to-references`). |
| L3.7 | `conv-skill-names`: compiled skills named as documented, no two share a name. | a | conv-skill-names (returned). |
| L3.8 | `conv-legacy-keeps-working`: unroled compile as before, research-exempt.json | a | conv-legacy-keeps-working (returned). |
| L3.9 | `gf-change-history`: file ends with a Change History table, four columns | a | gf-change-history (slot; the old value is returned). |
| L3.10 | Every MUST rule is kept, with no exception: (20 names) | c | A list over many rules. It names kept MUSTs (gf-summary-statement, keywords-impose-no-method, released-versions-immutable), so `follows` cannot cover it. Every difference is explained by routing or strength. Partly D-span. |
| L3.11 | Every SHOULD rule is kept, or the review says why not: (38 names) | c | Same as L3.10: mostly kept, renamed or merged rules, not one routed rule. D-span (`scope-at-beginning`, `gf-rfc-keywords`). |
| L3.12 | Every MAY rule that is taken is kept as written: `gf-compliance-section` | a | gf-compliance-section (returned). |
| L3.13 | The build bar has exactly one line per named rule and no other line… | c | quote-scope: the build-bar row of the gf-roled-parts table, outside its prior quote. R1.4 ("no rule requires a build bar") is not a routing. |
| L3.14 | A change history row: | a | gf-change-history (slot): a lead-in to the old table value. Open in review-4: retarget to `examples`. |
| L3.15 | **Start from the frontmatter.** … new UUID as its `id`, and leave `domain` out. | c | type/domain/fields are routed, but "give the artifact a new UUID as its `id`" is in no routed prior text, and the current how-to drops it. |
| L3.16 | Leave `approved-by` and `approved-date` as `""` until approval stamps them. | c | These fields are not in the gf-frontmatter-complete old value (the slot list). No routing covers them; review-4's acceptance is wrong. |
| L3.17 | **Write the H1 and the summary next.** Copy the title into the H1… | c | Beyond gf-title-heading: the summary practice of kept rules; restored r4. |
| L3.18 | **Say what conforming means, and what the guideline covers.** … | c | Kept conformance and scope rules; restored r4. |
| L3.19 | `cookr roles set` gives each a role after `cookr convert`; intro/history none | c | Beyond conv-role-values: the `cookr roles set`/`convert` workflow; restored r4. |
| L3.20 | **Write one rule to a bullet.** kebab-case, one RFC 2119 keyword, citation | c | Spans three replaced rules plus the kept one-requirement-per-rule; restored r4. |
| L3.21 | **Choose the keyword from the evidence.** weakest claim; must→MUST… | c | No routed rule; owner-list is empty. The mapping (must→MUST, partly→SHOULD) is only linked away. |
| L3.22 | Every id is a claim in `research/research.json` that some verdict names. | c | The id-is-a-claim part follows gf-rule-cites-research. "Some verdict names" sits in gf-research-folder paragraph 2: quote-scope. |
| L3.23 | **Indent what continues a rule.** … | c | In no routed prior text. Review-4 rejected the dispute, and the text is still missing in r4. |
| L3.24 | **Keep names once they ship.** … | c | Kept naming rules; restored r4. Review-4 finding 5 flags its wording. |
| L3.25 | **Let the tools check it.** `cookr roles check` … `cookr validate` … | c | Tool description beyond any routed rule; restored r4. |
| L3.26 | **Frontmatter is the document's metadata…** RFC 7322 … xml2rfc v3 … | b | xml2rfc v3 / `rfc7991-front-matter-metadata` is no claim; the RFC 7322 part is carried. |
| L3.27 | JSON Schema `required`, `additionalProperties`, `enum`; remark-lint… | b | `enum` and remark-lint are no claims; required/additionalProperties are carried; `domain` was returned. |
| L3.28 | **A reader is told what conforming means…** W3C QA conformance/scope | c | Claims exist; restored r4. |
| L3.29 | **Rules are told apart from everything else.** W3C consistent style | c | Claims exist; restored r4. |
| L3.30 | Microsoft discrete components, Google list structure, 2 to 7 items | c | Claims exist; restored r4. |
| L3.31 | Diátaxis reference consistent; AGREE II key recommendations identifiable | c | Claims exist; restored r4. |
| L3.32 | **Keywords are a tool, not decoration.** RFC 2119 care, sparingly, no method | c | Claims exist; restored r4. |
| L3.33 | The cookbook's own rule … bold or uppercase, is kept for the owner… | b | Owner-kept text, but owner-list.md has no split. gf-rfc-keywords was replaced; the W3C part is carried. |
| L3.34 | WCAG number+short name, xml2rfc anchors, Vale scopes | b | WCAG, RFC 7991 and Vale scopes are no claims in research.json. |
| L3.35 | W3C MoS don't break links … OWASP ASVS positional identifiers… | b | ASVS is not a research source; the MoS part is carried (`mos-keep-anchors-across-versions`). |
| L3.36 | **A rule is worded so compliance can be judged…** … and WCAG testable SC | b | The WCAG clause is no claim and is dropped in r4. The rest is carried, though review-4 finding 7 says the W3C "measurable" clause also rests on no claim. |
| L3.37 | **Each rule carries its reasons and its evidence…** NASA/IOM/AGREE | c | Claims exist; restored r4. |
| L3.38 | Diátaxis keeps explanation bounded … Martin Fowler reads normative text… | b | Fowler is not a research source; the Diátaxis part and rules-only-requirements are carried. |
| L3.39 | **Normative and informative are labelled.** … as WCAG 2.2 treats… | b | WCAG 2.2 is no claim; the W3C, MoS and RFC 7322 parts are carried. |
| L3.40 | **One topic, one place.** GOV.UK … Diátaxis how-to links … | b | GOV.UK and `diataxis-how-to-link-out` are no claims; the Diátaxis reference part is carried. |
| L3.41 | **Versions are fixed once released…** SemVer forbids modifying… | c | Claim exists; restored r4. |
| L3.42 | W3C Process substantive changes … status section explain/link… | b | The status-section clause (`w3c-process-status-explains-changes`) is no claim; the substantive-changes part is carried. |
| L3.43 | Keep a Changelog: entry per version, latest first, date, commit diffs | c | Claims exist; restored r4. |
| L3.44 | **Structure is checked like code.** WtD; Astro; MD043; Vale existence | b | Astro and Vale existence are no claims; WtD and MD043 are carried. |
| L3.45 | **Questions left to the owner.** Whether gf-research-folder… stay MUST… | b | Owner-kept questions with an empty owner list; routing.md settles them. |
| L3.46 | [Clinical Practice Guidelines We Can Trust, Chapter 5…](nationalacademies) | b | A dropped source: research uses the USPSTF sheet (the NAP fetch failed with a 403). |
| L3.47 | [Clinical Practice Guidelines We Can Trust, Chapter 1…](nationalacademies) | b | A dropped source, as for L3.46. |
| L3.48 | [Documentation style guide](GOV.UK) | b | Not a research source. |
| L3.49 | [markdownlint Custom Rules (doc/CustomRules.md)] | b | Not a research source; research holds markdownlint's README and Rules.md. |
| L3.50 | [remark-lint-frontmatter-schema] | b | Not a research source. |
| L3.51 | [Content collections](docs.astro.build) | b | Not a research source. |
| L3.52 | [OWASP ASVS (README)] | b | Not a research source. |
| L3.53 | [RFC 7991: The "xml2rfc" Version 3 Vocabulary] | b | Not a research source. |
| L3.54 | [WCAG 2.2](w3.org/TR/WCAG22) | b | Not a research source. |
| L3.55 | [Standards Speak](martinfowler.com) | b | Not a research source. |
| L3.56 | **gf-frontmatter-complete**: All required meta fields … MUST be present… | a | gf-frontmatter-complete (slot): the old value is the prior quote word for word. D-cite. |
| L3.57 | **gf-type-field**: The `type` field MUST be `guideline`. | a | gf-type-field (returned). D-cite. |
| L3.58 | **Applies when:** always. (claim: gf-title-heading-prior) | a | gf-title-heading (replaced); its quote includes Applies-when. D-cite. |
| L3.59 | **gf-summary-statement**: … MUST appear immediately after the H1 heading… | c | A kept rule. "After the H1 heading" became "directly under its title", a change no routing makes. |
| L3.60 | **summary-complete-in-itself**: … SHOULD be complete in itself… | c | A kept rule; restored r4. |
| L3.61 | **conformance-and-scope-statement**: SHOULD include a statement… | c | Renamed, not routed. Content carried at MUST: a strength change only, which only a judge could clear. |
| L3.62 | **gf-structured-guidance**: The guideline MUST write its requirements… | c | A weakened keyword (MUST→SHOULD) on a supported, unrouted rule. |
| L3.63 | **normative-keywords-only-where-required**: SHOULD … interoperation/harm | c | Kept rule. Lost conditions: "with care and sparingly", "for interoperation or to limit harmful behaviour". |
| L3.64 | **gf-named-rules**: Every bullet in a `rules` part MUST be a named rule… | a | gf-named-rules (replaced). D-cite (its citations are no claims). |
| L3.65 | **one-requirement-per-rule**: A rule SHOULD express only one thought. | c | A kept rule; restored r4. |
| L3.66 | **no-positional-rule-identifiers**: SHOULD NOT be identified by position. | b | The rule text is carried. The only uncarried content is the ASVS citations, which are no claims. |
| L3.67 | What each role holds (`…/indexing` is a worked example…): | c | quote-scope: the gf-roled-parts table lead-in and worked-example path, outside the prior quote. |
| L3.68 | \| `build-bar` \| … exactly one line per named rule … \| build-verifier \| | c | quote-scope: the build-bar row, outside gf-roled-parts-prior; not in conv-four-skills either. |
| L3.69 | \| none (`history`) \| the change history \| none \| | a | conv-role-values (replaced): "the intro and the history never carry one"; "goes to none" follows conv-four-skills. Needs both rules. |
| L3.70 | **conv-roled-parts**: Each part SHOULD be labelled with the form… | c | Merged into gf-roled-parts, not routed; restored r4. |
| L3.71 | **mark-normative-and-informative**: SHOULD clearly distinguish… | c | Merged into informative-part-says-so, not routed; restored r4. |
| L3.72 | **examples-are-non-normative**: SHOULD NOT make any example, diagram or note… | c | A kept rule. Its content went into notes-and-figures-non-normative, which review-4 finding 2 makes drop "example". Open. |
| L3.73 | `cookr validate` lists what is wrong. (claim: conv-roled-artifact-complete-prior) | a | conv-roled-artifact-complete (returned). D-cite. |
| L3.74 | An artifact with no role is compiled as it always was. (conv-role-values-prior) | a | conv-role-values (replaced). D-cite. |
| L3.75 | **conv-no-roles-under-reviewing**: Roles MUST be placed as follows… | a | conv-no-roles-under-reviewing (returned in routing.md; missing from the pre-fix run JSON). D-cite. |
| L3.76 | (claim: conv-four-skills-prior) | a | conv-four-skills (returned): a citation residue. D-cite. |
| L3.77 | Two artifacts whose skills would share a name … are refused… | a | conv-skill-names (returned). D-cite. |
| L3.78 | **conv-legacy-keeps-working**: The cookbook MUST keep this true… | a | conv-legacy-keeps-working (returned). D-cite. |
| L3.79 | Each claim in `research.json`'s `claims` list is the per-claim record: … | c | quote-scope: gf-research-folder paragraph 2, outside the slot's old value; the research-results-document link does not route it. |
| L3.80 | The `verdicts` list gives each rule checked a verdict… MUST be named… | c | quote-scope: gf-research-folder paragraph 2. |
| L3.81 | A rule the research cannot support is recorded as a claim itself… | c | quote-scope: gf-research-folder paragraph 2 (owner-decides mechanics). |
| L3.82 | **Applies when:** always, unless … `cookbook/research-exempt.json`… | c | quote-scope: gf-research-folder Applies-when, outside the quote. The exemption matches conv-legacy-keeps-working only in part. D-cite. |
| L3.83 | In a roled guideline the named rules are its `rules` parts' bullets… | c | quote-scope: gf-rule-cites-research Applies-when, outside the quote. D-cite; D-span (`scope-states-facts`). |
| L3.84 | **conv-one-source-per-topic**: SHOULD NOT duplicate what existing docs say. | c | A kept rule. Carried in r4, but review-4 finding 3 (overlap) forces a move. Open. |
| L3.85 | **link-instead-of-repeating**: SHOULD link … rather than contain it. | c | A kept rule; restored r4. |
| L3.86 | **gf-change-history**: The file MUST end with a `## Change History`… | a | gf-change-history (slot old value, word for word). D-cite. |
| L3.87 | **change-history-not-commit-log**: SHOULD NOT be a commit-log diff. | c | A kept rule; restored r4. Review-4 finding 4 flags the "never" it added. |
| L3.88 | **released-versions-immutable**: … MUST NOT be modified. | c | A kept rule; restored r4. |
| L3.89 | **Applies when:** … compliance check definitions. (gf-compliance-section-prior) | a | gf-compliance-section (returned). D-cite. |
| L3.90 | **Applies when:** always. (claim: gf-triggers-field-prior) | a | gf-triggers-field (returned). D-cite. |
| L3.91 | Frontmatter missing a required field, carrying `domain`, `type`, `triggers`… | a | gf-frontmatter-complete (slot), no-domain-field, gf-type-field and gf-triggers-field (all returned). Needs four `follows`. |
| L3.92 | A summary that is not directly under the H1, needs the body, buries… | c | Kept summary rules; restored r4 (finding 1: H1 vs title). |
| L3.93 | Requirements in no consistent style, unbroken prose, mixed lists… | c | Kept rules; restored r4. |
| L3.94 | A bullet in a `rules` part that has no kebab-case name, no RFC 2119 keyword… | a | gf-named-rules (replaced): the prior quote holds the kebab-name, the keyword and the unique name. This matches review-4 finding 6. |
| L3.95 | A rule that states more than one requirement, is vague… | c | Kept rules; restored r4. |
| L3.96 | A rule with no citation, a citation before its end, … a claim no verdict names. | c | Mostly gf-rule-cites-research (replaced). "No verdict names" is gf-research-folder paragraph 2: quote-scope. |
| L3.97 | A part without a role, a role not in the list, … under `guidelines/reviewing/`. | a | gf-roled-parts (replaced) plus conv-role-values ("intro and history never carry one"). D-span. |
| L3.98 | A build bar with a missing line for a rule, two lines for one rule… | c | quote-scope: the build-bar row of the gf-roled-parts table (as L3.13, L3.68). |
| L3.99 | A rule renamed or numbered by position, or a released version changed… | c | Kept rules; restored r4 (finding 5 on wording). |
| L3.100 | A change history that is not the last section, missing a column, … commit-log | c | Mixed: last-section and columns follow gf-change-history (slot); the rest is kept rules, carried r4. A single `follows` cannot cover it. |
| L3.101 | A `## Compliance` section that does not list evaluated checks and status. | a | gf-compliance-section (returned). |
| L3.102 | Structure checked only by eye, where a schema, linter or `cookr` check could… | c | Kept check-guidelines-automatically; restored r4. |

## Counts (lossless-3)

| class | count |
|---|---|
| (a) restatement of a routed rule | 25 |
| (b) evidence is no claim / owner-kept with empty owner list | 23 |
| (c) genuine loss | 54 |
| total | 102 |

The 54 (c) break down as follows:
- **30 restored r4.** These were losses at round 3 and carried in the round-4 draft: L3.1, 2, 3, 5, 17, 18, 19, 20, 24, 25, 28, 29, 30, 31, 32, 37, 41, 43, 60, 65, 70, 71, 85, 87, 88, 92, 93, 95, 99, 102.
- **24 still lost in r4:**
  - 11 quote-scope (would be (a) only if `follows` compared against the whole base rule, not its `-prior` quote): L3.13, 22, 67, 68, 79, 80, 81, 82, 83, 96, 98.
  - 4 strength or wording changes to kept, unrouted rules: L3.59 (H1→title), L3.61 (SHOULD→MUST), L3.62 (MUST→SHOULD, weakened), L3.63 (SHOULD→MUST plus lost conditions).
  - 2 old review-bar lists: L3.10, L3.11.
  - 1 mixed sentence: L3.100.
  - 6 with content no routing covers: L3.15 (new UUID `id`), L3.16 (`approved-by`/`approved-date`), L3.21 (the keyword-to-strength mapping), L3.23 (continuation indenting), L3.72, L3.84 (both open in review-4).

Known cookr defects, noted apart from the classes:
- **D-cite** (63b488e8): L3.56, 57, 58, 64, 73, 74, 75, 76, 77, 78, 82, 83, 86, 89, 90. In L3.82 and L3.83 the stripped text still lies outside the prior quote.
- **D-span** (9e51bece): L3.6, 10 (in part), 11, 83, 97.

Corrections to integrate.md's breakdown:
- Its "10 reference lines whose sources are still in the research" is wrong. None of L3.46 to L3.55 is among research.json's 30 `sources`.
- It puts the slot rules' own sentences outside the routed set. gf-frontmatter-complete (L3.56) and gf-change-history (L3.86) are word for word their slot's returned old value.

## Three verbatim (b) sentences

1. L3.33: "The cookbook's own rule that requirements use the keywords, bold or uppercase, is kept for the owner: the W3C QA Framework requires a consistent, distinguishable style and gives the keywords as one technique for it."
2. L3.35: "The W3C Manual of Style asks editors to be careful not to break links in revisions, and OWASP ASVS notes that its identifiers, which are positional, may change between versions, so a reference to one without its version becomes a problem as the standard grows and changes."
3. L3.52: "[OWASP Application Security Verification Standard (README)](https://github.com/OWASP/ASVS/blob/master/README.md) (GitHub (OWASP/ASVS))"

## Review-4 findings that are not lossless findings

Review-4 has 7 findings, and none is a lossless ruling. Each is a behavioral, overlap or source-fidelity finding on round-4 text.
- **Finding 4 has no lossless link at all.** change-history-not-commit-log gained "so the change history is never a log of commits", an absolute stronger than its SHOULD NOT and its claim.
- **Findings 1, 5, 6 and 7 are about text restored to carry L3 sentences, but they are not lossless findings:**
  - 1: the summary checks say "H1" where the rule says "title" (L3.1, L3.92).
  - 5: the rename and new-version wording contradicts stable-rule-identifiers (L3.24, L3.99).
  - 6: the review focus checks kebab-case, which no rule requires (L3.94).
  - 7: the W3C "measurable or testable" rationale clause rests on no claim (L3.36).
- **Findings 2 and 3 are unmerged-overlap findings (criterion 5).** The author caused them by pushing L3.72 and L3.84 into rules.

Review-4 also leaves 4 lossless rulings open: L3.14, L3.23, L3.72 and L3.84. Because of these 7 findings, the round fails review independently of every lossless classification.

## Is the stop void?

The test: "a stop is void only if none of its deciding failures is (c), counting (b) as genuine unless the rules route it."

**Not void.** 54 of the 102 deciding failures are (c). Even with the 30 restored in round 4 and the 11 quote-scope cases set aside, 13 remain that no routing accounts for:
- L3.10, 11, 15, 16, 21, 23, 59, 61, 62, 63, 72, 84, 100.
- Among them are a weakened keyword (L3.62), lost conditions (L3.63) and lost how-to content (L3.15, L3.16, L3.23).

The 23 (b) are also genuine under the test: the rules route sources and owner text only through claims and owner-list.md, and these have neither. Separately, review-4 failed on findings that are not lossless findings (finding 4 above all, and also 5, 6 and 7), so the stop would stand even if the lossless failure were voided.

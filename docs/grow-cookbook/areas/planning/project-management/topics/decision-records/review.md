# Review: decision-records

## Findings

- `rules.md`, **acknowledge-contradicted-decisions**: the contradicted rule is still in its prior words (criteria 5, contradicted rule replaced from its claims). The prior text was "A decision that changes or reverses an earlier recorded decision MUST acknowledge the change: it is written as a new record that names the earlier decision, and the earlier record is marked superseded, so no decision contradicts an earlier one unknowingly." The new text keeps that sentence nearly word for word: "A decision that changes or reverses an earlier recorded decision SHOULD be written as a new record that names the earlier decision and states why it changed, with the earlier record marked superseded, so that no decision contradicts an earlier one unknowingly." The only changes are MUST to SHOULD and the added "states why it changed". The same prior wording carries into `a-build-must-establish.md` ("no decision changes an earlier one without a new record naming it … and the earlier record marked superseded") and into the second bullet of `a-complete-review-must-establish.md`. That second bullet is left over from the prior MUST and only repeats the first bullet's SHOULD line. Fix: write the rule afresh from the routing's claims. What the claims support that the other supersession rules do not already require is `gcp-include-previous-decision` (an adjusted decision includes the previous decision and why it changed) and `azure-stored-openly` (an unrecorded change contradicts an earlier decision unknowingly). Write it from those at SHOULD, in new words. Rewrite its build line to match, and delete the extra review-bar bullet.
- `rules.md`, the supersession rules overlap and are not merged (criteria 5, merge; overlapping-rules-merge-at-lower-strength). Three rules require the same practice: **acknowledge-contradicted-decisions**, **supersede-never-edit-accepted-records** and **supersession-links-both-ways**. Each instance:
  - (a) "a changed decision is a new record, not an edit". acknowledge says "SHOULD be written as a new record"; supersede-never-edit says "a changed decision is proposed as a new record that, once accepted, supersedes the old one".
  - (b) "the old record is marked superseded and points to its replacement". acknowledge says "with the earlier record marked superseded"; supersede-never-edit says "whose status alone is updated to point to it"; supersession-links-both-ways says "the superseded record's status SHOULD link to the record that replaces it".
  - (c) "the new record names the old one". acknowledge says "a new record that names the earlier decision"; supersession-links-both-ways says "the new record SHOULD name the one it supersedes".

  All three are SHOULD, so a merge changes no strength, but the practice is stated two or three times and is checked twice in `a-build-must-establish.md`. Fix: give each practice exactly one rule.
  - Keep (a) only in supersede-never-edit-accepted-records, and drop its "whose status alone is updated to point to it" clause.
  - Keep (b) and (c) only in supersession-links-both-ways.
  - Narrow acknowledge-contradicted-decisions to what remains: the new record says why the decision changed, as in the finding above. Alternatively, merge it into one of the other two and list the merged-away name in `renames.json`.

  Update the three build lines and the intro sentence that restates them.
- `rules.md`, rule names that promise what the rule does not require (overpromising-name-renamed-with-alias; gf-named-rules). Each instance:
  - **capture-rationale-alternatives-and-decider** now requires only the reason for the decision. Alternatives are in alternatives-are-recorded and the decider is in decision-has-rationale-and-decider.
  - **decision-has-rationale-and-decider** now requires only naming who decided. The rationale is in capture-rationale-alternatives-and-decider.

    These two names both say "rationale … and decider" while each requires a different half. A reader cannot tell them apart by name, and they look like an unmerged overlap.
  - **decisions-findable-and-linked** requires only open storage with a history. Linking is decision-links-to-its-work.

  Fix: rename each to what it requires, for example `record-states-rationale`, `record-names-decider` and `decision-log-stored-openly-with-history`. Record each as `"old-name": "new-name"` in `renames.json`, which does not exist yet, and rename the matching lines in `a-build-must-establish.md` and `a-complete-review-must-establish.md`.
- Informative parts and references carry old-text content that this topic's research does not hold (source fidelity: write from research.md and research.json alone; old-text-is-input-not-evidence). Fix: delete each statement, or reword it to what a cited claim says. Remove the references that no claim or research source uses from `references.md` and from `meta.references` in `artifact.json`. Each instance:
  - `rationale.md`, paragraph 1: "a later team either accepts a decision blindly or reverses it blindly" and "Writing the record also clarifies a group's thinking". No claim holds either.
  - `rationale.md`, paragraph 1: "the GDS Way" is listed among the sources that keep the earlier decision visible. The GDS Way is not a source of this research.
  - `rationale.md`, paragraph 2: "the GDS Way allows a clarification to update a record during implementation", "Henderson's teams find amending records works better for them" and "MADR marks its decision-makers field optional". The research has no GDS Way or Henderson source, and `madr-decision-makers-field` says nothing about the field being optional.
  - `rationale.md`, paragraph 3 contradicts paragraph 2. It says "A clarification does not edit an accepted record in place: every vendor source supersedes instead" after paragraph 2 said a clarification may update a record. It also says "A superseded record is kept and is not ever deleted", an absolute that **keep-superseded-records-in-log** states only at SHOULD.
  - `rationale.md`, paragraph 3: "The questions an earlier version left open for the owner are settled by the research". The research settles no earlier owner questions; it has `open_questions: []` and no record of the old ones.
  - `rationale.md`, paragraph 4: "One mining study of GitHub repositories found adoption of decision records low but growing" (no such source in the research) and "the Kanban Guide defines none either" (research.json `limitations` says the Kanban Guide was not read).
  - `writing-a-decision-record.md`:
    - step 1, "Spotify's teams reach such decisions through RFCs or engineering meetings": no claim holds it.
    - step 2, "MADR adds … optional decision-makers, consulted and informed metadata": consulted, informed and optional are not in the research.
    - step 6, "across repositories" (GitHub), "Jira's link types are configurable and none of its defaults expresses supersession" and "Linear relates issues as related, blocking or blocked": the research holds none of these, and its `limitations` says Linear's documentation was not read.
    - closing paragraph, "log4brains … searchable static site with a timeline": this rests on `log4brains-searchable`, which the second check refuted because its quote holds neither search nor a timeline.
    - closing paragraph, "uses MADR by default and needs no sequential file numbers": no claim holds it.
  - `references.md` and `artifact.json` `meta.references` list six sources that appear in no claim citation and no research source:
    - The GDS Way (`https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html`)
    - The Design Practice Repository Y-statement template (`https://github.com/socadk/design-practice-repository/...`)
    - The Thoughtworks Technology Radar (`https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records`)
    - Joel Parker Henderson's README (`https://raw.githubusercontent.com/joelparkerhenderson/...`)
    - RFC 7322 (`https://www.rfc-editor.org/rfc/rfc7322.txt`)
    - Atlassian's DACI decision template (`https://www.atlassian.com/software/confluence/templates/decision`)

## Checked

- Every verdict that is `supported`, `new` or `contradicted` has a named rule: 18 old rules and 10 new ones, 28 in all. routing.md has no Leave out, Slots or Real splits entries, and the owner list is empty.
- Every rule ends with exactly one citation and nothing after it. Every cited id is a claim in research.json that some verdict names. No rule cites a `-prior` claim (checked by script).
- Strength: no rule is MUST. Every rule is SHOULD or SHOULD NOT, except `record-confidence-level` and `backfill-undocumented-decisions`, which are MAY. This matches research.md: seventeen rules hold at their stated strength (two of them MAY), acknowledge-contradicted-decisions falls to SHOULD, and the ten new rules are SHOULD.
- The four claims the second check refuted carry no MUST:
  - `gds-template-fields` (cited by record-decisions-with-full-context and use-one-agreed-template, both SHOULD);
  - `zimmermann-do-not-defer` (record-decision-when-made, SHOULD);
  - `log4brains-searchable` and `zimmermann-supersede-or-delete`, which no rule cites.
- Each rule's wording follows the claims it cites:
  - record-decision-when-made says "not deferred until after it" rather than the refuted "never deferred";
  - keep-superseded-records-in-log stands at SHOULD with Zimmermann's deletion aside left uncited, as research.md says;
  - no-dummy-alternatives rests on `zimmermann-dummy-alternative`, and the criteria claim moves to record-states-decision-drivers. Rule citations are authoritative, so this is allowed.
- No renames or merges were recorded, and no rule was renamed away. All 18 old rule names are present.
- `cookr roles check` is ok: 28 rules, no findings, and four skills (builder, build-verifier, reviewer, review-verifier).
- Part roles and order match guideline-formatting: intro, Rules, a how-to, Examples, What a reviewer looks for, A complete review must establish, A build must establish, Rationale, References and Change History. `## A build must establish` has exactly one line per named rule and no stray line.
- Frontmatter:
  - `summary` is 156 characters and describes the new text: owner, review, drivers, and supersede rather than edit;
  - `tags` fit;
  - `platforms` is `[]`, which suits a process topic;
  - `related` links the datastore-selection and project-record-linking guidelines, both linked in the intro by UUID;
  - version, modified and history are left for `cookr bump`.
- The examples (a superseded record, its replacement with drivers, options, owner, decision-makers and good and bad consequences, and a Y-statement) illustrate the rules and contradict none of them.
- Scope: the intro leaves general record linking to the project-record-linking sibling and keeps only supersession links between decisions, which matches research.json `scope`. Nothing in this topic calls for a finding against a sibling.

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/decision-records` (guideline, v1.0.1). The lint checked FM-01 to FM-13 and the guideline-formatting checks: Pass 29, Warn 2, Fail 0. RESULT: CLEAN. `cookr validate` reports no issue for this artifact.

- [WARN] keep-rule-lists-short: `## A build must establish` lists 28 items, one per rule, as the structure requires.
- [WARN] scope-at-beginning / scope-holds-no-requirements: the scope and conformance statements share one intro paragraph. The scope sentences hold no requirement keywords.

lint: clean

verdict: fail

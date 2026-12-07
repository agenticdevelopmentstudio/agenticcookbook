# Review: decision-records

## Findings

- `intro.md`, second paragraph ("Linking between project records in general belongs to adc.guideline.planning.project-management.project-record-linking; only the links between a decision and the decisions it supersedes are this guideline's"): the scope statement contradicts the guideline's own rule `decision-links-to-its-work`. That rule requires links from a decision record to the issues that carry it out and to the code review that checks changes against it. Those are links between project records other than supersession links, so by the intro they belong to the sibling guideline. This is the only instance: the other rules that touch links (`superseded-record-links-to-replacement`, `acknowledge-contradicted-decisions` and `keep-superseded-records-in-log`) are all supersession links. Fix: reword the scope sentence so this guideline also claims a decision record's links to the work that carries it out and to the code review that checks it (`decision-links-to-its-work`). Linking between project records in general stays with project-record-linking.
- `rationale.md` and `writing-a-decision-record.md`: the informative text states some things more strongly than the research does. There are three instances:
  1. `rationale.md`, paragraph 1: "Keeping the earlier decision visible is the strongest consensus in the research: AWS, Microsoft, Google Cloud, Nygard, Fowler and PEP 1 all keep it". The research doesn't rank this as the strongest consensus. research.md ("Where he differs") also records that Zimmermann allows outdated records to be deleted from the log (`zimmermann-supersede-or-delete`), and it calls that aside "the exception". The rationale drops the dissent and presents the point as unanimous. Fix: remove "the strongest consensus in the research" and name Zimmermann's deletion aside as the exception, as research.md does.
  2. `rationale.md`, paragraph 1: "Brevity matters most to Fowler, who keeps a record to a single page". Fowler says "typically a single page" (`fowler-brevity-single-page`) and elsewhere "just a couple of pages" (`fowler-short-couple-of-pages`), so "keeps a record to a single page" overstates him. Fix: "who keeps a record short, typically a single page".
  3. `writing-a-decision-record.md`, step 2: "A Y-statement … is leaner than Nygard's five sections" is stated as fact. research.md attributes it to the format's author: "Their author argues they are leaner" (`y-statements-leaner`, trust 52). Fix: attribute it, e.g. "and its author, Zimmermann, argues it is leaner than Nygard's five sections".
- `references.md`: two references give titles that don't match the cited sources' titles in research.json.
  1. The Microsoft entry reads "*Architecture decision record*". The research citation title is "Maintain an architecture decision record (ADR)".
  2. The Zimmermann 2023 entry reads "*ADR creation*". The research citation title is "How to create Architectural Decision Records (ADRs) — and how not to".

  Fix: use the research titles.

## Checked

- Citations: every one of the 29 named rules ends with exactly one `(claims: …)`/`(claim: …)` citation with nothing after it. Every cited id exists in research.json and is named by some verdict. No rule cites a `-prior` claim.
- Coverage: every `supported` and `new` verdict has a rule. Renamed or merged verdicts are covered through renames.json, and all four renames also appear in `rule_aliases`: capture-rationale-alternatives-and-decider → record-gives-rationale, decision-has-rationale-and-decider → record-names-decider, decisions-findable-and-linked → store-decision-log-openly-with-history, supersession-links-both-ways → superseded-record-links-to-replacement. The rationale, alternatives and decider practices of the old merged rules survive as `record-gives-rationale`, `alternatives-are-recorded` and `record-names-decider`.
- The only verdict-named claim no rule cites is `zimmermann-supersede-or-delete`, a refuted counter-claim to `keep-superseded-records-in-log`. Citations are authoritative, so leaving it uncited is allowed (the rationale's omission of it is the finding above).
- `start-decision-log-with-the-work` is split out of the `record-decision-when-made` verdict. It cites `azure-start-at-onset`, which that verdict names, at SHOULD, which research supports. `record-decision-when-made` keeps its name.
- Strength: every rule is at SHOULD or SHOULD NOT, except `record-confidence-level` and `backfill-undocumented-decisions` at MAY. That matches research.md ("Every rule not marked MAY is SHOULD"). No rule carries MUST, so none of the refuted claims carries a MUST: `zimmermann-do-not-defer`, `gds-template-fields` and `log4brains-searchable` are cited only by SHOULD rules. No claim was citation-dropped.
- Replace: `acknowledge-contradicted-decisions` is rewritten from the routing's claims (gcp, aws ×2, azure ×2, pep1) at SHOULD, not in its prior MUST wording. It adds the reason for the change and the "once accepted" supersession from `gcp-include-previous-decision` and `aws-accepted-immutable-supersede`.
- Leave out, slots, splits: routing has none to leave out and no slots, and the owner list has no real splits or open questions. No `## Slots` part is present, and no rule fixes a value: "regularly" and "significant" are left to the team, as the research says the sources fix no interval.
- Merges: I checked every rule pair for an unmerged overlap. The supersession set covers separate requirements: new record names the old one, no edit of an accepted record, old record's status links to the replacement, and the old record stays in the log. So do the content set (context vs drivers vs rationale vs alternatives vs no dummy alternatives) and the log set (open store with history vs index vs links to work). All are at SHOULD, so no merge sits above a lower strength.
- Each rule follows from its cited claims: I read every cited claim's text and quote against its rule. The source "must" in `aws-blog-author-owns`, `aws-faq-all-trade-offs` and `pep1-superseded-by-replaces` sits under SHOULD rules, which is allowed.
- Roles: `cookr roles check` is ok with 29 rules and no findings. `## A build must establish` has exactly one line per named rule. `## A complete review must establish` lists all 27 SHOULD rules and both MAY rules.
- `cookr validate` passed with no messages about this artifact.
- Frontmatter: the summary is 154 characters and describes the new text (drivers, owner, review, index, supersession). Tags match the family vocabulary (`project-management`). `platforms` is `[]`, as in every sibling. `related` holds datastore-selection and project-record-linking, both linked from the intro. The 30 `references` URLs match the research's 30 sources exactly. Version, modified date and history are left for stage 5, as required.
- Parts and order: intro, Rules (5 groups), how-to, Examples, What a reviewer looks for, review bar, build bar, Rationale, References, Change History. The informative parts say so.
- Examples: the superseding record (Owner, Decision-makers, Supersedes, Reviewed, Links, a context naming record 7 and why it changes, drivers, options with why the loser lost, good and bad consequences) and the superseded header with a status link are consistent with the rules. The Y-statement matches `y-statement-neglected-alternatives`.
- "What a reviewer looks for" covers every SHOULD rule.
- The how-to steps match the rules and the research: Spotify's team-defined significance, MADR's fields, GitHub keyword linking, Jira links, the log4brains PR review and the adr-tools supersede command.
- Sibling consistency: project-record-linking's intro names this guideline's `supersession-links-both-ways` rule. That name now resolves through `rule_aliases` to `superseded-record-links-to-replacement`, and the two directions are still covered here, by that rule (old → new) and by `acknowledge-contradicted-decisions` (the new record names the old one). Both guidelines hold supersession linking at SHOULD, so there is no contradiction, and no finding for the sibling.

## Lint

/lint-artifact result for `cookbook/guidelines/planning/project-management/decision-records`, which is type guideline and was checked against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`:

- Pass: 27 | Warn: 2 | Fail: 0. RESULT: CLEAN. All of these passed:
  - frontmatter checks FM-01 to FM-13, including `cookr validate` passing and the cross-references resolving;
  - summary statement, conformance and scope in the intro, roled parts, informative parts marked;
  - RFC keywords on named rules, rules citing research, research folder present, references marked informative;
  - Change History, heading levels and a single H1 (the `#` lines in Examples are inside a code fence);
  - no slots needed.
- WARN keep-rule-lists-short: the lint reports a rule group with more than seven items. Its counts are off: it reported 25 rules and an 8-item "Form and metadata" group. The actual groups are What a record holds 7, Form and metadata 6, When to record and who decides 8, Where records live 4, Changing a decision 4. That makes "When to record and who decides" the group over seven. This is a WARN, not an error.
- WARN gf-frontmatter-complete: the lint didn't compare `meta` against the team's `required-meta-fields`. This is a WARN, not an error.

lint: clean

verdict: fail

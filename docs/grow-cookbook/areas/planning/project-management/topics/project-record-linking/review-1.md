# Review: project-record-linking

## Findings

- **F1 (source fidelity, criterion 3): the informative text asserts the part of `ks-jira-key-names-target` the second check refuted.** The second check refuted the claim because the source never says the key's letters are the project key ("the 'project key and number' part of the claim goes beyond the quote"). The draft still states that part as fact in three places: `linking-project-records.md` step 1 ("Jira keys are a project prefix, a hyphen and a number, such as ABC-123"); step 3 ("a Jira key already carries its project's prefix"); and `rationale.md` paragraph 3 ("as a Jira key carries its project's prefix"). The same refuted part is the only Jira support `link-across-projects-qualifies-target` has, so the rule follows from `ks-github-cross-repo-reference` alone. The SHOULD can stand, because the research gives the rule as new at SHOULD. Fix: describe a Jira key only as the confirmed quote does ("two or more uppercase letters, a hyphen and the issue number", quoted in commits). Drop the project-prefix statements from step 1, step 3 and rationale paragraph 3. In the rationale, say that the cross-project rule rests on GitHub's `owner/repo#n` syntax, and either drop `ks-jira-key-names-target` from that rule's citation or keep it while noting the refuted part.

- **F2 (source fidelity, write brief "write from these alone", criterion 4): the informative parts are built partly from the earlier research and the prior text, not from this research.** research.md and research.json never mention an "earlier research". The draft quotes its findings, sources and open questions on 11 lines across `linking-project-records.md`, `rationale.md` and `references.md`, and in several places they contradict this research. Every instance:
  - `linking-project-records.md` step 1: MADR as a numbering source.
  - Step 5: "nobody is notified".
  - Step 7: Doorstop reports "cycles". No claim holds this. The step also cites "the earlier research's open questions" and says the severity is "left open here" and then "now the team's `dangling-link-severity`" in the same step, which contradicts itself.
  - Step 8: the matrix "becomes large and confusing".
  - The tool comparison: the Jira bullet's "reserved keys" and the GitLab bullet's "asks for confirmation before a blocked item is closed".
  - `rationale.md` paragraph 1: "the trainers' summary, MADR and the reserved historical keys", and "that nobody is told".
  - Paragraph 2: "the API page and the computed back links are the earlier research's".
  - Paragraph 4: "Three claims were weakened by the second check and carry no MUST", which refers to `ks-two-way-link-shown-both-ways` and `ev-missing-links-impede` among others. This research's second check refuted exactly two claims and weakened no others, so the sentence misstates this research's second check. The paragraph then gives "the earlier research['s] reasons", including "Marking changed links suspect rests on one vendor's documentation", which contradicts `ks-suspect-links` (three publishers) one sentence earlier.
  - Paragraph 5: the earlier research's list of unread sources and its seven owner questions. The topic's owner-list.md has no open questions.
  - `references.md` intro: it says the PRINCE2 Wiki's risk register page is not cited by this research, but research.json lists https://prince2.wiki/management-products/risk-register/ among its sources.
  - `references.md` entries, and `artifact.json` `meta.references`, for sources this research does not hold: https://adr.github.io/madr/, https://www.prince2.com/uk/blog/the-risk-register-what-to-include-and-what-to-avoid, https://ferdinebi.github.io/software-engineering-with-ai/delivery/project-management/risk-issue-management/, https://docs.github.com/en/rest/issues/issue-dependencies, https://support.atlassian.com/migration/kb/migration-of-jiras-historical-keys-for-issues-and-projects/ and https://sphinx-needs.readthedocs.io/en/latest/configuration.html. This research cites the `stable` page.

  Fix: rewrite the how-to, the tool comparison, the rationale and the references from research.md and research.json alone. Remove every "earlier research" sentence and every fact only the earlier research held. State the second check as it is: two claims refuted, `ks-jira-key-names-target` and `bp-bidirectional-traceability`, and none weakened. State that owner-list.md has no open questions. Make `meta.references` and references.md list exactly this research's sources.

- **F3 (cross-recipe consistency, criterion 7 for the sibling facts): the intro misstates four sibling rules.** `intro.md` paragraph 2 says the sibling rules make the supersession link and the blocker link "a MUST", and that this guideline is only "the baseline" where a sibling "requires one of these links at a stronger level". Every rule it names is a SHOULD in the sibling's current `rules.md`:
  - `acknowledge-contradicted-decisions` in decision-records.
  - `blocked-task-references-blocker` in task-breakdown.
  - `blocked-dependency-linked-to-affected-work` in dependency-tracking.
  - `blocked-milestone-has-issue-or-concern` in milestone-scheduling.

  `acknowledge-contradicted-decisions` is also not decision-records' supersession-link rule. That rule is `supersession-links-both-ways`, alongside `keep-superseded-records-in-log`, which covers keeping a superseded record. Fix: drop the "stronger level / MUST" framing. Say that these sibling rules cover the same links for their own kinds of record at SHOULD, and that the narrower sibling rule binds for its kind. Name decision-records' `supersession-links-both-ways` and `keep-superseded-records-in-log` instead of `acknowledge-contradicted-decisions`. No sibling needs to change.

- **F4 (criterion 5 merge / behavioral requirements): `check-links-for-dangling-targets` and `dangling-link-report-level` both require the same practice, reporting each dangling link, and conflict over it.** `check-links-for-dangling-targets` says "each such link SHOULD be reported". `dangling-link-report-level` reports the same link "at the level the team sets", and `slots.md` lets `dangling-link-severity` take "a warning the team switches off for the link types it allows to dangle", a setting under which such a link is not reported. So the two rules overlap on reporting, and the slot's third value breaks the first rule. The same overlap carries into `a-build-must-establish.md`, which has a line for each, and into `what-a-reviewer-looks-for.md` ("every dangling link found was reported" / "reported at the level the team set"). Fix: limit `check-links-for-dangling-targets` to running the check (`ks-dangling-link-checks`, `pg-deleted-record-breaks-links`) and leave reporting wholly to `dangling-link-report-level`, which is the narrower carve-out and binds. Alternatively, merge the two into one SHOULD rule that names the slot, with the merged-away name recorded in renames.json. Either way, align the build-bar and reviewer lines.

## Checked

- `cookr roles check` is ok: 19 rules, no findings, and four skills compile.
- Every rule ends with exactly one `(claim: …)` / `(claims: …)` citation. Every cited id is a claim in research.json that a verdict names, and none is a `-prior` claim (checked by script).
- Every `supported`, `new` and `slot` verdict (19) has a rule of the same name, and there are no extra rules. renames.json is rightly absent, since nothing was renamed or merged.
- Strength: no rule is MUST. The 15 SHOULD rules and 4 MAY rules (`child-record-carries-parent-link`, `realised-risk-links-to-its-issue`, `mark-changed-links-suspect`, `report-unlinked-records`) match the strengths research.md gives. The rules citing the refuted claims `ks-jira-key-names-target` and `bp-bidirectional-traceability` are at SHOULD, not MUST.
- Routing: no Replace or Leave out entries, so there is nothing to check there. The slot `dangling-link-severity` is declared in `## Slots`, and `dangling-link-report-level` names it without fixing a value. owner-list.md has no real splits, so none needed SHOULD-with-both-sides treatment.
- `a-build-must-establish.md` has exactly one line per named rule and no stray line. `a-complete-review-must-establish.md` lists all 15 SHOULD rules and all 4 MAY rules correctly.
- The parts and roles follow guideline-formatting: intro, rules, slots, how-to, examples, review-focus, review-bar, build-bar, rationale, references and Change History.
- Frontmatter: `summary` is 158 characters and describes the new rules. `tags` fit. `platforms` is `[]`, which fits a tool-neutral topic. `related` holds the six project-management siblings the intro links, and each resolves (`cookr validate` reported no error). Version, modified date and history are left to stage 5.
- The examples are marked informative and illustrate the duplicate, raised-from, cross-project, supersession, blocker and link-check rules consistently with the rule text.

## Lint

lint-artifact v2.0.2 on `cookbook/guidelines/planning/project-management/project-record-linking` (type guideline, against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`):

- Shared checks FM-01 to FM-13 (including FM-11a): all PASS.
- Guideline checks:
  - PASS: GF-01/gf-summary-statement, conformance-statement, guideline-defines-scope, GF-02/gf-structured-guidance, GF-03/gf-rfc-keywords, gf-named-rules, gf-rule-cites-research, gf-roled-parts, informative-part-says-so, references-marked-normative-or-informative, declare-values-left-to-implementer and gf-change-history/change-history-newest-first.
  - WARN: GF-04, because there is no `## Compliance` section. The v2 review-bar and build-bar parts cover the same ground.
- Summary: Pass 31, Warn 1, Fail 0. RESULT: CLEAN.

lint: clean

verdict: fail

# Review: project-record-linking

## Findings

- **F5 (source fidelity, references; changed text): the lead-in to the second references list says that every entry in it was cited by the earlier research only, which is false for two URLs this research cites at the same address.** `references.md`, the line "Cited by the earlier research only, kept from the earlier text:" introduces two combined entries that each hold a URL from this research's `sources`:
  - the PRINCE2 Wiki entry, whose https://prince2.wiki/management-products/risk-register/ is listed character for character in research.json `sources` and in the first list;
  - the GitHub Docs entry, whose https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies is in research.json `sources` and is the citation of `ks-github-dependencies`.

  The section's intro is also inexact. It says the second list holds the earlier entries "that this research does not cite, or cites at another address", but those two entries also hold URLs this research cites at the same address. This is the misstatement R1.2 named for the risk-register page, moved from the intro to the lead-in. Fix: keep the base entries word for word, as the lossless check requires, and correct only the new framing lines. Make the lead-in say that these are the earlier text's entries, kept word for word, and that each one holds at least one address this research does not cite. In the intro or the lead-in, say that the risk-register page and *Creating issue dependencies* are also cited by this research and appear in the first list.

## Checked

- R1.1: `linking-project-records.md` step 1 describes a Jira key only as the confirmed quote does: two or more uppercase letters, a hyphen and the issue number, quoted in a commit. Step 3 no longer says the key carries its project's prefix. Rationale paragraph 3 says that `link-across-projects-qualifies-target` rests on GitHub's `owner/repo#n` alone and that the rule does not cite the Jira claim. The rule now cites only `ks-github-cross-repo-reference`. Where the refuted claim's project-key reading appears in rationale paragraph 4 and in the earlier-text list, it is reported as refuted, not asserted.
- R1.2: the second check is stated correctly. second-check.md has two `refuted` results (`ks-jira-key-names-target`, `bp-bidirectional-traceability`), eight `confirmed` results and no weakened claim, which matches rationale paragraph 4. Suspect links rest on three publishers (`ks-suspect-links`). Step 7 no longer contradicts itself on the severity. The how-to, the tool comparison and the rationale's argument no longer state MADR, the reserved keys, "nobody is notified/told", Doorstop's cycles, GitLab's confirmation before closing or "large and confusing". The rationale says owner-list.md has no open questions. `meta.references` equals research.json `sources` exactly: 36 URLs, none missing and none extra (checked by script).
- R1.2 dispute: the stage-5 constraint the author cites is real. `references/stage-5.md` step 1.2 allows a topic's own base sentence to be only `moved` to a part that carries it, or `follows` for a returned or replaced rule. `obsolete` is only for a folded copy's sentence. Every quoted earlier sentence (for example "nobody is notified", "and cycles", "large and confusing", "asks for confirmation", "Three claims were weakened") appears in the base text (`current.md`, base f7736c69). Each one is quoted in the Rationale's earlier-text list, labelled as the earlier text and followed by this research's finding and claim id, so none is presented as evidence or cited by a rule.
- R1.3: `intro.md` drops the "stronger level / MUST" framing. It names decision-records' `supersession-links-both-ways` and `keep-superseded-records-in-log`, says that the sibling rules are at SHOULD, and says that the narrower sibling rule binds for its kind of record.
- R1.4: `dangling-link-report-level` is merged into `check-links-for-dangling-targets`, a SHOULD that names the slot. Both rules were SHOULD, so the merge is at the lower strength. renames.json and artifact.json `rule_aliases` record `dangling-link-report-level` → `check-links-for-dangling-targets`. The slot now takes only error or warning. Allowing dead links for a link type is stated as a departure with a reason. `a-build-must-establish.md`, `what-a-reviewer-looks-for.md` and `a-complete-review-must-establish.md` each have one aligned line for the merged rule.
- Every claim id named in the rules, how-to, rationale, intro and examples exists in research.json (checked by script). `cookr roles check` is ok: 18 rules, no findings, and four skills compile. `cookr validate --research` passes.
- Claims behind changed rationale text: `ev-supersede-not-edit-debated` (Henderson's "mutability has worked better for our teams"), `pg-safe-planning-board-dependencies`, `pg-deleted-record-breaks-links` (Jira deletions can't be recovered, and Archive is offered at the point of deletion) and `ks-unlinked-items-reported` (Doorstop and MathWorks) each support what the text says of them.

## Rulings

- R1.1: fixed — the Jira project-prefix statements are gone from step 1, step 3 and rationale paragraph 3. The cross-project rule cites `ks-github-cross-repo-reference` alone, and the rationale says it rests on `owner/repo#n`.
- R1.2: disputed-accepted — every false statement F2 named is fixed: the second check, the suspect-links count, step 7, owner questions and `meta.references`. The author is right that stage 5's lossless check gives a topic's own base sentence no `obsolete` exit, so the earlier sentences and reference entries are kept word for word, labelled as the earlier text with this research's correction named. Deleting them outright would fail stage 5. The lead-in's leftover misstatement is new finding F5.
- R1.3: fixed — the intro names the right decision-records rules, gives every sibling rule at SHOULD, and lets the narrower sibling rule bind for its kind of record.
- R1.4: fixed — the two rules are merged into one SHOULD that names the slot. The alias is recorded in renames.json and `rule_aliases`, the slot's suppressing value is gone, and the build-bar, reviewer and review-bar lines are aligned.

## Lint

lint-artifact on `cookbook/guidelines/planning/project-management/project-record-linking` (type guideline, against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`):

- Shared checks: FM-01 to FM-13, including FM-11a, all PASS.
- Guideline checks, PASS: GF-01/gf-summary-statement, GF-02/gf-structured-guidance, GF-03/gf-rfc-keywords, GF-04, gf-roled-parts, gf-named-rules, gf-rule-cites-research, gf-research-folder, declare-values-left-to-implementer/range-for-left-values, references-marked-normative-or-informative, informative-part-says-so, gf-change-history/change-history-newest-first/change-history-dates-each-version and conformance-statement.
- WARN scope-holds-no-requirements: the intro's scope paragraph says "the narrower sibling rule binds for its kind of record", which reads as a requirement.
- WARN keep-rule-lists-short: "A build must establish" has 18 items. It mirrors the 18 rules.
- WARN one-requirement-per-rule: `id-never-reused-or-renamed` and `check-links-for-dangling-targets` each state two things. The rationale defends the second pairing.
- WARN change-history-explains-changes: the 1.0.1 row does not say what changed. History is left to stage 5's `cookr bump`.
- Summary: Pass 29, Warn 4, Fail 0. RESULT: CLEAN.

lint: clean

verdict: fail

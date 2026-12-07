# Review: decision-records

## Findings

none

## Checked

- The four renamed rules (`record-gives-rationale`, `record-names-decider`, `store-decision-log-openly-with-history`, `superseded-record-links-to-replacement`) now name what their text requires, and no two names describe the same practice.
- The renamed rules are carried into `a-build-must-establish.md` and `a-complete-review-must-establish.md`. The old names do not appear in any part `.md`. `renames.json` and `artifact.json` `rule_aliases` both map each old name to its new name.
- "Changing a decision" gives each practice one rule. The new record that supersedes the old one is `acknowledge-contradicted-decisions`. Not editing an accepted record, apart from its status, is `supersede-never-edit-accepted-records`. The status link to the replacement is `superseded-record-links-to-replacement`. All three are SHOULD, so the merge raises no rule above its weakest claim.
- The changed `acknowledge-contradicted-decisions` text follows from `aws-immutable-after-accept-or-reject` ("a new ADR … If the team approves the new ADR … Superseded") and `azure-append-only-supersede` ("write a new record that supersedes the original"), at SHOULD.
- The split is correct. `record-decision-when-made` cites `ghblog-capture-at-time` and `zimmermann-do-not-defer`. The new `start-decision-log-with-the-work` cites `azure-start-at-onset` ("Start the ADR at the onset of a workload and maintain it throughout the workload's lifespan"), at SHOULD. Each rule has its own build-bar line and review-bar entry.
- The build-bar line for `record-decision-when-made` now checks only what its rule says. It no longer conflicts with `record-decision-date`, and the backfill condition is gone.
- The new rationale paragraph quotes its cited claims correctly: `aws-immutable-after-accept-or-reject` ("should"), `fowler-status-lifecycle` ("should never be reopened"), `azure-append-only-supersede` (imperatives), `nygard-status-values` ("may be marked … superseded") and `pep1-superseded-by-replaces` ("must have a Replaces header"). Every claim it names exists in research.json.
- The intro now uses plain present tense ("the old record's status links to its replacement") and no lowercase RFC keyword remains. Its added "a decision log that is started with the work" matches the new rule.
- The changed step 1 of "Writing a decision record" stays informative and agrees with `start-decision-log-with-the-work` and `record-decision-when-made`.
- The changed "What a reviewer looks for" sentence covers the new rule ("the log was started with the work it covers").
- The `summary` is 156 characters and still describes the text. The tags, platforms and related fields still fit the guideline.

## Rulings

- R1.1: fixed. All four rules are renamed to what they require, the new names are carried into both bar parts, and `renames.json` holds one entry for each.
- R1.2: fixed. `supersede-never-edit-accepted-records` is narrowed to not editing a record except its status, the new superseding record lives only in `acknowledge-contradicted-decisions`, and the link lives only in `superseded-record-links-to-replacement`.
- R1.3: fixed. The build-bar line now reads "each record was written when its decision was made". The date conflict and the backfill-marking condition are removed.
- R1.4: fixed. The rule is split into `record-decision-when-made` and `start-decision-log-with-the-work`, and each has its own build-bar and review-bar entry.
- R1.5: fixed. The rationale now grounds the SHOULD strength in the sources' own wording and cites the claims. Template disagreement is no longer given as the reason.
- R1.6: fixed. The intro now reads "the old record's status links to its replacement".

## Lint

LINT RESULT for `decision-records` (guideline, v1.0.1): Pass 29 | Warn 2 | Fail 0.
- All FM-01 to FM-13 checks pass. `cookr validate` reports nothing for this artifact.
- All guideline checks pass: summary statement, scope and conformance, RFC keywords, named rules, research citations, roled parts, informative markings, references, change history, heading levels, and `rule_aliases` for the four renamed rules.
- [WARN] GF-04: there is no `## Compliance` section. The guideline format has no such part, and the build-bar and review-bar parts cover that role.
- [WARN] keep-rule-lists-short: the review-bar list has 27 names and the build bar has 29 bullets. Both mirror the rules one to one.
RESULT: CLEAN — artifact passes all checks.

lint: clean

verdict: pass

# Review: dependency-tracking

## Findings

- `a-build-must-establish.md`, the line for `reduce-dependencies-before-tracking`: the build bar asks for more than the rule. The rule (`rules.md`, "Reducing dependencies") requires only that teams and their technical architecture be organised to minimise the dependencies between teams. The build line adds "and each dependency that could be removed was removed or the reason for keeping it is recorded". That is a per-dependency removal requirement that neither the rule nor its claims (reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance) contain. This is the only build line that outruns its rule; the other 27 match theirs. Fix: cut the line back to the rule, for example "the teams and their architecture are organised to minimise inter-team dependencies".
- `recording-and-tracking-a-dependency.md` and the references (`references.md` and `artifact.json` `meta.references`): content carried over from the prior text that the research does not hold. The brief says to write from the research alone. Every instance:
  - (1) Step 5: "GitHub recommends automating updates so the project stays current". No claim or source in research.json says this.
  - (2) The Jira bullet: "Jira Plans treats work-item links as Blocks dependencies", "calculating off-track from the schedule" and "can show only the off-track ones". jira-plans-off-track-dependencies holds only the red arrow or chain icon for an off-track dependency.
  - (3) The RAID-log bullet: "but links nothing". No claim says this.
  - (4) The last tool bullet: "No tracker gives a dependency its own owner, need-by date or status". No claim says this. The research says only that the health set applies to projects (the trust basis of tracker-health-on-track-at-risk-off-track).
  - (5) Four reference URLs that are not research sources and that no claim cites: https://framework.scaledagile.com/pi-objectives/, https://kanbanguides.org/english/, https://prince2.wiki/Manage_by_exception and https://support.atlassian.com/jira-software-cloud/docs/configure-dependencies-in-jira-for-advanced-roadmaps/. They appear both in `meta.references` and in the matching `references.md` entries (Scaled Agile *PI Objectives*, the Kanban Guide's `english/` link, the first PRINCE2 Wiki link, and the Jira Plans configure page).
  - Fix: remove (1), (3) and (4). Cut (2) down to what jira-plans-off-track-dependencies holds: "Jira Plans and its Program board turn a dependency's arrow or chain icon red when it is off track". Drop the four URLs from both `meta.references` and `references.md`, or replace each with the research source it stands for: the research's own spellings of the LeSS and InfoQ URLs (https://less.works/less/framework/coordination-and-integration and https://www.infoq.com/articles/blockers-defects-process-improvement/), which `meta.references` now spells differently.

## Checked

- Citations, checked by script: all 28 named rules end with exactly one `(claim: …)` or `(claims: …)` citation and nothing after it. Every cited id is a claim in research.json that some verdict names, and no rule cites a `-prior` claim.
- Verdict coverage: every `supported` verdict (23), every `new` verdict (escalate-when-forecast-to-miss-need-by-date, test-assumed-dependency, plan-for-late-dependency-delivery) and both `contradicted` verdicts have a rule under their own name. Every claim a verdict names is cited by some rule, except the two `-prior` claims.
- Strength: no rule is a MUST. Every rule that cites a refuted claim is at SHOULD or MAY: raid-entry-owner-due-date-status, internal-and-external-dependency-classes, azure-delivery-plans-dependency-conflicts, jira-plans-off-track-dependencies, test-assumed-dependency, gunnerson-plan-for-late-dependency and review-dependencies-regularly. The MAY rules keep their permissive claims (count-days, analyse-resolved-blockers, coordinate-directly, rescope).
- Contradicted rules are rewritten from the research: dependency-has-type-and-status and blocked-dependency-linked-to-affected-work are new wording at SHOULD from the claims the routing names, not their prior MUST text.
- Refuted parts are left out of the rules: the intermediate class between projects of one organisation, review "when a change is proposed", "across teams" for Azure, and Gunnerson's scouting through intermediate drops. The rationale says why.
- Slots: all four routed slots (`dependency-type-vocabulary`, `dependency-status-vocabulary`, `dependency-review-cadence`, `blocked-dependency-escalation-threshold`) are declared in `## Slots`, one item each, and each is named by its rule. No rule fixes a slot's value; the escalation rule's forums are examples of where to escalate, not the threshold.
- renames.json maps each slot verdict to the rule that names it. No rule was renamed or merged away.
- Overlaps: include-dependencies-in-status-reports and report-dependency-changes cite the same claim but require different practices (reports versus pushing changes). The same holds for flag versus link, logged-as-risk versus reviewed-against-milestones, and map-internal-and-external versus dependency-has-type-and-status (the rationale separates the control classification from the type vocabulary). No merge is owed.
- Owner list and routing: no real splits, no open questions and nothing left out, and the text settles nothing that belongs to the owner.
- `## A build must establish` has exactly one line per named rule (28, checked by script). `## A complete review must establish` lists all 24 SHOULD rules, the 4 MAY rules and the 4 slot checks.
- `cookr roles check`: ok, 28 rules, no findings. It compiles to builder, build-verifier, reviewer and review-verifier skills.
- Frontmatter: `summary` is 128 characters and describes the new text. `tags` fit. `platforms` is empty, which fits a method topic. `related` holds the four siblings the body links (risk-tracking, task-breakdown, milestone-scheduling, project-record-linking).
- Cross-guideline consistency: count-days-dependency-blocked (MAY) and keep-resolved-dependency-blockers (SHOULD) match task-breakdown's `blocker-records-dates` (MAY) and `keep-resolved-blockers` (SHOULD), as the rationale states.
- Scope: the intro scopes out software dependencies, the critical path, a team's own blocked tasks and record linking, each pointed to its sibling by an `[rdid](cookbook:uuid)` link.
- Rationale: it matches research.md's limitations (PMBOK, ISO 21502 and ISO 31000 unread; PRINCE2 secondary), and it frames the Magennis model and the fintech study at the strength the research gives them.
- Examples: the section is marked informative and is consistent with the rules.

## Lint

The /lint-artifact run passed 25 checks with 4 warnings and 0 failures, against `guideline-formatting/rules.md`. All frontmatter checks pass (FM-01 to FM-13), and the index entry and the `related` and in-text UUIDs resolve. The guideline checks pass: `gf-roled-parts`, `gf-named-rules`, `gf-rfc-keywords`, the conformance statement and scope, the slots, the informative markers, `gf-research-folder` and the change history.

The four warnings:
- `summary-complete-in-itself` / `summary-leads-with-most-important`: the summary under the H1 is one dense sentence of many clauses.
- `one-requirement-per-rule`: `dependency-has-type-and-status` asks for five fields in one rule, and `flag-at-risk-or-blocked-dependencies` and `escalate-unresolved-blocked-dependency` are long.
- `rules-are-verifiable` / `no-subjective-terms`: "short preset list" in `dependency-status-values` and in the `dependency-type-vocabulary` slot.
- `test-assertion-per-rule`: the rules have no explicit test assertion; the build bar restates each rule as a check.

The deterministic phase of `cookr lint` passes for all 401 artifacts. The lint run's repo-wide `cookr validate` reported `unknown-claim` errors only in other artifacts (`guidelines/testing…`), none in this one.

`RESULT: CLEAN — artifact passes all checks.`

lint: clean

verdict: fail

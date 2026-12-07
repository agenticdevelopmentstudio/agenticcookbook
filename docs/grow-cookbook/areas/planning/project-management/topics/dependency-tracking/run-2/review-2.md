# Review: dependency-tracking

## Findings

none

## Checked

- The diff this round touches two places: the `reduce-dependencies-before-tracking` build line and `meta.references`, where the research's own spellings of the LeSS URL (https://less.works/less/framework/coordination-and-integration) and the InfoQ URL (https://www.infoq.com/articles/blockers-defects-process-improvement/) were added. The guideline folder matches the draft in both places.
- `a-build-must-establish.md` line 28 now reads "the teams and their technical architecture are organised to minimise the dependencies between teams". That is the rule (`rules.md` line 48) with nothing added, and it asks for nothing that the cited claims (reduce-dependencies-by-team-design, less-minimise-dependencies-feature-teams, each-dependency-halves-on-time-chance) do not hold.
- The two added `meta.references` URLs are sources in research.json (the citations of the LeSS and InfoQ claims). The older spellings stay beside them because they are base text. Nothing is lost, and no rule depends on which spelling is used.
- The disputed sentences of R1.2 were checked against the claims they sit next to, to see whether any is a factual error against a cited claim. None is. jira-plans-off-track-dependencies (the red arrow or chain icon) is still stated correctly, and the Jira Plans sentence only adds to it. tracker-health-on-track-at-risk-off-track's basis (the health set applies to projects) matches the "No tracker" bullet's second sentence. raid-entry-owner-due-date-status (owner, due date, status) matches the RAID-log bullet. No claim says the opposite of "GitHub recommends automating updates" or "links nothing".
- The dispute's premise was checked against stage 5 (`.claude/skills/grow-cookbook/references/stage-5.md`, steps 1.2 and 1.3, and `scripts/prompts/lossless-judge.md`). `cookr roles lossless` counts any base sentence that is no longer present as missing. Such a sentence can only be dropped through an `obsolete` entry, and the judge passes that entry "only when its reason is true of the research". The research does not make any of these sentences or URLs obsolete. Every one of them is a line of the base text (current.md lines 37, 41, 46-47, 110, 118-120 and 199-204), so removing them would fail the topic at stage 5.
- `cookr roles check`: ok. 28 rules, no findings, and it compiles the builder, build-verifier, reviewer and review-verifier skills. Each named rule still has exactly one build line.

## Rulings

- R1.1: fixed — the build line for `reduce-dependencies-before-tracking` now matches its rule word for word: teams and their technical architecture organised to minimise the dependencies between teams. The per-dependency removal requirement is gone.
- R1.2: disputed-accepted — every flagged sentence and URL is base text that sits only in informative parts (the how-to and the references). No rule rests on any of them, and none contradicts a cited claim. Stage 5's lossless gate lets a base sentence go only as `obsolete` with a reason the research makes true, and the research makes none of these obsolete, so removing them would fail the topic. The rules are still written from the research alone. The author did take the one fix the gate allows: the research's spellings of the LeSS and InfoQ URLs are now in `meta.references`.

## Lint

The /lint-artifact run (lint-artifact v2.0.2, against `guideline-formatting/rules.md`) found 0 failures and 1 warning; its summary line reads Pass: 17. It checked frontmatter FM-01 to FM-13 and FM-11a. It also checked GF-01 to GF-03, `gf-named-rules`, `gf-rule-cites-research`, `gf-research-folder`, `gf-roled-parts`, the slots, the informative markers, the references marking and the heading levels. `cookr validate` reports no findings for this artifact. The failures it prints belong to other guidelines (unknown-claim citations under `testing/`).

The warning:
- GF-04: there is no `## Compliance` section. "A complete review must establish" and "A build must establish" fill that role.

`RESULT: CLEAN — artifact passes all checks.`

lint: clean

verdict: pass

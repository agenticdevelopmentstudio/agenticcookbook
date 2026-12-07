# Review: dependency-tracking

## Findings

- `rationale.md`, second paragraph, first sentence ("No source makes any field or practice mandatory for every dependency, so no rule is a MUST."): this contradicts the research. Four cited quotes say "must": `ntt-owner-and-date` ("every dependency must have an owner"), `projectone-date-agreed-supplier-consumer` ("Dependencies must have an achievable and agreed delivery date"), `projectone-regular-monitoring` ("must regularly monitor the dependencies fulfilment") and `apm-joint-identification` ("SEs and PMs must work together"). The research's own limitation is narrower: "no primary source fixes the fields of a dependency record". Fix: say that the "must" wording comes only from two consultancy articles (NTT DATA, Project One) and one practitioner SIG (APM / INCOSE UK, which disclaims an official APM position), that no standard or method owner matches it as a mandate, and that no primary source fixes a dependency record's fields, so no rule is a MUST.
- `rules.md`, `reduce-dependencies-before-tracking` (also named in `a-build-must-establish.md` and `a-complete-review-must-establish.md`): the name overpromises (rule-ownership-and-strength `overpromising-name-renamed-with-alias`). It implies an ordering, minimising dependencies before tracking them, that the rule text and its claims (`govs002-minimise-dependencies`, `dora-loosely-coupled`, `less-feature-teams-minimise`, `magennis-each-dependency-halves`) never state. The review bar has to add a line to undo that reading. No other rule name outruns its text: `dependency-owner-agreed-on-both-sides` matches "with its ownership agreed", and the supplier's side is `dependency-confirmed-by-other-side`. Fix: rename the rule to one that matches its text, such as `minimise-dependencies-between-teams`. Add `"reduce-dependencies-before-tracking": "<new-name>"` to `renames.json`, and update the build-bar line, the review-bar lists and the rule-specific review-bar line.
- `rules.md`, `at-risk-dependency-logged-as-risk`, and the scope paragraph in `intro.md`: the rule sends a dependency's threats to "the risk register", but nothing links to [risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63). That sibling guideline is the home of the risk register, and this guideline already lists it in `related` (rule-ownership-and-strength `one-home-per-concept`; cookbook-compliance `should-reference-guideline-inline`). The intro's scope paragraph hands milestone scheduling and record linking to their sibling topics with links, but says nothing about risk handling. This is the only instance: the other sibling concepts used (milestone chains, record linking) are already linked. Fix: in the intro's scope paragraph, add that running the risk register belongs to risk tracking (`[adc.guideline.planning.project-management.risk-tracking](cookbook:a55182ef-3144-407c-b64a-6377f37f5c63)`), or link it inline in the rule text before the citation.

## Checked

- Every named rule ends with exactly one `(claim: …)` or `(claims: …)` citation with nothing after it. All 31 rules were parsed by script.
- Every cited claim id exists in research.json and is named by some verdict. No rule cites a `-prior` claim.
- Every `supported` and `new` verdict (28 supported, 3 new: `keep-one-source-of-truth-for-a-dependency`, `close-dependency-when-delivery-accepted`, `define-how-teams-interact-on-a-dependency`) has a rule of the same name. Every claim a verdict names is cited by at least one rule.
- Strength: no rule is a MUST. The three claims the second check refuted (`jira-flag`, `linear-update-staleness`, `team-topologies-define-interaction`) are cited only by SHOULD rules (`dependency-status-values`, `flag-at-risk-or-blocked-dependencies`, `record-blocker-reason`, `stale-status-is-a-signal`, `define-how-teams-interact-on-a-dependency`). No claim had a citation dropped.
- The MAY rules (`close-dependency-when-delivery-accepted`, `count-days-dependency-blocked`, `analyse-resolved-blockers`, `coordinate-directly-with-the-other-team`, `rescope-to-remove-difficult-dependency`) rest on claims whose trust basis calls them permissions or offered techniques.
- Each rule's content follows its claims. Spot checks: the APM statement form in `test-assumed-dependency`; Project One's "before the dependency is agreed" in `need-by-date-agreed-with-source`; GovS 002's risks, issues and decisions in `include-dependencies-in-status-reports`; PRINCE2's forecast exception in `escalate-when-forecast-to-miss-need-by-date`; and Tkalich's support functions and external entities in `map-internal-and-external-dependencies`.
- `magennis-each-dependency-halves` (trust 30, "used only as illustration beside the sourced practice") is cited beside three stronger claims in `reduce-dependencies-before-tracking`, and the rationale says it is used only for its direction. This matches the research's stated use.
- Routing: no Replace, no Leave out, no real splits, no open questions. All four slots (`dependency-type-vocabulary`, `dependency-status-vocabulary`, `dependency-review-cadence`, `blocked-dependency-escalation-threshold`) are declared in `## Slots`, each with example values. Each is named by its rule, and no rule fixes a slot's value. PRINCE2's one-month tolerance appears only as an illustration in the rationale.
- renames.json maps each slot verdict name to the rule that names the slot, consistent with the routing.
- Overlaps: I checked every pair of rules that share a claim. None requires the same practice. Each pair:
  - `track-dependency-availability-and-status`: monitoring for the dependency's whole life plus change control. `review-dependencies-at-regular-points`: the cadence of review points.
  - `dependency-has-type-and-status`: which fields a record holds. `dependency-status-values`: the status field's vocabulary.
  - `flag-at-risk-or-blocked-dependencies`, `blocked-dependency-linked-to-affected-work` and `record-blocker-reason`: flag, link and reason are separate acts.
  - `escalate-unresolved-blocked-dependency` and `escalate-when-forecast-to-miss-need-by-date`: different triggers.
  - `test-assumed-dependency` and `plan-for-late-dependency-delivery`: testing an assumption versus contingency for a late delivery.
  - `dependency-owner-agreed-on-both-sides` and `dependency-confirmed-by-other-side`: the consumer's owner versus the supplier's agreement.
- `## A build must establish` has exactly one line per named rule (`cookr roles check`: ok, 31 rules, no findings). The review bar lists all 26 SHOULD rules and all 5 MAY rules, and checks each slot-naming rule against its slot.
- Frontmatter: `summary` was rewritten for the new text (156 characters). `tags` fit the text and share `project-management` and `escalation` with the sibling topics. `platforms` is empty, which suits a process guideline. `related` resolves to risk-tracking, task-breakdown, milestone-scheduling and project-record-linking. The in-text `cookbook:` links resolve.
- Informative parts (how-to, Examples, Rationale, References) say so. The how-to's tool comparisons match the tracker claims. The example dependency statement follows the APM form.
- Template: an intro with a summary paragraph and scope paragraph, a conformance statement, roled parts in order, and all 27 research sources listed in References and `references`.
- Sibling topics: no finding for another topic.

## Lint

Lint of Dependency Tracking (guideline v1.0.2), run on its compiled doc with cookr as specified.

- [PASS] FM-01 through FM-13: frontmatter, `id`, index entry, required fields, H1 matching `title`, `cookr validate` passing (related UUIDs and `cookbook:` links resolve), Change History, and no placeholder text.
- [PASS] GF-01 through GF-04: summary statement, conformance statement and scope, structured body, `gf-rfc-keywords`, `gf-named-rules`, `gf-roled-parts`, `declare-values-left-to-implementer`, `informative-part-says-so`, `references-marked-normative-or-informative`, `gf-research-folder`, `gf-change-history`.
- [WARN] single-h1: the compiled doc has a front-matter `title` and an `# Dependency Tracking` H1. This is standard compile output.
- [WARN] range-for-left-values: lint reports that only `blocked-dependency-escalation-threshold` and `dependency-review-cadence` give example values. On my reading, the type and status slots also list examples.

```
=== LINT SUMMARY ===
Artifact: dependency-tracking
Type: guideline
Pass: 24 | Warn: 2 | Fail: 0
RESULT: CLEAN — artifact passes all checks.
```

lint: clean

verdict: fail

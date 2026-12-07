# Review: decision-records

## Findings

none

## Checked

- The only text changed this round is step 2 of `writing-a-decision-record.md`. Its Y-statement sentence now names the context, the concern, the chosen option, the rejected options, the quality achieved and the accepted downside in one sentence. That matches `y-statement-neglected-alternatives` ("records, in one sentence, the context, the concern, the option chosen, the alternatives neglected, the quality achieved and the downside accepted"). "Leaner than Nygard's five sections" follows from `y-statements-leaner`. The part is informative, so it adds no requirement.
- The step-2 sentence still holds the content of the `moved` lossless entry ("A Y-statement puts the context, the requirement, the chosen option, the rejected options and the accepted downside in one sentence."). The rejected options it drops from "still records the alternatives not chosen" are still named.
- `lossless.json` now records "Above all, checks that …" as a `follows` entry of `acknowledge-contradicted-decisions`, not as `moved` to `what-a-reviewer-looks-for`. This is the remedy the judge named. Its reason says the three checks are carried in `what-a-reviewer-looks-for`, which I confirmed. It also says the ranking came from the replaced MUST rule. Under criterion 5, the routing replaced that rule at SHOULD, so no rule outranks the others.
- "Following it means keeping every MUST rule below …" stays a `follows` entry of `acknowledge-contradicted-decisions`. Its reason names the intro sentence that carries the SHOULD-or-state-departure clause, and I confirmed that sentence is in `intro.md`.
- `cookr roles check` gives ok, 29 rules and no findings. `cookr roles lossless --base f7736c69… --draft` gives judged-fail 0. The rest of what it lists is unjudged entries, which stage 5's judge settles.
- No rule text, frontmatter, bar part or rationale changed this round, so the round-2 checks still stand.

## Rulings

- L2.1: disputed-accepted. The author is right. The judge's remedy is a `moved` entry to intro, and `cookr roles lossless` refuses it because the intro clause has no MUST. No MUST is left to name: `acknowledge-contradicted-decisions`, the only MUST rule, was replaced at SHOULD from `aws-immutable-after-accept-or-reject`, `fowler-status-lifecycle` and `azure-append-only-supersede`. The SHOULD-or-depart clause is carried in `intro.md`, and the `follows` entry's reason names that sentence, so nothing is lost.
- L2.2: fixed. The entry is now a `follows` entry of `acknowledge-contradicted-decisions`, which is the judge's remedy. Its reason accounts for the "Above all" priority, which came from the replaced MUST rule.
- L2.3: fixed. `writing-a-decision-record.md` step 2 now states the Y-statement's one-sentence structure as `y-statement-neglected-alternatives` claims it: context, concern, chosen option, rejected options, quality achieved and accepted downside.

## Lint

lint-artifact v2.0.2, guideline `decision-records` 1.0.1: Pass 28 | Warn 5 | Fail 0.
- FM-01 to FM-13 all pass. `cookr validate` reports nothing for this artifact.
- All guideline checks pass: summary, scope and conformance, structured rules, RFC keywords, named rules with `rule_aliases`, research citations, roled parts, informative markings, references, heading levels and change history.
- [WARN] summary-complete-in-itself / gf-summary-statement: the summary is one dense paragraph that restates the rules.
- [WARN] scope-holds-no-requirements: scope and conformance share the summary's paragraph, and the conformance sentence uses SHOULD.
- [WARN] keep-rule-lists-short: "When to record and who decides" has 8 rules, one over the soft limit of 7.
- [WARN] test-assertion-per-rule: the rules have no test assertions of their own. The build bar covers all 29 rules, one line each.
- [WARN] GF-04: there is no `## Compliance` part. The review-bar and build-bar parts cover that role.
RESULT: CLEAN — artifact passes all checks.
lint: clean

verdict: pass

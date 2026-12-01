# Write brief: {{topic}}

Today is {{today}}.
Artifact: {{repo}}/{{artifact}} ({{kind}})
Research: {{repo}}/{{artifact}}/research/research.md and research.json. Write
from these alone: not from the current text, the devteam's text or memory.
Second check: {{topic_dir}}/second-check.md (its corrections are below).
Owner list: {{topic_dir}}/owner-list.md.
Routing: {{topic_dir}}/routing.md (what the rules settled; below).
cookr, this checkout's own (never an installed one): {{cookr}} <command>

{{criteria}}

Write one roled guideline, as a single markdown doc with frontmatter, that:
- keeps every rule whose verdict is `supported`, reworded only where the
  research says it is wrong or unclear, at the strength of its weakest cited
  claim;
- adds a named rule for every `new` verdict, at the strength of its weakest
  cited claim;
- leaves every rule on the owner list below worded exactly as its prior
  text, citing its `<rule-name>-prior` claim: `(claim: <rule-name>-prior)`.
  Where the prior text has no MUST, SHOULD or MAY, put one lead-in in front of
  it carrying the keyword the old text implied, and keep the text after it
  word for word;
- settles none of the open questions on the owner list;
- follows {{repo}}/cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md,
  gf-roled-parts and gf-named-rules: an intro; a `## Rules` section of
  named rules `- **kebab-name**: … MUST|SHOULD|MAY …`; how-to and example
  sections; `## What a reviewer looks for`;
  `## A complete review must establish`; `## A build must establish`;
  `## Rationale`; `## References`; `## Change History`;
- gives `## A build must establish` exactly one line per named rule,
  `` - `rule-name`: … ``, and no line naming anything that is not a named
  rule of `## Rules` (`cookr roles check` refuses a rule with no line and a
  line naming no rule);
- cites research exactly as `cookr validate` enforces it: every named rule
  ends with one citation, `(claim: <id>)` or `(claims: <id>, <id>)`, with
  nothing after it, not even a full stop; only one citation per rule;
  every id is a claim `id` in research.json that some verdict names
  (gf-rule-cites-research);
- {{frontmatter}}

Edit only the draft. Never edit research, the owner list or another topic.
A finding you think is wrong is disputed, not obeyed: see the round sections
below, when there are any.

Verdicts:
{{verdicts}}

Second-check corrections, refuted (criteria 3 applies to these claims):
{{refuted}}

Second-check corrections, citation dropped (the claim stands; its strength is unchanged):
{{dropped}}

Owner list:
{{owner}}

Routing:
{{routing}}

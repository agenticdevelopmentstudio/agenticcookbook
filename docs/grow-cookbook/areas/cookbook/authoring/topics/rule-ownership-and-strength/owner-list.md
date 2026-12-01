# Owner list: rule-ownership-and-strength

For each rule below, only the rule's wording is exempt from review; everything else about it is reviewed as usual.

## Prior rules the research could not support

- **unsupported-rule-returns-to-team** — verdict `unsupported` (claims: unsupported-rule-returns-to-team-prior, grade-no-recommendation-when-too-speculative, gps-ungraded-statements-must-be-distinguishable, who-unreviewed-recommendations-updated). Prior text, kept word for word: "An unsupported rule leaves the cookbook and returns to the team as its own policy." It has no RFC keyword: stage 3 keeps it word for word and may put one lead-in in front of it carrying the keyword the old text implied. lead-in: "The cookbook MUST keep this true:" (the one change the reviewer accepts)
  - against: When confidence is too low, a GRADE panel makes no recommendation at all rather than handing the question to someone else.
  - against: GRADE methodologists say users must be able to tell whether a recommendation rests on graded evidence; a good practice statement is labelled, for example 'Ungraded'.
  - against: WHO requires recommendations that were not based on rigorous evidence review to be updated by its evidence process, giving priority to contested areas and areas with new evidence.
- **overlapping-rules-merge-at-lower-strength** — verdict `unsupported` (claims: overlapping-rules-merge-at-lower-strength-prior, grade-lowest-critical-outcome-sets-certainty, iso-identical-wording-identical-provisions). Prior text, kept word for word: "and overlapping rules merge at the lower strength." It has no RFC keyword: stage 3 keeps it word for word and may put one lead-in in front of it carrying the keyword the old text implied. lead-in: "When two rules overlap, the cookbook MUST keep this true:" (the one change the reviewer accepts)
  - against: When several critical outcomes bear on one recommendation, GRADE takes the lowest certainty among them as the overall certainty.
  - against: ISO/IEC uses identical wording for identical provisions and avoids synonyms.

## Open questions

- Where an unsupported rule goes: back to the team as its own policy (the rule as written), kept in the cookbook as a clearly labelled ungraded statement (GRADE good practice statements), or dropped with no recommendation (GRADE 6.1.4); the sources allow the last two and say nothing of the first.
- At which strength overlapping rules merge: the lower (the rule as written), or the strength the merged rule's own evidence supports after it is re-researched; GRADE's 'lowest quality of evidence for any of the critical outcomes' is the nearest analogue but is about certainty, not about merging rules.
- Whether a tool convention alone earns SHOULD (strength-follows-evidence): no source names a tool convention as a ground for a recommendation; RFC 2026 counts 'generally accepted technical wisdom', which the owner may read as covering it.
- Whether a recorded reason is required to differ from a SHOULD or only that the implications be weighed (RFC 2119 asks only weighing; RFC 9325 and RFC 2026 ask for documented or justified reasons); the same question is open in requirement-keywords.
- What makes a rule name 'overpromising' and so due for a rename: no source defines the trigger; RFC 9110 and ESLint rename for other reasons (a registered alias, a replaced rule).
- Whether a safety-duty MUST needs GRADE-style criteria (a paradigmatic situation with low regret if later evidence disagrees) or only a label; GRADE gives both, the rule as written gives only the label.
- Whether a team may differ from a MUST by not claiming conformance (ISO/IEC 3.3.3 ties 'no deviation' to claiming conformance; RFC 2026 9.1 allows a recorded variance), or never, as conventions.md says.

# Lossless failure after round 3

`cookr roles lossless` failed hard in stage 5.

## Findings

- Lossless failure: "**no-mixed-case-negation-or-may-not**: A rule SHOULD NOT pair an uppercase keyword with a lowercase not, as in 'MUST not', and SHOULD NOT write 'MAY NOT', which is not a keyword and cannot express a prohibition; a prohibition is written MUST NOT. (claims: idnits-mixed-case-not, idnits-may-not, oasis-may-not-not-keyword, iso-no-may-not)" (moved to ['no-mixed-case-negation', 'what-a-reviewer-looks-for']): the matched clause drops its SHOULD NOT (in "with no 'MUST not' and no 'MAY NOT' which is not a keyword and cannot express a prohibition")

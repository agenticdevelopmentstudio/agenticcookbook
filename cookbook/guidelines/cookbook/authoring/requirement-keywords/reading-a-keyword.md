
This part is informative. The table says what a keyword means once it is written.

| Keyword | Meaning | Lint finding when broken |
|---------|---------|--------------------------|
| MUST | Absolute requirement | FAIL |
| MUST NOT | Absolute prohibition | FAIL |
| SHOULD | Recommendation; deviate only after weighing the implications | WARN |
| SHOULD NOT | Negative recommendation; do it only after weighing the implications | WARN |
| MAY | Left to choice | none, at most a note |

Every deviation from a SHOULD or a SHOULD NOT is made only after its implications are weighed.

What earns a rule its MUST or SHOULD in the first place, and who decides each kind of statement, is set by [adc.guideline.cookbook.authoring.rule-ownership-and-strength](cookbook:0eab597e-13c6-4678-ac9f-4384d1aec25d).


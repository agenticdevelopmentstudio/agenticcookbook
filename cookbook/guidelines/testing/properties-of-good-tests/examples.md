
This section is informative; the vectors below are an illustration, not a required format.

A set of test vectors for a function that rounds a price to cents, each a complete case with its own inputs and expected result:

| Name | Input | Expected result |
|---|---|---|
| rounds-half-up-at-the-third-decimal | 2.345 | 2.35 |
| keeps-a-whole-amount-unchanged | 7 | 7.00 |
| rounds-a-negative-amount-toward-zero-at-half | -2.345 | -2.34 |

Each vector names the one behaviour it checks, states one observable output, shares nothing with the others and runs as its own test, so a failure of the third reports only that negative amounts round the wrong way.


## pg-istqb-traceability
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote (CTFL v4.0.1 §1.4.4) gives the reason for traceability as "effective test monitoring and test control" and calls it "important". The coverage purpose comes from the next sentence ("Accurate traceability supports coverage evaluation"), and the quote never says "requirements and other source documents", so the quote does not carry the claim's "so coverage can be evaluated".
- correction: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

## ks-pw-role-with-accessible-name
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Locators page says this word for word ("should usually pass the accessible name as well"). The claim's "usually" matches the source's strength.

## ev-kcd-byrole-number-one
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only "*ByRole is the number one recommended approach". It says nothing about the accessible name, and nothing about using the wrong query being a high-importance mistake. The article does say both elsewhere ("Using the wrong query — Importance: high" and the `name` option), but not in this quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

## ks-pw-no-positional-locators
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In context, "These methods" are locator.first(), locator.last() and locator.nth(), so the claim matches the source.

## ks-tl-testid-last
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The About Queries page says this word for word about getByTestId. The claim's scope and strength match.

## ks-pw-test-id-when-no-role-or-text
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Locators page says this word for word in the test id section.

## bp-cy-contains-when-content-matters
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Cypress Best Practices "Text Content" section says this word for word, and the claim restates it faithfully.

## ks-wdio-no-manual-assertions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The WebdriverIO Best Practices page says this word for word.

## bp-pw-web-first-assertions-wait
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Playwright Best Practices page says this word for word.

## bp-cy-lint-fixed-waits
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Cypress Best Practices page says this word for word, followed by "before tests ever run". The rule is specific to eslint-plugin-cypress.

## bp-cy-multiple-assertions
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only "add multiple assertions". The claim's "not written like a unit test" comes from the separate anti-pattern line just before it ("Anti-Pattern: Acting like you're writing unit tests"), not from this quote.
- correction: refuted (quote-found yes, supports-claim partly); trust 68 -> 48; a rule citing it cannot carry MUST

## bp-pw-ci-artifacts-sensitive
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only "artifacts can hold credentials and tokens; treat them as sensitive". The claim's "uploaded only to trusted stores or encrypted" comes from the next sentence on the page ("make sure that you only upload them to trusted artifact stores, or that you encrypt the files before upload"), which the quote leaves out.
- correction: refuted (quote-found yes, supports-claim partly); trust 74 -> 54; a rule citing it cannot carry MUST

## ks-cy-assertions-log-values
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports only the second half, that assertions and failing chained commands can print values. "Logs key names" comes from the sentence before it, and that sentence is about cy.env() specifically ("cy.env() logs the key names you ask for and never the values"), not Cypress in general.
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## pg-gh-no-structured-secrets
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The GitHub "Secure use reference" page says this word for word. The claim restates its reason (exact-match redaction) and its fix (one secret per value).

## pg-owasp-secrets-detection-before-commit
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The OWASP cheat sheet says this word for word. The claim's "can" fits the source's softer "Consider".

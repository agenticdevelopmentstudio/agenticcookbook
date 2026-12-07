## From requirement-keywords's review
- R1.2: Sibling guideline, for routing (criteria 7): `cookbook/guidelines/cookbook/recipe-quality/behavioral-requirements` (related to this guideline by UUID 04fe1298-…) still states the practices this topic's research contradicted or made a slot, so the two guidelines conflict (recipe-quality cross-recipe-consistency / cookbook-compliance). Every instance:
  1. `must-use-rfc-keywords-for-normative-statements` (MUST on keywords) conflicts with `gf-rfc-keywords` (SHOULD; normative text does not need the keywords).
  2. `must-write-rfc-keywords-in-all-caps` (fixes UPPERCASE) conflicts with the `keyword-case-convention` slot and `keyword-case-follows-convention`.
  3. In `must-use-keywords-with-defined-semantics`, the SHOULD and SHOULD NOT entries require that a deviation "MUST be documented". That conflicts with `follow-must-address-should-checks` (documenting a skip is SHOULD; the claim was refuted) and with RFC 2119's weighing as `should-is-recommendation` and the two weigh rules state it.
  4. That same rule lists REQUIRED, SHALL, SHALL NOT, RECOMMENDED and OPTIONAL as usable keywords. That conflicts with `use-core-keyword-subset` (the five core keywords, MUST rather than SHALL).
  Fix: route to the behavioral-requirements topic, to be aligned with this guideline. This topic has nothing to change for it.

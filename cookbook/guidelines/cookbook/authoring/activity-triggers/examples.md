
This part is informative.

A guideline's triggers, in its meta:

```yaml
triggers:
  - schema-design
  - database-operations
  - performance-optimization
```

When an agent is about to write tests, it queries `writing-tests` and gets the specific testing guidelines tagged with it, instead of all of them. When it is about to call an API, it queries `api-integration` and gets the relevant networking and security guidelines.

An agent that is about to write tests for an API client queries two triggers at once and loads the union:

```text
writing-tests ∪ api-integration  →  every guideline tagged with either value
```

A rename kept resolvable (a sketch, in SKOS terms):

```text
prefLabel:   ui-implementation
altLabel:    ui-work            (old value; still resolves to the new one)
historyNote: 2026-11-21 renamed from ui-work
```

A `pre-pr` set might cover testing completeness, accessibility and security headers, checks too slow or too broad for every commit.


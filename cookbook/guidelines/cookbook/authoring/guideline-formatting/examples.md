
This part is informative: the examples below show the rules applied, and the rule text inside them is sample text.

A rules part with two named rules, each citing its claims at its end:

```markdown
## Rules

- **index-foreign-keys**: Every foreign-key column MUST have an index. (claims: fk-index-postgres, fk-index-sqlite)
- **name-indexes-by-columns**: An index SHOULD be named for the table and columns it covers. (claim: index-naming-convention)
```

The build-bar lines that go with them, one per rule:

```markdown
## A build must establish

- `index-foreign-keys`: every foreign-key column has an index.
- `name-indexes-by-columns`: every index is named for its table and columns.
```

A slot, and the rule that names it rather than fixing a value:

```markdown
## Rules

- **index-name-prefix**: An index SHOULD be named with the prefix the team sets in `index-prefix`. (claim: index-naming-convention)

## Slots

- `index-prefix`: the prefix every index name starts with; it takes a short lowercase word such as `idx` or `ix`.
```

A rule that is not named, and one whose citation is not at its end, both of which `cookbook-project guidelines roles check` reports:

```markdown
- Every foreign-key column MUST have an index. (claim: fk-index-postgres)
- **index-foreign-keys**: Every foreign-key column MUST have an index (claim: fk-index-postgres), on every table.
```

One team's `change-history-format` setting, a table, newest first, where each version is one change history row:

```markdown
| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.0 | 2026-12-06 | Mike Fullerton | Added the slots role and the rules for values left to the team |
| 1.0.0 | 2026-11-21 | Mike Fullerton | Initial creation |
```



This section is informative; the files illustrate the rules and are not required forms.

A root `AGENTS.md`:

```markdown
## Commands

- Build: `npm run build`
- Test one file: `npm test -- path/to/file.test.ts`
- Integration tests need `DATABASE_URL` set; see `.env.example`

## Limits

- Never edit files under `packages/*/generated/`. Run `npm run codegen` in the package instead.
- Ask first before adding a dependency.
```

A wrapper at `.claude/CLAUDE.md` for the same repository:

```markdown
@../AGENTS.md
```

A wrapper beside a nested file, at `packages/api/CLAUDE.md`:

```markdown
@AGENTS.md
```

| Instruction | Reading |
|---|---|
| "Run `npm test` before committing", not "Test your changes" | The reader can check whether it was done |
| "Format with two-space indentation", where the formatter does it | The tool already enforces it, so the line adds nothing |
| A copied tree of `src/` | The agent reads the names itself |
| "`lib/` is vendored; its patches live in `patches/`" | The names alone do not say so |


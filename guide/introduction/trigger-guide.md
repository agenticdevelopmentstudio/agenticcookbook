---
id: 9250b0f3-b101-422b-8d40-9596493ef3b5
title: "Trigger Guide"
type: reference
version: 1.0.3
status: draft
language: en
created: 2026-04-09
modified: 2026-12-30
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "Activity-based trigger system for filtering guidelines by what an AI agent is currently doing."
platforms: []
tags:
  - triggers
  - agent-workflow
  - guidelines
depends-on:
  - guide/introduction/conventions.md
related: []
references: []
approved-by: ""
approved-date: ""
---

# Trigger Guide

Activity-based trigger system for filtering guidelines by what an AI agent is currently doing. Instead of loading every guideline into context, agents query by activity to get the 10-20 that matter right now.

## Purpose

The cookbook has hundreds of guidelines across many categories. Principles are fewer, but still too many to load for every task: each names the few `activities` it is routed at (see the conventions). Guidelines are numerous and specific, and most are irrelevant to any given task. Loading all of them wastes context and dilutes signal.

Triggers solve this. Each guideline declares the activities where it's relevant. An agent about to write tests queries `writing-tests` and gets ~12 guidelines instead of all of them.

## Canonical Triggers

| Trigger | When It Fires | Example Guidelines |
|---------|--------------|-------------------|
| `writing-tests` | Writing or modifying tests | test-pyramid, unit-test-patterns, properties-of-good-tests |
| `error-handling` | Adding try/except, catch, error paths | error-responses, retry-and-resilience, feedback-patterns |
| `new-module` | Creating a new file, module, or package | linting, scope-discipline, api-design |
| `api-integration` | Calling external APIs (REST, GraphQL, gRPC) | input-validation, cors, timeouts, rate-limiting |
| `ai-api-integration` | Calling AI/ML provider APIs specifically | ai-provider-observability, ai-cost-management |
| `data-modeling` | Defining types, schemas, database tables | concurrency, immutability, privacy |
| `database-operations` | Writing queries, migrations, transactions | sqlite-best-practices, indexing, query-optimization |
| `ui-implementation` | Building UI components or layouts | layout, color, typography, accessibility |
| `authentication` | Implementing auth flows, tokens, sessions | authentication, authorization, token-handling |
| `input-handling` | Processing user input, form data, file uploads | input-validation, form-design |
| `networking` | HTTP clients, WebSockets, retry logic, caching | caching, retry-and-resilience, timeouts, transport-security |
| `concurrency` | Threads, async/await, locks, queues | concurrency, immutability, background-tasks |
| `logging` | Adding log statements, analytics events | logging, analytics, sensitive-data |
| `security-review` | Reviewing code for security concerns | authentication, input-validation, secure-storage, privacy |
| `performance-optimization` | Optimizing hot paths, queries, rendering | caching, indexing, query-optimization, concurrency |
| `accessibility` | Screen readers, keyboard nav, contrast, Dynamic Type | accessibility, animation-motion, touch-click-targets |
| `internationalization` | Localization, RTL, locale formatting | localization, rtl-support |
| `feature-flags` | Adding or managing feature flags | feature-flags, ab-testing, debug-mode |
| `platform-integration` | Deep links, notifications, widgets, sharing | deep-linking, notifications, widgets-and-glanceable-surfaces |
| `code-review` | Reviewing code quality, structure, patterns | scope-discipline, properties-of-good-tests, post-generation-verification |
| `pre-commit` | Final check before committing code | linting, atomic-commits, bulk-operation-verification |
| `pre-pr` | Final check before opening a pull request | test-pyramid, flaky-test-prevention, accessibility, security-headers-checklist |
| `dependency-management` | Adding, updating, or auditing dependencies | dependency-security, no-external-dependencies-in-core-librari |
| `configuration` | App settings, environment config, build config | deep-linking, shortcuts-and-automation, backup-and-recovery |
| `offline-support` | Offline-first patterns, sync, conflict resolution | offline-and-connectivity, sync-engine-design, conflict-resolution |
| `skill-authoring` | Writing Claude Code skills, rules, or agents | authoring-skills-and-rules, skill-checklist, agent-checklist |
| `recipe-authoring` | Writing or modifying cookbook recipes | recipe-quality guidelines |
| `artifact-authoring` | Writing or modifying cookbook artifacts (principles, guidelines, ingredients, recipes, cookbooks) | guideline-formatting, principle-formatting, requirement-keywords |
| `schema-design` | Designing database schemas, migrations | sqlite-best-practices, schema-evolution, sync-schema-design |

## Usage Pattern for AI Agents

### Escalating checkpoint pattern

The most effective usage is graduated — lightweight guardrails during active work, thorough review at natural checkpoints:

1. **Principles** — routed by activity. An agent that starts implementing, planning or researching finds the few principles that bear on that activity, never the whole list.

2. **Trigger-filtered guidelines** — loaded on demand based on current activity. When an agent is about to write tests, it queries `writing-tests` and gets ~12 specific testing guidelines. When it's about to call an API, it queries `api-integration` and gets the relevant networking and security guidelines.

3. **Pre-commit checklist** — a small mandatory set (~10 rules) triggered by `pre-commit`. Checked before every commit. Fast, focused, catches common issues.

4. **Pre-PR audit** — a broader set triggered by `pre-pr`. Checked once before opening a pull request. More thorough, covers testing completeness, accessibility, security headers.

The cost of checking is proportional to the stakes of the action.

### Querying triggers

The trigger index lives at `cookbook/index/triggers.yaml` (generated by `cookbook-project reindex`). It lists each guideline by its source folder, relative to `cookbook/`:

```yaml
writing-tests:
  - guidelines/testing/flaky-test-prevention/
  - guidelines/testing/properties-of-good-tests/
  - guidelines/implementing/testing/test-data/
  - guidelines/implementing/testing/test-doubles/
  - guidelines/planning/testing/test-pyramid/
  - guidelines/implementing/testing/testing/
  - guidelines/testing/the-testing-workflow/
  - guidelines/implementing/testing/unit-test-patterns/
```

An agent can query multiple triggers at once. The union of results gives the full set of relevant guidelines:

```
Activity: "add a new provider that calls an external API"
Triggers: api-integration + new-module + error-handling
Result: ~15 relevant guidelines
```

### Regenerating the index

After adding or modifying guideline triggers, regenerate:

```bash
cookbook-project reindex
```

The index is a generated artifact — do not edit it manually.

## Adding Triggers to a Guideline

Add a `triggers` field to the guideline's YAML frontmatter, after `approved-date`:

```yaml
approved-by: "cookbook-project 0.24.37"
approved-date: "2026-12-12"
triggers:
  - writing-tests
  - code-review
```

Rules:
- Use 1-5 triggers per guideline. More than 5 means the guideline is too broad or the triggers are too granular.
- Use only values from the canonical trigger table above.
- If a new trigger is needed, add it to this document first, then use it.
- Order triggers from most specific to least specific.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.3 | 2026-12-30 | Mike Fullerton | Principles are routed by activity, not always loaded |
| 1.0.2 | 2026-12-12 | Mike Fullerton | The trigger index is regenerated by `cookbook-project reindex` |
| 1.0.1 | 2026-11-09 | Mike Fullerton | The trigger index lists source folders, regenerated by cookr update |
| 1.0.0 | 2026-04-09 | Mike Fullerton | Initial creation |

# Routing

A fixture draft for owner_list.py: one rule per routing and status.

## Rules

- **replace-ok**: A step SHOULD be retried only when it is idempotent. (claims: src-a)
- **logs-are-structured**: Logs SHOULD be structured. (claim: src-b)
- **replace-kept**: Builds MUST take under a minute. (claim: replace-kept-prior)
- **replace-uncited**: Tests SHOULD run on every change. (claim: src-a)
- **return-kept**: Specs MUST name their owner. (claim: return-kept-prior)
- **slot-ok**: A reviewer MUST check in at the team's `review-cadence`. (claims: src-e)
- **slot-undeclared**: A team MUST set its `retry-budget`. (claim: src-f)
- **slot-kept**: A run MUST stop at its `step-cap`, 40 steps. (claims: slot-kept-prior, src-g)
- **split-ok**: A decision record SHOULD either stay immutable once accepted or be edited in place,
  naming which. (claims: src-h, src-i)
- **split-must**: A failure MUST be retried when transient, or never. (claims: src-j, src-k)
- **split-one**: Triage SHOULD relabel. (claim: src-l)
- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)

## Slots

- `review-cadence`: how often a reviewer checks in, in browser steps; a whole number above 0.
- `step-cap`: the most steps one run takes; a whole number above 0.

## Build bar

- `replace-ok`: only idempotent steps are retried.

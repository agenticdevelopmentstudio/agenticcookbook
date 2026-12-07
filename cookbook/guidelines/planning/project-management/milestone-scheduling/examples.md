
*This section is informative.*

A cycle check over the exported milestone links, followed by the critical path:

```python
from graphlib import TopologicalSorter, CycleError

# milestone -> the milestones it depends on
depends_on = {
    "api-freeze": {"start"},
    "docs-ready": {"api-freeze"},
    "beta": {"api-freeze"},
    "launch": {"beta", "docs-ready"},
}
# durations, in working days, of the work on each link
days = {("start", "api-freeze"): 15, ("api-freeze", "docs-ready"): 5,
        ("api-freeze", "beta"): 10, ("beta", "launch"): 5, ("docs-ready", "launch"): 3}

try:
    order = list(TopologicalSorter(depends_on).static_order())
except CycleError as err:
    raise SystemExit(f"cycle in milestone chain: {' -> '.join(err.args[1])}")

# in topological order: the earliest day each milestone is reached, and the link that sets it
earliest, via = {}, {}
for m in order:
    earliest[m] = 0
    for p in depends_on.get(m, ()):
        if earliest[p] + days[(p, m)] > earliest[m]:
            earliest[m], via[m] = earliest[p] + days[(p, m)], p
path = ["launch"]
while path[-1] in via:
    path.append(via[path[-1]])
print(earliest["launch"], path[::-1])   # 30 ['start', 'api-freeze', 'beta', 'launch']
```

Had `start` also depended on `launch`, the sort would have stopped with `cycle in milestone chain: api-freeze -> docs-ready -> launch -> start -> api-freeze` (graphlib lists each milestone followed by one that depends on it, starting from whichever node it reaches first).

A status update for one milestone:

```text
Status date:  2026-11-20
Milestone:    Beta
Status:       At risk
Baseline:     2026-12-01    Forecast: 2026-12-05 (+4 days)
Risk:         R-14 Load tests may fail on the new storage tier; mitigation in progress
Change:       Forecast moved 4 days after the API freeze slipped; launch still holds inside its contingency
```

A milestone given as work, and the same plan done as events with the work between them:

```text
As work (avoid):   "Build the export service"  (milestone, 3 weeks)
As events:         start -> [build export service, 15 days] -> Export service live (milestone)
```


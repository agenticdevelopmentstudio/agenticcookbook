
- A `triggers` value that is not admitted to the trigger vocabulary (not in the canonical table in `guide/introduction/trigger-guide.md`), or a candidate value used before the editor approved it.
- A new value nominated for an activity an existing value already covers, admitted with no editor's review of whether an existing value covers it, or not marked as a candidate while it waited.
- A classified guideline whose trigger count falls outside the range the team's `triggers-per-guideline` sets: more than its most, or fewer than its fewest.
- A vocabulary value with no scope note, or with no definition or an ambiguous or redundant one; a value with two meanings or two canonical labels; an activity with two canonical values; overlapping values whose scope notes do not say which applies.
- A value's description that does not use the words of the tasks it serves, or a value with no aliases from observed usage.
- A value with no history note giving its date of entry, or a change recorded with no date or no person responsible.
- A rename with no date in the history note, or one that drops the old value instead of keeping it as an alternative label.
- A change or retirement made with no look at the guidelines tagged with the value; a kept retired value not marked for retrieval only, or with no dated status change; a superseded value with no cross-reference to its successor; a value deleted while guidelines still carry it and no replacement was applied.
- No review policy for the vocabulary, or a review that did not count each value's guidelines against the policy's thresholds, or one that did not test the vocabulary.
- Tooling that accepts an unadmitted trigger value, misses a duplicate, or accepts a guideline whose frontmatter does not parse.
- An always-loaded tier holding material that only some tasks need, or an instruction file grown large instead of split.
- Trigger-filtered loading with no fallback for a task whose triggers miss.
- A commit check too slow or too large for the team's `pre-commit-set-size`, or no broader check before a change merges.
- A selection evaluation with no labelled task set, no tasks that should not load a guideline, no near misses, no held-out part, no re-run after a trigger text change, or no recall and precision reported.


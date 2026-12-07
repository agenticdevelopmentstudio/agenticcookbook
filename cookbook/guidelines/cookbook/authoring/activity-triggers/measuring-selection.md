
This part is informative.

1. Build the test collection before writing the trigger values and scope notes it tests: the guidelines, a set of tasks, and for each task the guidelines it needs, judged by reading the task, not the trigger word. Include tasks that should not load a given guideline, near misses among them. IIR's rule of thumb is a minimum of 50 information needs; skill-creator uses 20 queries. The size used is the team's to set.
2. Hold part of the set out from any tuning of values or scope notes (skill-creator splits 60/40 into train and held-out test).
3. Run each task's selection (several times where selection is not deterministic; skill-creator runs each query three times) and compare the guidelines loaded with the guidelines needed.
4. Report recall and precision per task and overall. The two trade off: loading every guideline gives recall 1 at very low precision.
5. Re-run the evaluation after every change to a value's name, description or scope note.


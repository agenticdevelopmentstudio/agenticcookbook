
- `pre-merge-repeat-runs`: how many times a new or changed test is run before it is merged, named by `repeat-new-tests-before-merge`; no source fixes it. It takes a whole number of at least 2. For scale, Gruber et al. estimate that 95% confidence that a passing test is not flaky takes 170 reruns on average, and Luo et al. note that a few reruns may not reveal a rarely flaky test.
- `flaky-test-priority`: the priority at which a test that fails intermittently is tracked, named by `fix-flaky-tests-at-team-priority`; no source fixes it. It takes a level of the team's bug priority scale, such as P1 (the team's earlier setting), or a limit on how long the test may stay unfixed, such as one week (Fowler's example of a quarantine time limit).


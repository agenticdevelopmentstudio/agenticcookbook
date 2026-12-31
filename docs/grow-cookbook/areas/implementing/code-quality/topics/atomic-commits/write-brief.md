## From agent-git-sessions's review

- R1.6: `must-pass-build-and-tests-before-commit` says the build MUST pass and existing tests MUST still pass before committing. `adc.guideline.implementing.source-control.agent-git-sessions` asks for unfinished work to be committed and pushed before a session ends (`push-before-session-ends`, `commit-small-and-often`). When that work does not build, an agent keeping both must leave it uncommitted. The rule needs a carve-out for saving work on a session's own branch.
  Settled 2026-12-31, ahead of this topic's research: `must-pass-build-and-tests-before-commit` now excepts a commit that saves a session's unfinished work on the session's own branch as the session is about to end. Keep that exception when the topic is written from research.

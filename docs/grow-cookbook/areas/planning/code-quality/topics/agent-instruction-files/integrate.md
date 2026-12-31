# agent-instruction-files: integrate

integrated: 2026-12-31

- Lossless against `base.txt`: exit 0 (56 entries judged pass: 39 moved, 14 follows, 3 dropped).
- Review: 2 rounds, passed at round 2, lint clean.
- `team_return.py`: nothing returned; the slot `instruction-file-size-limit` has no prior value.

## For the owner

- No `owner-decides` warning and no real split.
- `must-ship-root-instruction-file`, `must-state-build-test-run-commands` and `must-stay-concise` are now SHOULD rules under new names, with the old names as aliases: no source requires them.

## Log

- `cookbook-project check` exits 0 after `reindex`; no count changed.

# Integrate: vibe-code-antipatterns

## Log

- Step 1, lossless: `cookr roles lossless cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns --base 96dfae3dbda4c89410e37a979a4247c231460507` printed `✗ cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns is not in 96dfae3dbda4c89410e37a979a4247c231460507`. The topic is new and has no base text, so nothing it held can be lost; logged and gone on, as stage 5 says for a new topic.
- Step 3, bump: `cookr bump` took the artifact from 1.0.0 to 1.0.1 with its Change History row.
- Step 4, add-artifact: lint clean (round 2 review's `/lint-artifact`: zero FAIL); approval stamped `approve-artifact v2.0.0`, 2026-12-13; `cookr update` added the entry to `cookbook/index.json` (rdid `adc.guideline.reviewing.code-quality.vibe-code-antipatterns`) and regenerated `cookbook/guidelines/INDEX.md` and `cookbook/index/triggers.yaml`; the Reviewing guideline count went 10 to 11 in `cookbook/index.md` (4.3.5) and `README.md` (guidelines 295 to 296).
- Step 2, validate: `cookr validate` prints `✓ Validation passed.` and exits 0; its five `prior-rule-kept` warnings name other topics, none this one; it gives no `owner-decides` warning. `cookr validate --research cookbook/guidelines/reviewing/code-quality/vibe-code-antipatterns` prints `✓ Research passed.`
- Step 2, team return: `team_return.py docs/grow-cookbook/areas/reviewing/code-quality --repo <repo>` exits 1 with
  `{"problem": "<repo>/docs/grow-cookbook/worklist.json has no batch named 'reviewing/code-quality'"}`.
  The area has no worklist batch (the approved plan's Owner question 7). This topic has nothing to return: every
  verdict is `new`, with no `unsupported` prior rule and no `slot`. Per stage 5 that exit stops the stage, so the
  `integrated:` line is not written; it is for the owner below.

## For the owner

- No `owner-decides` warning and no real split: `owner-list.md` has none.
- `team_return.py` cannot write `A/team-return.md` for this area, because `docs/grow-cookbook/worklist.json` has no
  `reviewing/code-quality` batch. Adding the batch (or letting the topic be marked integrated without a team-return
  file, since it returns nothing) is the owner's call.
- The guideline sits under `guidelines/reviewing/`, where cookr refuses part roles (`roles check`: `reviewing-folder`
  when roled, `not-roled` when not), so it is unroled; conventions.md says a topic held only under `reviewing/` moves
  to `implementing/`. Keeping it at the approved place, or moving it to
  `cookbook/guidelines/implementing/code-quality/vibe-code-antipatterns` with roles, is the owner's call.
  Because it is unroled, `stage_status.py` reports the topic `written: false` and `next: write` (its `written()`
  test needs every role), although the draft was written, reviewed to a pass in round 2 and indexed.

# Stage 3: Write each topic, in detail

The detail of SKILL.md's *Stage 3*. The commands are in SKILL.md; the steps
here are numbered as there.

## Reads and writes

**Reads:** `A/area-plan.md`, `<artifact>/research/`, `A/topics/<topic>/second-check.md`,
and, from round 2, `A/topics/<topic>/review.md`.
**Writes:** `A/topics/<topic>/base.txt`, `A/topics/<topic>/write-brief.md`,
`A/topics/<topic>/owner-list.md`, `A/topics/<topic>/routing.md`,
`A/topics/<topic>/current.md` (an existing topic only),
`A/topics/<topic>/draft.md`, `A/topics/<topic>/renames.json` (when the
author renames or merges a rule), `A/topics/<topic>/disputes.md` (when the
author disputes a finding), `A/topics/<topic>/draft-lossless.json` (step
7's lossless run), and the artifact folder, its `rule_aliases` and the
author's `lossless.json` included.

## Step 1: The base

1. Make sure the base is recorded (stage 2 step 0 records it). Unless
   `base.txt` exists already (a re-run keeps the first one):

A base taken after the write would hold the new text, and stage 5's
lossless check would compare the topic with itself.

## Step 2: The current text

2. For an existing topic, unless `current.md` exists already (a re-run keeps
   the first one), compile its current text and move it into the workspace:

## Step 3: The write brief

3. The write brief, by script:
- round 1:

  It writes `write-brief.md`, `owner-list.md` and `routing.md`. The brief carries, up
  front, the review criteria (`prompts/criteria.md`) word for word; the
  strength rule: each rule at the strength of the weakest claim it cites,
  with the criteria's item 3, its one source, on which claims cannot
  carry MUST; every verdict; the second check's corrections, per claim,
  split into refuted claims and claims that only lost a citation; the
  frontmatter rule (the author updates `summary`, one line that says
  what the new text covers and when it applies, with no size limit since
  cookr cuts it at 1,024 characters, `tags`, `platforms` and `related` to match the new text, and
  leaves `version`, `modified` and Change History to stage 5's
  `cookr bump`); the owner list; and the routing. `write` keeps every `## From
  <topic>'s review` section already in the brief (a finding a sibling's
  review routed here), verbatim, at the end of the rebuilt brief.
- each later round: nothing to run. Stage 4's count step (step 3) ran
  `append`, which put `## Round <N> findings` in the brief, or stage 5's
  `lossless` put `## Lossless failure after round <N>` there. `write`
  refuses a re-run: once the topic holds a `review-<N>.md` or a
  `lossless-<N>.md` it exits 4 naming that file, since a rebuilt brief
  would drop those sections.
- after stage 5 sent a research finding back to stage 2: run `write`
  again with `--restart`. It moves the stopped run whole into a new
  `run-<k>/` subfolder (k the next free number): the numbered
  `review-<N>.md`, `lossless-<N>.md`, `draft-<N>.md` and `diff-<N>.md`,
  `disputes.md` (its ids belong to the old run), and every other file the
  stages wrote at the topic's top level, such as `draft.md`, `review.md`,
  `owner-list.md`, `routing.md`, `renames.json`, `review-prompt.md`, `author-prompt.md`,
  `lossless-judge-prompt.md`, `lossless-run.json` and any log. Only the
  topic's inputs stay (`RESTART_KEEPS` in `write_brief.py`): `base.txt`,
  `current.md`, stage 2's `research-brief.md`, `team-run.md`,
  `agent-run.md` and `second-check.md`, a `research/` folder, and
  `write-brief.md`, which it rebuilds. `integrate.md` moves whole; then
  only what sibling topics routed to `integrate.md` stays: its `## From
  <topic>'s review` sections are written back to a new top-level
  `integrate.md`. The stopped run's own `## For the owner` and its
  `integrated:` line stay in `run-<k>/` (round ids restart per run, so a
  run's owner findings live with that run). It then writes the brief
  and owner list afresh from the new research, keeping the `## From
  <topic>'s review` sections; the topic starts again at round 1 and keeps
  its earlier runs. It reads the research before it moves anything: when
  the research cannot be read it exits 5 and nothing has moved. `review_findings.py status` reads
  only the topic folder's top level.

### The owner list and the routing

`owner_list.py` reads the research once and settles each verdict by the
rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`;
only what the rules cannot settle reaches the owner. It writes two files
for two readers:

- **`owner-list.md`, the owner's:** `## Real splits`, one entry per
  `split` verdict (the rule, its question, and each side's claims with
  their text and publisher), then `## Open questions`, only the legacy
  questions of research written before cookr 0.24.0 that no split asks and
  the dedupe keeps; `none` when empty. Nothing else: no prior rule is on
  it, and no prior text is kept word for word.
- **`routing.md`, the author's** (`{{routing}}` in the write brief): the
  rules the research settled, for the author to write.
  - `## Replace`: each `contradicted` rule (rule 3), written from the
    verdict's research claims at the strength they support (rule 2), never
    from the prior text.
  - `## Leave out`: each `unsupported` rule (rule 3), which no source
    speaks to. It leaves the guideline; stage 5's `team_return.py` returns
    its text to the team.
  - `## Slots`: each `slot` verdict (rule 4). The rule names a slot the
    draft's `## Slots` part declares, ``- `slot-name`: <what the value
    is>``; a prior value returns to the team as its setting.
  - `## Merge`: the merge rule (rule 8). Two or more rules of the guideline
    that require the same practice are written as one rule, at the lowest
    strength among them; where one carves out a narrower case, the narrower
    carve-out binds.

**The dedupe.** No question restates a rule on the list: a split's
question is printed once, under its rule; a legacy open question that
names a routed rule (a contradicted, unsupported, slot or split verdict's;
its kebab name, or that name with its hyphens read as spaces,
case-insensitive, at word boundaries) is dropped into the JSON's `deduped`
list with the rule it names, and routing.md prints it under `## Deduped
questions`, never silently lost. A question naming a supported or new rule
stays open.

A split's rule is written at SHOULD, naming both practices and citing
claims of both sides, until the owner answers.

### renames.json

The author records every rule it renames or merges away in
`A/topics/<topic>/renames.json`, `{"<old-name>": "<new-name>"}`; with
none, there is no file. A rule's name changes only this way: step 5
records it in the artifact with `cookr roles rename --file`, which keeps
each old name in `artifact.json`'s `rule_aliases`, so a verdict or
citation naming it still finds the rule (`cookr roles rule <artifact>
<name>` prints the current name), and step 7 reads it. Never rename a rule
by hand in a rules part or `artifact.json`.

## Step 4: The guideline author

4. Run the guideline author. First check whether the cookbook team can run:

- **If `ok` is true**, run it on the brief in the foreground:

  Follow each `__MYTEAMS_NEXT__` line until `__MYTEAMS_DONE__`. Its final
  report names the file it wrote; copy that file to
  `A/topics/<topic>/draft.md`. If the report names no file, stop and
  report it verbatim.
- **If `ok` is false**, say its `why` once (never install into the team's
  environment), and dispatch the guideline author as one fresh Agent
  instead (`subagent_type: general-purpose`, `model: opus`), with the
  `author` prompt:

  If `~/.myagenticteams/cookbookteam/install/team-leads/guideline-author.md`
  does not exist, stop and say so.

The author writes only `draft.md`, and `disputes.md` to dispute a
finding (`- <id>: <why, citing the claim or rule>`): a disputed finding is
not obeyed; the next review rules on it. The author edits no research,
no owner list and no other topic.

The author accounts for every sentence of the topic's base (at
`base.txt`): the draft carries it, or the author records it in
`<repo>/<artifact>/lossless.json` (`{"base": "<base>", ...}`): a `moved`
entry naming the rules or parts that carry it reworded (with `follows`
when part of it left with a rule the routing returned or replaced, the
targets and that rule's prior wording carrying it together, or with
`revised`, its reason naming the claim ids, for a research-backed partial
change), a `follows` entry for a sentence that left with a rule the
research returned or replaced, or, for a deliberate drop, a `dropped` entry, `{"sentence", "reason"}`,
whose reason names its evidence: the sentence describes the guideline's
own history or process rather than a practice, or research claims named
by id refute it or leave it unsupported, or it rests on a source
research.json lists as unreadable or unverified. A lossless finding the
author does not restore is recorded in the same turn as its dispute,
never once a review accepts it: its entry becomes `moved` with `follows`,
`moved` with `revised`, or `dropped` naming claim ids, with the reason in
disputes.md. The author keeps every entry already there and never writes a
`judged`, `retargeted` or `retargets` field; only the lossless judge
rules (step 7, then stage 5), and a `dropped` or `revised` entry passes
only on its judged pass.

## Step 5: The draft into the source folder

5. Put the draft in the topic's source folder, then delete the doc:
   - an existing topic:
     ```
     cp A/topics/<topic>/draft.md <repo>/<artifact>.md
     cookr convert --update <artifact>.md
     rm <repo>/<artifact>.md
     ```
   - a new topic:
     ```
     cp A/topics/<topic>/draft.md <repo>/<artifact>.md
     cookr convert <artifact>.md
     rm <repo>/<artifact>.md
     ```
   Then, when `renames.json` exists, record its renames and merges:
   ```
   cookr roles rename <artifact> --file A/topics/<topic>/renames.json
   ```
   A merged-away name whose survivor is already a rule becomes an alias of
   it. cookr refuses (exit 2) a name that is not kebab-case, a pair where
   neither name is a rule, a new name already a different rule or an
   alias, and an old name already an alias of another rule: correct
   `renames.json` with the author (step 4), never `artifact.json`.

## Step 6: Part roles

6. Give every part but `intro` and `history` its role, one `--part` per part.
   The part names are the section headings as kebab-case file names; list
   them with `$COOKR_PY -c "import json; print([p['part'] for p in json.load(open('<repo>/<artifact>/artifact.json'))['parts']])"`.
   Each role is the one the gf-roled-parts table in
   `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md` gives what
   the part holds (`rules`, `slots`, `how-to`, `examples`, `review-focus`,
   `review-bar`, `build-bar`, `rationale` or `references`); a `## Slots`
   part, which declares the values no source fixes, is `slots`. For example, a
   topic whose parts are `intro`, `rules`, `covering-indexes`,
   `partial-indexes`, `what-a-reviewer-looks-for`,
   `a-complete-review-must-establish`, `a-build-must-establish`,
   `rationale`, `references` and `history`:
   ```
   cookr roles set <artifact> \
     --part rules=rules \
     --part covering-indexes=how-to \
     --part partial-indexes=examples \
     --part what-a-reviewer-looks-for=review-focus \
     --part a-complete-review-must-establish=review-bar \
     --part a-build-must-establish=build-bar \
     --part rationale=rationale \
     --part references=references
   ```

## Step 7: The routing and merge checks

7. Check the draft against the research's routing, then its merges:

`owner_list.py --draft` gives each verdict a status, resolving the
verdict's rule name through the artifact's `rule_aliases` and then
`renames.json`:

| Verdict | Status when right | Problem (exit 1) |
|---|---|---|
| `contradicted` | `replaced`: the rule cites at least one of the verdict's research claims and not its prior claim | `kept-prior`, `not-replaced`, `dropped` |
| `unsupported` | `returned`: no rule of that name or alias | `kept-unsupported` |
| `slot` | `slotted`: the rule cites no prior claim, names the slot in backticks, and `## Slots` declares it | `kept-prior`, `undeclared-slot`, `slot-not-named`, `dropped` |
| `split` | `split`: the rule is at SHOULD (no MUST), citing claims of both sides (a claim on two sides counts for neither) and no prior claim | `kept-prior`, `split-not-should`, `split-one-sided`, `dropped` |

Every other rule of the draft is checked as well: one citing a prior claim is
`kept-prior`, and one whose text is an `unsupported` rule's prior quote under a
new name is `kept-unsupported`.

`rule_merges.py` reads the base rules (`git show <base>:<artifact>/…`: the
parts whose role is `rules`, or every part of a topic written before roles; a
new topic has none), adds each rule stage 2 named only in research (a legacy
topic's unnamed bullet or prose rule, with its prior claim's quote), and
maps each to its survivor through `renames.json` and the aliases. For a
survivor two or more base rules map to, its strongest keyword ranks no
higher than the weakest of theirs (MUST 3, SHOULD 2, MAY 1):
`merged-above-lower-strength` when it does. A base rule research calls
`contradicted` sets no floor (1.7.1): rule 3 replaces it at the strength its
claims support, and its old keyword is no evidence; the merge lists it under
`replaced`, and the weakest of the others is the floor.
`merge-target-missing` is a rename to no rule of the draft. Malformed input is a problem too, never a
traceback: `malformed-input` from `owner_list.py` (research.json or
renames.json of the wrong shape), `renames-malformed` from `rule_merges.py`.
Exit 1 from either script sends the draft
back to step 4 with that problem appended to the brief; it never goes to
review.

Once both pass, catch lost sentences before review: save the output of
`cookr roles lossless <artifact> --base <base> [--copy <folder>]... --draft`
(the topic's `fold` copies, as in stage 5) to
`A/topics/<topic>/draft-lossless.json`, whatever its exit code, and run
`write_brief.py draft-lossless` on it:
- each `missing` sentence (a base sentence in the draft nowhere that no
  entry accounts for) is listed in the brief under `## Lost sentences in
  the draft before round <N>`, and each failed entry (a tripwire, an
  unrouted `follows`, a judged fail) under `## Lossless entries failed
  before round <N>`, by the script, never by hand (a second trip replaces
  each section); it exits 1, which sends the draft back to step 4 like a
  step-7 problem;
- with none of those, it prints `{"round", "judge": [...]}`, every entry
  not verbatim with no judged pass or a stale one, and exits 6: dispatch
  the `lossless-judge` prompt as stage 5 step 1.3 does, with this run's
  output as `last_run`, then run `--draft` and `draft-lossless` again. A
  judged fail comes back on that run as a failed entry (exit 1);
- exit 0: on to step 8.

**The round budget.** Neither loop spends a review round: rounds are
counted only by stage 4's `append`, so the draft goes back to step 4, and
the judge runs, as often as step 7 needs before the round's review. A
report with no `missing` list (cookr exited 2) is refused, exit 5: fix the
cause and run both again.

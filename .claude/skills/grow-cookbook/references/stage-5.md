# Stage 5: Integrate each topic, in detail

The detail of SKILL.md's *Stage 5*. The commands are in SKILL.md; the steps
here are numbered as there.

## Reads and writes

**Reads:** `A/topics/<topic>/review.md` (stop unless `review_findings.py
status` says `next: integrate`, or `next: owner` and its open findings are in
`integrate.md`), `A/topics/<topic>/base.txt`.
**Writes:** `<artifact>/lossless.json`, `A/topics/<topic>/lossless-<N>.md`
(on a hard failure), `A/topics/<topic>/integrate.md`, the area's
`A/team-return.md`, a log of each command and its result.

## Step 1: Nothing the topic held is lost

1. Nothing the topic held is lost. The orchestrator writes the accounting,
   keeping the author's entries; one fresh judge rules on it.
   1. Run the check, with `--copy <folder>` for each folder in the topic's
      `fold` (from `stage_status.py`: every merged copy, the worklist copies
      whatever their `fold_check` and the existing topics other plans merge into
      this one; only a copy a plan keeps (Action `kept`) and no plan merges
      is not folded):

Exit 0: on to step 2. A new topic has no base text: log that and go
on. A `---` line or a heading that only repeats the title is no
sentence and is never reported. A prior rule the research routed away is
meant to leave, and cookr accounts it from `research/research.json` with
no judge: a base sentence held by the prior quote of an `unsupported` or
`slot` verdict is `returned`, and one held by a `contradicted` verdict's
prior quote, whose rule (by name or alias) now cites research claims, is
`replaced`. Neither is ever missing.

### Step 1.2: lossless.json

2. On exit 1 with `missing` sentences, complete `<repo>/<artifact>/lossless.json`
   as the orchestrator. The author may have started it in stage 3 (its
   `moved`, `follows` and `dropped` entries): keep every entry it wrote and
   add the rest. Its shape: `{"base": "<base>", "copies": [<the
   folded copies>], "moved": [...], "obsolete": [...]}`, one `moved` entry
   per missing sentence, `{"sentence", "to": [<rule names or parts>]}`,
   naming the rules or
   parts that now carry it, or one `obsolete` entry, `{"sentence",
   "reason"}`, for a folded copy's sentence the research made obsolete, or
   one `follows` entry, `{"sentence", "follows": "<rule>", "reason"}`,
   for a sentence of the topic's own base that only restates a rule this
   run's research returned or replaced (in the build bar, the reviewer's
   list, the rationale or the examples), so it left with that rule. A
   `dropped` entry, `{"sentence", "reason"}`, is a sentence of the topic's
   own base the author removed on purpose, its reason naming its evidence;
   only the author writes one, and only a judged pass accounts for it,
   `--draft` or not. Tune the
   targets with `cookr roles lossless <artifact> --base <base>
   [--copy <folder>]... --draft` until no tripwire fails (a sentence's
   words mostly found in its targets). Never judge an entry yourself.

### Step 1.3: the lossless judge

3. When entries report `reworded, and no judged pass`, or a stale verdict
   (`stale`: the text it judged has changed), or obsolete, follows or
   `dropped` and unjudged,
   dispatch one fresh Agent (`subagent_type: general-purpose`,
   `model: opus`) that wrote none of the topic, as the lossless judge,
   with the `lossless-judge` prompt:

The judge judges meaning, pins each verdict with
`cookr roles lossless --pin-for <artifact> --entry <n>`, writes it into
the entry's `judged`, and re-runs the check. A `fail` note names every
rule or part of the artifact that carries any of the missing content,
or says that none does.

### Step 1.4: one retarget

4. One retarget. When a judged `fail`'s note names a rule or non-rule
   part outside the entry's `to` that carries missing content, the
   orchestrator may retarget the entry once, before recording anything,
   by cookr, never by hand, with `cookr roles lossless --retarget <artifact>
   --entry <n> --to <name>...`, naming the targets that carry the sentence (still at most 3). `--retarget` refuses targets that fail the 80% bar or a tripwire, the
check `--draft` runs in step 2, and writes nothing then: a bad pick
spends nothing, so try others. On targets that pass, cookr moves the
old `to` and that fail into the entry's sealed `retargeted` record,
adds the sentence to the file's `retargets` ledger, and drops the
fail. Then dispatch a fresh judge as in step 3. A
second retarget is refused: `--retarget` exits non-zero on an entry
already retargeted, and `roles lossless` fails the entry by name when
its `to` differs from the record's, its record was written or changed
by hand, or the ledger names it with no record. A second judged fail
on the same entry is recorded as the hard failure (step 5); so is a
first fail whose note names nothing outside `to`. A sentence whose
content spans more than 3 rules or parts still takes a lossless round:
no retarget can name them all. The retarget allowance stays spent
through that round: a stale fail on a retargeted entry is re-judged
(step 3) after the author's rewrite, a pass clears it, and a fresh
fail is the round's failure.

### Step 1.5: a hard failure

5. A hard failure (a `fail` verdict that step 4 does not retarget, or a
   tripwire no target can meet, such as a lead-in whose items are lost): save the last run's JSON
   output to `A/topics/<topic>/lossless-run.json` and record it by script,
   never by hand:

Each missing sentence and failed entry becomes an open finding
`L<N>.<n>` in `lossless-<N>.md` and in the brief under
`## Lossless failure after round <N>`, with the author's rule for
carrying a lost sentence into a rule: every word added to the rule must
be covered by a claim the rule cites (the claim added to its citations,
at the strength the claims allow); a lost sentence no cited claim can
cover is not added uncovered. Each sentence not restored is recorded in
lossless.json in the same turn, with the reason in disputes.md: `moved`
with `follows` when it left with a routed rule, `moved` with `revised`
(claim ids named) for a research-backed partial change, or `dropped` with
claim ids for a removal. The `author` prompt says the same. The failure
opens one round past the 3-round cap, even when the topic has rounds left
under the cap: stage 3's next round, then stage 4 as a scoped round that
rules on each `L` finding, then step 1 again. Then `review_findings.py
status` decides: `next: integrate` (that round passed) runs step 1 again;
`next: write` with `extra: true` when that round failed with every `L`
finding closed, no earlier finding open, no lint error, and only its own
new findings (on text changed that round) open: one more scoped round on
just those, then the same choice; `next: stop` (that round failed
otherwise, the extra round failed, or a second lossless failure) stops
the topic. A lossless failure never
goes to the cookbook's owner.

## Step 2: cookr validate

When `cookr dependencies --json` lists any dependency, every `cookr validate`
here passes `--require-dependencies`, so a rule citing a dependency's artifact
fails while that dependency is not checked out (rules-decide 7.2).

2. `cookr validate` must pass, its Research section included. The topic left
   `research-exempt.json` in stage 2. Its three warnings never fail it:
   - `owner-decides`: a rule citing a claim of a `split` verdict, a real
     split the rules could not settle, the only thing that goes to the
     cookbook's owner. Copy every one it prints for this topic into `integrate.md`
     under `## For the owner`, with the owner list's open questions, and
     give the cookbook's owner that list, with every `## From <topic>'s review`
     section in `integrate.md` (findings siblings routed there), when the
     stage ends: each split's rule stands at SHOULD, naming both sides,
     until the cookbook's owner answers. They match `owner-list.md`'s `## Real
     splits`; a split in one and not the other is a stage 3 error.
   - `prior-rule-kept`: a rule still citing a prior-text claim. Stage 3's
     check refuses that (`kept-prior`), so on this topic it is a stage 3
     error, fixed there; it never goes to the cookbook's owner. On a topic researched
     before the rules decided, it marks the topic to re-run.
   - `unlabelled-owner-ruling`: a rule citing an owner ruling without its
     label; a stage 3 error on this topic.
   - If it fails on this topic (its folder is named in the finding), fix the
     cause in the stage that owns it: a research finding (`missing-question`,
     `incomplete-claim`, `bad-verdict`, `unverdicted-claim`,
     `stale-exemption`, …) in stage 2, then stage 3 again with
     `write_brief.py write ... --restart` (the brief and owner list are
     rebuilt from the new research and the topic starts again at round 1),
     then stage 4; a rule or part finding
     (`rule-cites-nothing`, `citation-not-at-end`, `unknown-claim`, a roles
     finding) in
     stage 3, then stage 4 again. Re-run this stage from step 1.
   - If it fails on something this topic did not touch, run
     `/repair-cookbook`, then this step again.
   - If it still fails, stop and report the output verbatim.

   Once it passes, write the area's team-return file with `team_return.py`
   (the line is in SKILL.md). `A/team-return.md` lists, per topic of the
   area that has reached this stage (its review over, or integrated), every `unsupported` prior rule that has left its
   folder (by name or through its `rule_aliases`, rule 3) and every `slot`
   verdict's prior value (rule 4), each with the prior quote word for word
   and its citation url. It names no team: it records provenance only, for
   the team to place each rule. It is rewritten whole, topics and rules
   sorted, so a second run writes the same bytes; `--check` writes nothing
   and exits 1 when the file on disk is stale. Exit 1 (no worklist batch
   for the area, unreadable research) stops the stage: report it.

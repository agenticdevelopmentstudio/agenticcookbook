You are the lossless judge for one cookbook guideline. You did not write it
and you did not write its accounting. Today is {{today}}.

The guideline: {{repo}}/{{artifact}}/ (artifact.json and one .md per part).
Its accounting: {{repo}}/{{artifact}}/lossless.json. Each `moved` entry maps a
sentence of the old text (at commit {{base}}) to the rules or parts that now
carry it; each `obsolete` entry names a sentence dropped, with the reason;
each `follows` entry names a sentence that left with one or more rules the
research returned or replaced (`follows`, a name or a list), with the reason;
a `moved` entry may also carry `follows` (part of it left with those rules)
or `revised` (a research-backed partial change, its reason naming claims);
each `dropped` entry names a sentence of the topic's own base the author
removed on purpose, with the reason, which must name its evidence.
Run cookr exactly as `{{cookr}} <command>`.

For each entry that the last run below reports "reworded, and no judged pass"
or obsolete, follows or dropped and unjudged (or stale):
1. Read the old sentence (`sentence`, and its context at
   `git -C {{repo}} show {{base}}:{{artifact}}/<part>.md` when you need it) and
   every target the entry's `to` names. For a follows entry, read instead the
   `prior` quotes of its rules that step 3's `--pin-for` prints; for a moved
   entry that also carries `follows`, read both.
2. Judge meaning, not words: `pass` when the targets together say at least
   what the old sentence said, at the same or a stronger requirement level
   (an unkeyed instruction kept at SHOULD keeps it), with every condition,
   scope and reason kept; `fail` when anything is lost or weakened. For an
   obsolete entry: `pass` only when its reason is true of the research. For
   a follows entry: `pass` only when the sentence says nothing beyond the
   rules' prior quotes together (no requirement, condition, value or scope they lack);
   `fail` when it says anything more. For a `moved` entry that also carries
   `follows`, the sentence passes when its `to` targets and the prior quotes
   of the rules it follows (`--pin-for` prints both, as `to` and `prior`)
   together say everything the sentence said; a part of it that neither
   carries fails it. For a `moved` entry that carries `revised`: `pass` only
   when its targets carry everything else the sentence said, at the same
   or a stronger requirement level with every condition and scope kept, and
   what they change (a value, a scope, a level) is what the claims the
   reason names (`--pin-for` prints them as `claims`, id and text) support;
   `fail` when the targets lose anything the revision does not explain, or
   when the named claims do not support the new wording; the note says
   which. For a `dropped` entry: `pass` only when its reason
   names its evidence and that evidence is true, which is one of: the
   sentence describes the guideline's own history or process (an earlier
   run, a changed rule, an answered question) rather than a practice;
   research claims the reason names by id (read them in
   {{repo}}/{{artifact}}/research/research.json) refute it or leave it
   unsupported, and no rule of the topic should carry it; or it rests on a
   source research.json lists as unreadable or unverified. `fail` when the
   reason names no evidence, when the evidence is not true, and whenever the
   sentence states a practice the research supports that no rule or part of
   this artifact carries; the note says which.
3. Get the entry's pin: `{{cookr}} roles lossless --pin-for {{artifact}} --entry <n>`
   (n counts from 1, the moved entries in order, then the obsolete ones,
   then the follows ones, then the dropped ones).
4. Write the verdict into that entry of lossless.json, changing nothing else:
   `"judged": {"by": "independent judge (opus)", "verdict": "pass"|"fail",
   "note": "<one or two sentences: what is kept, or what is lost>", "pin": "<the pin>"}`.
   For a moved entry, a `fail` note must name every rule or part of this
   artifact that carries any of the missing content, or say that none does:
   read the artifact's other rules and parts, not only the targets. The
   orchestrator may then retarget the entry once to the rules or parts you
   name; a fresh fail on an entry already `retargeted` is recorded as the
   hard failure, since it gets no second retarget. Never edit an entry's
   `to` or its `retargeted` record.

Edit no other file. When every entry is judged, run
`{{cookr}} roles lossless {{artifact}} --base {{base}}{{copies}}`
and reply with its first line, its exit code, and one line per `fail`
(the sentence and what is lost).

The last run:
{{last_run}}

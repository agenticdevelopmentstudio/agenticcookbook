You are the lossless judge for one cookbook guideline. You did not write it
and you did not write its accounting. Today is 2026-12-07.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/ (artifact.json and one .md per part).
Its accounting: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/lossless.json. Each `moved` entry maps a
sentence of the old text (at commit f7736c6943a7d03f4426f4cf02638d12b705ddf8) to the rules or parts that now
carry it; each `obsolete` entry names a sentence dropped, with the reason;
each `follows` entry names a sentence that left with one or more rules the
research returned or replaced (`follows`, a name or a list), with the reason;
a `moved` entry may also carry `follows` (part of it left with those rules)
or `revised` (a research-backed partial change, its reason naming claims);
each `dropped` entry names a sentence of the topic's own base the author
removed on purpose, with the reason, which must name its evidence.
Run cookr exactly as `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook <command>`.

For each entry that the last run below reports "reworded, and no judged pass"
or obsolete, follows or dropped and unjudged (or stale):
1. Read the old sentence (`sentence`, and its context at
   `git -C /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook show f7736c6943a7d03f4426f4cf02638d12b705ddf8:cookbook/guidelines/planning/project-management/milestone-scheduling/<part>.md` when you need it) and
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
   /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/milestone-scheduling/research/research.json) refute it or leave it
   unsupported, and no rule of the topic should carry it; or it rests on a
   source research.json lists as unreadable or unverified. `fail` when the
   reason names no evidence, when the evidence is not true, and whenever the
   sentence states a practice the research supports that no rule or part of
   this artifact carries; the note says which.
3. Get the entry's pin: `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles lossless --pin-for cookbook/guidelines/planning/project-management/milestone-scheduling --entry <n>`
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
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles lossless cookbook/guidelines/planning/project-management/milestone-scheduling --base f7736c6943a7d03f4426f4cf02638d12b705ddf8`
and reply with its first line, its exit code, and one line per `fail`
(the sentence and what is lost).

The last run:
{"round": 1, "judge": [{"sentence": "The dependency chains hold no cycle, as shown by a topological sort of the exported links, and any cycle found was reported.", "to": ["a-complete-review-must-establish"], "follows": "check-chains-by-topological-sort", "routed": {"check-chains-by-topological-sort": "returned"}, "judged": {"by": "independent judge (opus)", "verdict": "fail", "note": "The review bar now accepts any team cycle-check-method, with a topological sort of the exported links only as an example, so the fixed requirement that a topological sort shows the chains acyclic is weakened; check-chains-for-cycles and slots.md cycle-check-method carry topological sort only as the default the team may change, and no rule or part carries it as fixed (it follows the returned rule check-chains-by-topological-sort).", "pin": "808c1d88f96c2271b8ac155a2c4e245bbb204956714b22695c0207efe613d6e2"}, "stale": true, "kind": "moved"}, {"sentence": "Every update is taken against a valid status date, on a regular cadence, and progress is tracked more often than it is reported.", "to": ["a-complete-review-must-establish"], "follows": "track-more-often-than-reported", "routed": {"track-more-often-than-reported": "replaced"}, "judged": {"by": "independent judge (opus)", "verdict": "fail", "note": "Kept: valid status date and regular cadence; lost: the unconditional requirement that progress is tracked more often than it is reported, which the review bar now asks only 'where the team chose to'; consider-tracking-more-often-than-reported carries it at MAY only, and no rule or part carries it unconditionally (it follows the replaced rule track-more-often-than-reported).", "pin": "87f4f6b604d9fa51c7a4b330af277e57d1643640340fc7bb637ea834f3aafb85"}, "stale": true, "kind": "moved"}, {"sentence": "Export the links and run the cycle check below.", "to": ["building-a-milestone-schedule"], "follows": "check-chains-by-topological-sort", "routed": {"check-chains-by-topological-sort": "returned"}, "judged": {"by": "independent judge (opus)", "verdict": "fail", "note": "The step now exports the links and runs the topological-sort check only 'with a topological sort', as one choice of the team's cycle-check-method, so the unconditional instruction is weakened; check-chains-for-cycles and slots.md carry topological sort only as the changeable default, and no rule or part carries it unconditionally (it follows the returned rule check-chains-by-topological-sort).", "pin": "5ef1794c3c65b5be7615717c942eb995bfee82cc723585d655107600fdfc7b2e"}, "stale": true, "kind": "moved"}, {"sentence": "A cycle in the dependency chains; no topological-sort check over the exported links; a failed check that does not name its cycle.", "to": ["what-a-reviewer-looks-for"], "follows": "check-chains-by-topological-sort", "routed": {"check-chains-by-topological-sort": "returned"}, "judged": {"by": "independent judge (opus)", "verdict": "fail", "note": "Kept: a cycle in the chains and a failed check that does not name its cycle; weakened: the missing topological-sort check over the exported links is now only a missing check by the team's cycle-check-method; check-chains-for-cycles and slots.md carry topological sort only as the changeable default, and no rule or part carries it as fixed (it follows the returned rule check-chains-by-topological-sort).", "pin": "77f515c39aa94f83b8db71915ebf1469038b62d17c78863c1e777d15b1195c9a"}, "stale": true, "kind": "moved"}, {"sentence": "A schedule left without regular updates, or progress tracked no more often than it is reported.", "to": ["what-a-reviewer-looks-for"], "follows": "track-more-often-than-reported", "routed": {"track-more-often-than-reported": "replaced"}, "judged": {"by": "independent judge (opus)", "verdict": "fail", "note": "Kept: a schedule left without regular updates; weakened: progress tracked no more often than reported is now a finding only where the team chose to track more often; consider-tracking-more-often-than-reported carries it at MAY only, and no rule or part carries it unconditionally (it follows the replaced rule track-more-often-than-reported).", "pin": "9cddfb19581a4d36e81b569ac1ecbd7acd486137b7912cf14dff58f596f93390"}, "stale": true, "kind": "moved"}]}


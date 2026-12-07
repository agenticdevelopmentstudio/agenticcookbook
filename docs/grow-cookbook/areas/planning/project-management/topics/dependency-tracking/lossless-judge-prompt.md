You are the lossless judge for one cookbook guideline. You did not write it
and you did not write its accounting. Today is 2026-12-07.

The guideline: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/ (artifact.json and one .md per part).
Its accounting: /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/lossless.json. Each `moved` entry maps a
sentence of the old text (at commit acd6422c8de2c268565d6ffdaf21f51f24769036) to the rules or parts that now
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
   `git -C /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook show acd6422c8de2c268565d6ffdaf21f51f24769036:cookbook/guidelines/planning/project-management/dependency-tracking/<part>.md` when you need it) and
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
   /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook/cookbook/guidelines/planning/project-management/dependency-tracking/research/research.json) refute it or leave it
   unsupported, and no rule of the topic should carry it; or it rests on a
   source research.json lists as unreadable or unverified. `fail` when the
   reason names no evidence, when the evidence is not true, and whenever the
   sentence states a practice the research supports that no rule or part of
   this artifact carries; the note says which.
3. Get the entry's pin: `/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles lossless --pin-for cookbook/guidelines/planning/project-management/dependency-tracking --entry <n>`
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
`/Users/mfullerton/.cache/grow-cookbook/cookr-venv/bin/python -P /Users/mfullerton/Development/projects/tools/adtoolkit/.claude/worktrees/rules-decide-phase-3/tools/development/cookbook/cookr/bin/cookr -p /Users/mfullerton/Development/projects/myagenticteams/teamtesting/.claude/worktrees/rules-decide-phase-3/external/teams/external/agenticcookbook roles lossless cookbook/guidelines/planning/project-management/dependency-tracking --base acd6422c8de2c268565d6ffdaf21f51f24769036`
and reply with its first line, its exit code, and one line per `fail`
(the sentence and what is lost).

The last run:
{"round": 4, "judge": [{"sentence": "**dependency-status-values**: A dependency's status SHOULD be taken from the team's `dependency-status-vocabulary`, a short preset list of values, one of which marks the dependency as blocked (claims: tracker-health-on-track-at-risk-off-track, raid-entry-owner-due-date-status, jira-flag-impediment, linear-blocked-by-flags, github-issue-dependencies-blocked-icon, status-vocabularies-vary)", "dropped": "Prior rule wording. Research claims github-issue-dependencies, github-project-status-updates and linear-health-values support setting a status from preset values; no claim requires the list to be short or to hold a blocked value, the RAID-log statuses rest on the unreadable Atlassian articles, and of its cited ids only linear-blocked-by-flags is a current research claim, one that marks an issue blocked but requires no short list; tracker-health-on-track-at-risk-off-track, raid-entry-owner-due-date-status, jira-flag-impediment, github-issue-dependencies-blocked-icon and status-vocabularies-vary are not research claims.", "judged": {"by": "independent judge (opus)", "verdict": "fail", "note": "The reason's evidence is not all true: it says the rule's cited ids are not research claims, but linear-blocked-by-flags is a current research claim; the rest holds (no claim requires a short list or a blocked value, and the RAID statuses rest on the unreadable Atlassian articles).", "pin": "f6282e3bce32d3b8d3b8d27d0ef169920b3c0ce0a35f623e78dad4c44a68374c"}, "stale": true, "unjudged": true, "reason": "dropped, and its judged verdict is stale (the text it judged has changed since it was pinned): re-judge it (a drop passes only judged, draft or not)"}]}


# file-naming: research run

The research team could not run (`team_probe.py researchteam`: "myteams is not on PATH"), so one fresh Opus agent
ran the `research` prompt on 2026-12-30. It reported 61 claims (best-practices 16, known-solutions 15,
platform-guidelines 26, experts-view 4) and 12 verdicts (11 new, 1 slot, no split); `check --research` passed.
The verdicts and claim ids are in `research/research.json`. What it told the author:

- Following an owner's recommended convention is SHOULD, not MUST: PEP 8 lets a project's own guide override it. MUST applies only to names a tool reads.
- No source states a rule for a repo of several languages; "each language's files follow their own convention" is an inference.
- The automated case-conflict check is the weakest SHOULD: Microsoft advises avoiding conflicts and offers enforcement, and no source requires a check.
- Git's `git mv` page does not cover case-only renames; the steps rest on two practitioners and Vercel's support page.
- The style slot has no default: the guides disagree on hyphen or underscore, and several share only a lowercase recommendation.
- No study of file-name styles was found, so nothing claims one style reads better.
- Most quotes, not all, were checked against the page's own text; the rest come from the WebFetch output.

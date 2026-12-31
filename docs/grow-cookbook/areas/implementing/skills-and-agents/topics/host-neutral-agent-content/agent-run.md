# host-neutral-agent-content: research run

The research team could not run (`team_probe.py researchteam`: "myteams is not on PATH"), so one fresh Opus agent
ran the `research` prompt on 2026-12-31. It reported 83 claims (best-practices 8, known-solutions 18,
platform-guidelines 42, experts-view 15) and 22 verdicts (20 new, 2 slots, no split); `check --research` passed.
The verdicts and claim ids are in `research/research.json`. What it told the author:

- Weakest support: naming actions instead of tools, and fallbacks for host-only capabilities, rest mainly on two multi-host projects (obra/superpowers and wshobson/agents). No standard or host owner states either as a rule, so both stop at SHOULD.
- No study compares neutral wording with host-specific wording; the benchmarks show only that the host changes how much a skill helps.
- `should-not-write-one-hosts-invocation-syntax` and `should-not-rely-on-an-extension-field` are inferences from descriptive claims.
- Cursor's skills address redirected to a Grok Build page on docs.grok.com, so that claim is made of Grok Build.
- WebFetch paraphrases long pages, so wording was checked by direct download; the skills-ref README was read only that way.
- Citations were not chained to saturation, and academic search did not start from OpenAlex.

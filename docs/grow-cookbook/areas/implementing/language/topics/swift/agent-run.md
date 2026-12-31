# swift: research run

The research team could not run (`team_probe.py researchteam`: "myteams is not on PATH"), so one fresh Opus agent
ran the `research` prompt on 2026-12-30. It reported 73 claims, 7 of them `-prior` records (best-practices 16,
known-solutions 19, platform-guidelines 32, experts-view 6), and a verdict on each of the 25 listed rules
(18 supported, 7 contradicted) with 11 on practices no rule covered (10 new, 1 split). The verdicts and claim ids
are in `research/research.json`. What it told the author:

- must-model-absence-with-optional: SHOULD. must-not-force-unwrap: SHOULD NOT, keeping the programmer-error exception. must-not-declare-implicitly-unwrapped-optionals: SHOULD NOT with exceptions.
- should-keep-injected-values-private-and-documented: `private` is supported for outlets only; no source covers documenting the injection point.
- must-mark-throws-and-try: MUST holds for `try` and for functions that let an error propagate, not for every function that can fail.
- must-mark-only-interface-members-public: MUST mark interface members, SHOULD NOT mark others.
- should-use-appkit-and-uikit: Apple recommends SwiftUI.
- must-make-do-catch-exhaustive and must-not-expose-more-restricted-types restate a compile error; should-prefer-exhaustive-enum-catches holds for typed errors only.
- No measured evidence was found for one type per file in any language; the search was small.
- Compiler limits come from the language documents, accepted proposals and diagnostic text; no code was compiled.
- Only the abstract of the MSR 2018 study was read. Six quote fragments did not match by script because of page markup, and were read in the source text.

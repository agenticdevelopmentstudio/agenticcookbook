
Review the instruction files themselves, every change to them, and any change to the commands, structure or dependencies they describe.

- `should-ship-root-instruction-file`: no instruction file at the root of a repository agents work in, or only one that is not `AGENTS.md` and whose name some agent used there does not read.
- `should-share-one-canonical-file`: shared guidance in two files that are each edited by hand, or an agent that has no means it supports of reaching the canonical file, such as one given an import line it does not expand.
- `should-import-instead-of-symlink-for-windows-clones`: a symbolic link that gives the canonical file to an agent that follows imports, in a repository someone clones on Windows.
- `should-put-the-wrapper-beside-every-agents-md`: an `AGENTS.md` with no `CLAUDE.md` beside it, or in `.claude/` for the one at the root, that brings it in by an import or a symbolic link, in a repository that has a `CLAUDE.md` anywhere.
- `should-verify-each-host-loads-the-file`: an instruction file that is newly set up, nested or shared, with no sign that each agent the repository relies on was seen to load it.
- `should-state-build-test-run-commands`: a build, test, typecheck, lint or common workflow command, or the setup it needs, that is missing from the file, or prose or a bare tool name standing in for it.
- `should-state-conventions`: a code style, naming or project-specific pattern that the agent is to follow, enforced by no formatter or linter, and that the file does not state.
- `should-describe-only-non-obvious-layout`: a directory listing copied into the file, or a description of the layout that repeats what the names already say.
- `should-state-out-of-scope`: a file or directory not to edit, a command not to run or an "ask first" action that the file leaves out, or a restricted path that is not named, or that lacks the thing to change instead where there is one.
- `may-include-commit-security-deploy-notes`: commit/PR conventions, security gotchas or deployment steps, when present, that a new teammate would not need to be told or that are not kept accurate for the project; the absence of such notes is not a finding.
- `should-leave-tool-enforced-style-to-the-tool`: an instruction that restates a rule the project's formatter or linter enforces.
- `should-not-hold-credentials`: a credential, a secret or a private operational detail in an instruction file.
- `should-keep-personal-preferences-out`: one person's preference in a shared instruction file, with nothing to show that the team wants it.
- `should-enforce-hard-limits-outside-the-file`: a limit that has to hold whatever the agent decides and that only the instruction file states.
- `should-nest-per-package-files`: in a multi-package repo, a package with instructions of its own and no scoped instruction file inside it.
- `should-keep-only-differences-in-nested-files`: repo-wide guidance that is not held in the root file, or nested files that repeat root guidance per package instead of holding only what differs for their own package or directory.
- `should-not-contradict-across-instruction-files`: an instruction that contradicts one in another instruction file the same agent can load with it, such as the root file.
- `should-be-specific-and-verifiable`: vague aspirations ("write clean code") where a command, path or named rule belongs.
- `should-stay-concise`: long passages, or instructions that make sense only when read with others.
- `should-set-instruction-file-size-limit`: a team that has set no `instruction-file-size-limit`, or instruction files that exceed it.
- `should-delete-obsolete-instructions`: instructions that are obsolete, obvious from the repository, contradicted by the code, or that would not change what the agent does.
- `should-review-on-structure-change`: a change to the build or test commands, the project's structure or its dependencies that leaves the instruction file unchanged, or only partly updated, where it no longer matches, because a statement in it is now wrong or something is now missing, or that shows no sign the file was reviewed.
- `should-review-instruction-files-as-code`: a change to an instruction file that no code owner reviews or that is not scanned for hidden Unicode characters, or an agent run with an unreviewed file from an untrusted source.
- `should-not-ship-a-generated-file-unedited`: a model's draft of an instruction file, such as the output of Claude Code's `/init`, that still restates what the repository says.


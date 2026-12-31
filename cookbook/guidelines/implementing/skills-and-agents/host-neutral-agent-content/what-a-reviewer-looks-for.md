
Review the shared text the change touches, the additions beside it, and the claims it makes about hosts.

- `should-write-for-any-agent`: content that works only for one product and does not say so in its own text, or says so only in `compatibility`.
- `should-name-the-supported-hosts`: shared content where neither it nor its collection names the hosts it supports, or where the names differ from `supported-hosts`.
- `should-name-the-action-not-the-host-tool`: an instruction in shared content that names a host's built-in tool, or that invokes a skill in one host's syntax.
- `should-name-exact-external-tools`: work that needs a particular external tool the target environment has, with the tool left vague, an MCP tool named without its server, or the command for a fragile operation not given exactly.
- `should-not-hardcode-model-names`: a model's name hardcoded in an instruction of shared content.
- `should-state-a-condition-and-fallback-for-host-only-capabilities`: a capability that some supported host lacks, used without a condition, or with no fallback stated or, where there is no equivalent, no constraint stated.
- `should-keep-one-shared-body`: a second copy of the shared body, edited by hand for one host.
- `should-put-host-differences-in-additions`: text in the shared body that differs from host to host, other than a condition, fallback or constraint, and a tool name in an addition that was invented and not taken from the host.
- `may-generate-host-copies-from-one-source`: a host's copy presented as generated that does not come from the one shared source; generating copies, or not, is no finding.
- `should-choose-a-host-sharing-mechanism`: shared content whose team has set no `host-sharing-mechanism`, or has set one that leaves out a supported host.
- `should-not-depend-on-symlinks-in-windows-clones`: a symbolic link kept in Git that shared content depends on, in a repository that someone clones on Windows.
- `must-include-name-and-description`: a shared skill whose frontmatter lacks `name` or `description`, or whose `name` differs from its parent directory's name.
- `should-prefer-specification-fields`: a frontmatter field of a shared skill that the specification does not define and that is not under `metadata`.
- `should-not-rely-on-a-field-a-host-may-ignore`: a shared skill that relies on a frontmatter field a supported host may ignore.
- `should-give-skills-names-that-describe-the-task`: a shared skill whose name does not describe its task, unless its users always mention it explicitly.
- `should-use-relative-paths-for-bundled-files`: a bundled file referred to by an absolute path, by a path relative to somewhere other than the skill's root, or through a variable that one host substitutes.
- `should-use-forward-slashes-in-paths`: a path in shared content written with `\`.
- `should-validate-against-the-specification`: a shared skill that has not been validated against the specification, or that does not pass.
- `should-scan-shared-content-for-host-assumptions`: shared content that nothing scans for assumptions about one host or platform.
- `should-run-content-in-each-supported-host`: a host claimed as supported with no run of the content there, a planned model with no run, or a validator's pass offered as proof that the content works.


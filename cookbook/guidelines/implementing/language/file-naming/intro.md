
# File naming

A file takes the name its tools read, then the name its language's published convention gives it, unless the project's own style guide replaces that, and only then the team's one style, its `file-name-style`. Names that differ only by case are avoided, because macOS and Windows treat them as one file by default and Linux does not.

It covers the names of files and directories in a source repository, in any language: which source of a name comes first, one style for the names nothing else fixes, names and imports whose case matters, renames that change only case, and checking all of these by tool. The casing of identifiers in .NET code, what belongs together in a directory, one main type per Swift file and that file's name, and a tree shared between Windows and WSL each have their own guideline, linked under References. Names that are unsafe for reasons other than case are not covered.

Each requirement is a named bullet of the Rules section with one upper-case RFC 2119 keyword; everything else explains it. Following this guideline means keeping the MUST rule, keeping every SHOULD and SHOULD NOT rule or recording why the repository departs from it, and treating a MAY rule as permission.


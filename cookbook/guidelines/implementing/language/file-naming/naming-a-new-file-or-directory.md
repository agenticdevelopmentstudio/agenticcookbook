
This section is informative: it shows the order in which the rules answer the question of a name.

1. Ask whether a tool finds the file by its name or path. If one does, the name is settled.
2. Otherwise look for the convention of the file's language or framework, and for a project style guide that replaces it. In a repository with several languages, each file is looked up under its own language.
3. For the words of a name still open, take what the file's code does or the main thing it holds.
4. For the separator and case still open, take `file-name-style`. A directory of old names in another style, which cannot feasibly be renamed, is the one case where a new file can follow its neighbors instead.
5. Compare the name with the names already there, ignoring case, and check that no tool reads a meaning into it that you do not want.


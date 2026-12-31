
This section is informative: it shows commands that keep the case rules on a file system that ignores case.

One file:

```
git mv readme.txt README.txt
```

A directory, through a temporary name:

```
git mv Header header-tmp
git mv header-tmp header
```

A file whose new case is on disk but was missed by Git, also through a temporary name:

```
git mv header.tsx header-tmp.tsx
git mv header-tmp.tsx Header.tsx
```

`git status` then lists the rename, and `git ls-files` prints the name Git records, which is the spelling imports use.


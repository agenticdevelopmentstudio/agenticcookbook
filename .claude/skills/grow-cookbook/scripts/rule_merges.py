#!/usr/bin/env python3
"""Check that rules merged in a draft keep the lower strength (rule 8 of rule-ownership-and-strength).

    python3 rule_merges.py <repo> <artifact> --base <rev> --draft <draft.md> [--renames <renames.json>]

The base rules are `<artifact>/rules.md` at `<rev>` (`git show`, run in <repo>).
`renames.json` maps `{old-name: new-name}`. Each base rule maps to a survivor
by `owner_list.resolve`: its rename if it has one, else the name the
artifact's recorded aliases (`<artifact>/artifact.json` `rule_aliases`, written
by `cookr roles rename --file renames.json`) give it, else its own name; one
whose survivor the draft lacks is not a merge and is ignored. A survivor
that two or more base rules map to is a merge. Rule strength is its strongest
upper-case RFC 2119 keyword (MUST/SHALL/REQUIRED 3, SHOULD/RECOMMENDED 2,
MAY/OPTIONAL 1, none 0). Problems:

- `merged-above-lower-strength`: the survivor is stronger than the weakest
  rule merged into it;
- `merge-target-missing`: a rename's new name is no rule of the draft.

Prints JSON {"merges": [...], "problems": [...]}; exit 1 when there are problems.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too

from owner_list import draft_rules, recorded_aliases, resolve  # noqa: E402

LABELS = {3: "MUST", 2: "SHOULD", 1: "MAY", 0: "none"}
_STRENGTHS = (
    (re.compile(r"\b(?:MUST|SHALL|REQUIRED)\b"), 3),
    (re.compile(r"\b(?:SHOULD|RECOMMENDED)\b"), 2),
    (re.compile(r"\b(?:MAY|OPTIONAL)\b"), 1),
)


def strength(text: str) -> int:
    """The strongest RFC 2119 keyword in text (upper case only): 3, 2, 1, or 0 for none."""
    return max((level for pattern, level in _STRENGTHS if pattern.search(text)), default=0)


def base_rules(repo: Path, artifact: str, rev: str) -> dict[str, str]:
    """The named rules of `<artifact>/rules.md` at rev; the part file has no `## Rules` heading."""
    spec = f"{rev}:{artifact.rstrip('/')}/rules.md"
    done = subprocess.run(["git", "show", spec], cwd=repo, capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"rule_merges: git show {spec} failed: {done.stderr.strip()}")
    return draft_rules("## Rules\n" + done.stdout)


def build(base: dict[str, str], draft: dict[str, str], renames: dict[str, str],
          aliases: dict[str, str] | None = None) -> dict:
    problems = [{"kind": "merge-target-missing", "old": old, "survivor": new}
                for old, new in sorted(renames.items()) if new not in draft]
    groups: dict[str, list[str]] = {}
    for name in base:
        survivor = resolve(name, renames, aliases)
        if survivor in draft:
            groups.setdefault(survivor, []).append(name)
    merges = []
    for survivor, names in sorted(groups.items()):
        if len(names) < 2:
            continue
        names = sorted(names)
        own = strength(draft[survivor])
        lowest = min(strength(base[n]) for n in names)
        entry = {"survivor": survivor, "from": names,
                 "strength": LABELS[own], "lowest": LABELS[lowest]}
        merges.append(entry)
        if own > lowest:
            problems.append({"kind": "merged-above-lower-strength", **entry})
    return {"merges": merges, "problems": problems}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("repo", type=Path)
    ap.add_argument("artifact")
    ap.add_argument("--base", required=True)
    ap.add_argument("--draft", type=Path, required=True)
    ap.add_argument("--renames", type=Path)
    args = ap.parse_args(argv)
    renames = {}
    if args.renames and args.renames.is_file():
        renames = json.loads(args.renames.read_text(encoding="utf-8"))
    draft = draft_rules(args.draft.read_text(encoding="utf-8"))
    aliases = recorded_aliases(args.repo / args.artifact)
    result = build(base_rules(args.repo, args.artifact, args.base), draft, renames, aliases)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too
    from repo_path import run_main
    run_main(main)

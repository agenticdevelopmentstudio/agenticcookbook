#!/usr/bin/env python3
"""Check that rules merged in a draft keep the lower strength (rule 8 of rule-ownership-and-strength).

    python3 rule_merges.py <repo> <artifact> --base <rev> --draft <draft.md> [--renames <renames.json>]

The base rules are the named rules of the artifact at `<rev>` (`git show`, run
in <repo>): those of the parts its `artifact.json` gives the role `rules`, or of
every part when none has that role (a topic written before roles keeps its
rules in parts named for them). A folder with no `artifact.json` at `<rev>` (a
new topic) has no base rules, so nothing in it is a merge. A rule stage 2
named only in research (an unnamed bullet or prose rule of a legacy topic)
is a base rule too: each verdict whose rule the base parts do not name adds
its rule with the quote of its prior claim (a `prior cookbook text` claim it
names, or `<rule>-prior`) from `<repo>/<artifact>/research/research.json`.
`renames.json` maps `{old-name: new-name}`. Each base rule maps to a survivor
by `owner_list.resolve`: its rename if it has one, else the name the
artifact's recorded aliases (`<artifact>/artifact.json` `rule_aliases`, written
by `cookr roles rename --file renames.json`) give it, else its own name; one
whose survivor the draft lacks is not a merge and is ignored. A survivor
that two or more base rules map to is a merge. Rule strength is its strongest
upper-case RFC 2119 keyword (MUST/SHALL/REQUIRED 3, SHOULD/RECOMMENDED 2,
MAY/OPTIONAL 1, none 0). A base rule research.json's verdicts call
`contradicted` is merged but never sets the floor: rule 3 replaces it from its
research claims at the strength they support (rule 2), and its old text is no
evidence of strength (`old-text-is-input-not-evidence`), so its prior keyword
binds no survivor; such a merge lists it under `replaced`, and the floor is the
weakest of the others (with none, there is no floor). Problems:

- `merged-above-lower-strength`: the survivor is stronger than the weakest
  rule merged into it;
- `merge-target-missing`: a rename's new name is no rule of the draft;
- `renames-malformed`: renames.json is no JSON object of string names;
- `base-unreadable`: `<rev>` is no commit, or the artifact's `artifact.json`
  at `<rev>` or its research.json is no JSON object.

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

from owner_list import draft_rules, is_prior, recorded_aliases, resolve  # noqa: E402

LABELS = {3: "MUST", 2: "SHOULD", 1: "MAY", 0: "none"}
_STRENGTHS = (
    (re.compile(r"\b(?:MUST|SHALL|REQUIRED)\b"), 3),
    (re.compile(r"\b(?:SHOULD|RECOMMENDED)\b"), 2),
    (re.compile(r"\b(?:MAY|OPTIONAL)\b"), 1),
)


def strength(text: str) -> int:
    """The strongest RFC 2119 keyword in text (upper case only): 3, 2, 1, or 0 for none."""
    return max((level for pattern, level in _STRENGTHS if pattern.search(text)), default=0)


class Unreadable(Exception):
    """The base cannot be read: said once, as a `base-unreadable` problem."""


def _show(repo: Path, spec: str) -> str | None:
    """`git show <spec>` in repo; None when the path is not there."""
    done = subprocess.run(["git", "show", spec], cwd=repo, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else None


def base_rules(repo: Path, artifact: str, rev: str) -> dict[str, str]:
    """The named rules of the artifact at rev: its `rules` parts, or every part
    when none has that role, over the rules research names; {} when the folder
    has no artifact.json at rev.
    A part file has no `## Rules` heading."""
    known = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}"],
                           cwd=repo, capture_output=True, text=True)
    if known.returncode != 0:
        raise Unreadable(f"{rev} is no commit of {repo}")
    folder = artifact.rstrip("/")
    manifest = _show(repo, f"{rev}:{folder}/artifact.json")
    if manifest is None:
        return {}                        # a new topic: no base rules
    try:
        doc = json.loads(manifest)
    except ValueError as e:
        raise Unreadable(f"{rev}:{folder}/artifact.json is no JSON: {e}") from e
    if not isinstance(doc, dict):
        raise Unreadable(f"{rev}:{folder}/artifact.json is no JSON object")
    parts = [p for p in doc.get("parts", []) if isinstance(p, dict) and isinstance(p.get("part"), str)]
    chosen = [p["part"] for p in parts if p.get("role") == "rules"] or [p["part"] for p in parts]
    rules = research_rules(repo / folder)     # a rule named in a part wins over its quote
    for part in chosen:
        text = _show(repo, f"{rev}:{folder}/{part}.md")
        if text is not None:
            rules |= draft_rules("## Rules\n" + text)
    return rules


def research_rules(folder: Path) -> dict[str, str]:
    """The rules stage 2 named in research: each verdict's rule and its prior
    claim's quote; {} when there is no research.json."""
    path = folder / "research" / "research.json"
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        raise Unreadable(f"{path} is no JSON: {e}") from e
    if not isinstance(data, dict):
        raise Unreadable(f"{path} is no JSON object")
    claims = {c["id"]: c for c in data.get("claims", []) if isinstance(c, dict) and "id" in c}
    out: dict[str, str] = {}
    for v in data.get("verdicts", []):
        rule = v.get("rule") if isinstance(v, dict) else None
        if not isinstance(rule, str) or rule in out:
            continue
        ids = [*v.get("claims", []), f"{rule}-prior"]
        prior = next((claims[c] for c in ids if is_prior(claims.get(c))), None)
        if prior and prior.get("quote"):
            out[rule] = prior["quote"]
    return out


def contradicted_rules(folder: Path) -> set[str]:
    """The rules research.json's verdicts call `contradicted`; none without research.json."""
    path = folder / "research" / "research.json"
    if not path.is_file():
        return set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        raise Unreadable(f"{path} is no JSON: {e}") from e
    if not isinstance(data, dict):
        raise Unreadable(f"{path} is no JSON object")
    return {v["rule"] for v in data.get("verdicts", [])
            if isinstance(v, dict) and isinstance(v.get("rule"), str) and v.get("verdict") == "contradicted"}


def build(base: dict[str, str], draft: dict[str, str], renames: dict[str, str],
          aliases: dict[str, str] | None = None, replaced: set[str] | None = None) -> dict:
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
        gone = [n for n in names if n in (replaced or set())]
        floor = [strength(base[n]) for n in names if n not in gone]
        lowest = min(floor) if floor else 0
        entry = {"survivor": survivor, "from": names,
                 "strength": LABELS[own], "lowest": LABELS[lowest] if floor else None}
        if gone:
            entry["replaced"] = gone
        merges.append(entry)
        if floor and own > lowest:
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
        try:
            renames = json.loads(args.renames.read_text(encoding="utf-8"))
        except ValueError:
            renames = None
    if not (isinstance(renames, dict) and all(isinstance(k, str) and isinstance(v, str)
                                              for k, v in renames.items())):
        print(json.dumps({"merges": [], "problems": [
            {"kind": "renames-malformed", "detail": f"{args.renames} is no {{old-name: new-name}} object"}]},
            indent=2, ensure_ascii=False))
        return 1
    draft = draft_rules(args.draft.read_text(encoding="utf-8"))
    aliases = recorded_aliases(args.repo / args.artifact)
    try:
        base = base_rules(args.repo, args.artifact, args.base)
        replaced = contradicted_rules(args.repo / args.artifact.rstrip("/"))
    except Unreadable as e:
        print(json.dumps({"merges": [], "problems": [{"kind": "base-unreadable", "detail": str(e)}]},
                         indent=2, ensure_ascii=False))
        return 1
    result = build(base, draft, renames, aliases, replaced)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too
    from repo_path import run_main
    run_main(main)

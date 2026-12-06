#!/usr/bin/env python3
"""Write an area's team-return file: the prior rules research routed to the team.

    python3 team_return.py <area-dir> [--repo <repo>] [--check] [--json]

`<area-dir>` is the area's grow-cookbook folder, `<workspace>/areas/<area>`
(beside its area-plan.md); the workspace is the folder that holds `areas/`
and `worklist.json`. The area's topics are the worklist batch named for the
area. A topic counts once it has reached stage 5: its topic folder,
`<area-dir>/topics/<topic>/`, has an integrate.md with an `integrated:` line,
or `review_findings.status` of it says `next: integrate` or `next: owner` (its
review is over, so its draft is final). A topic still in research, writing or
review, or with no topic folder, has had nothing leave, and is not listed, nor
is one whose survivor folder (`<repo>/cookbook/<survivor>`) lacks artifact.json
or `research/research.json`. For each topic that counts, the file lists, from
its `research/research.json`:

- every `unsupported` verdict whose rule, by its name or through the folder's
  `rule_aliases` (artifact.json, written by `cookr roles rename`), is no
  longer a rule of the folder: it left the cookbook (rule 3 of
  `rule-ownership-and-strength`). One still in its folder has not left and is
  not listed;
- every `slot` verdict carrying a prior claim (`<rule>-prior`): the old value,
  which returns as the team's setting of that slot (rule 4).

Each entry carries the prior claim's quote, word for word, and its citation
url. No team is named: the file records provenance only.

Writes `<area-dir>/team-return.md`, topics and rules sorted, so a second run
writes the same bytes. `--check` writes nothing and exits 1 when the file on
disk differs from what this run would write. Prints JSON: with `--json`
`{area, topics: [{topic, artifact, returned: [{rule, kind, slot?, text, from}]}]}`,
otherwise `{area, file, returned, written|ok}`. Exits 1 on a problem (no
batch for the area, unreadable worklist or research) or a failed --check.
Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too

import review_findings  # noqa: E402
from owner_list import _RULE, PRIOR_SOURCE, recorded_aliases, resolve  # noqa: E402

FILE = "team-return.md"
INTRO = ("Rules the research could not support (rule 3 of `rule-ownership-and-strength`). Each has left the\n"
         "cookbook and returns, word for word, to the team that wrote it, as that team's own policy. A slot's\n"
         "old value returns as the team's setting of that slot (rule 4). Written by `team_return.py`; never\n"
         "edited by hand.\n")
NONE = "No rule has left the cookbook in this area.\n"


class Problem(Exception):
    """What stops the file being written, said once."""


def _workspace(area_dir: Path) -> tuple[Path, str]:
    """The workspace holding `areas/`, and the area's name below it."""
    for above in area_dir.parents:
        if above.name == "areas":
            return above.parent, area_dir.relative_to(above).as_posix()
    raise Problem(f"{area_dir} is not under an areas/ folder")


def _read_json(path: Path) -> dict:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise Problem(f"cannot read {path}: {e}") from e
    if not isinstance(doc, dict):
        raise Problem(f"{path} is not a JSON object")
    return doc


def folder_rules(folder: Path) -> set[str]:
    """The names of the folder's rules: the named bullets of its `rules` parts."""
    manifest = _read_json(folder / "artifact.json")
    names: set[str] = set()
    for part in manifest.get("parts", []):
        if isinstance(part, dict) and part.get("role") == "rules":
            path = folder / f"{part.get('part')}.md"
            if path.is_file():
                names |= {m.group(1) for line in path.read_text(encoding="utf-8").splitlines()
                          if (m := _RULE.match(line))}
    return names


def _prior(verdict: dict, claims: dict[str, dict]) -> dict | None:
    """The verdict's prior claim: one it names quoting the cookbook's own text,
    else the topic's `<rule>-prior` claim."""
    for cid in verdict.get("claims", []):
        if isinstance(cid, str) and claims.get(cid, {}).get("source_type") == PRIOR_SOURCE:
            return claims[cid]
    named = claims.get(f"{verdict['rule']}-prior")
    return named if named and named.get("source_type") == PRIOR_SOURCE else None


def reached_integration(tdir: Path) -> bool:
    """Whether the topic folder shows the topic at stage 5 or past it."""
    if not tdir.is_dir():
        return False
    done = tdir / "integrate.md"
    if done.is_file() and any(line.startswith("integrated:") and line[len("integrated:"):].strip()
                              for line in done.read_text(encoding="utf-8").splitlines()):
        return True
    return review_findings.status(tdir)["next"] in ("integrate", "owner")


def _url(claim: dict) -> str:
    for c in claim.get("citations", []):
        if isinstance(c, dict) and isinstance(c.get("url"), str) and c["url"].strip():
            return c["url"].strip()
    return claim.get("url", "") if isinstance(claim.get("url"), str) else ""


def returned(folder: Path) -> list[dict]:
    """The topic's entries, sorted by rule: [{rule, kind, slot?, text, from}]."""
    doc = _read_json(folder / "research" / "research.json")
    claims = {c["id"]: c for c in doc.get("claims", []) if isinstance(c, dict) and isinstance(c.get("id"), str)}
    rules, aliases = folder_rules(folder), recorded_aliases(folder)
    out = []
    for v in doc.get("verdicts", []):
        if not isinstance(v, dict) or not isinstance(v.get("rule"), str):
            continue
        kind = v.get("verdict")
        if kind == "unsupported" and resolve(v["rule"], {}, aliases) in rules:
            continue                     # still in its folder: it has not left
        if kind not in ("unsupported", "slot"):
            continue
        prior = _prior(v, claims)
        if prior is None:
            continue
        entry = {"rule": v["rule"], "kind": kind}
        if kind == "slot" and isinstance(v.get("slot"), str):
            entry["slot"] = v["slot"]
        entry["text"] = " ".join(str(prior.get("quote", "")).split())
        entry["from"] = _url(prior)
        out.append(entry)
    return sorted(out, key=lambda e: (e["rule"], e["kind"]))


def build(area_dir: Path, repo: Path) -> dict:
    """{area, topics: [{topic, artifact, returned}]}, topics sorted, those with no entry left out."""
    workspace, area = _workspace(area_dir)
    batches = _read_json(workspace / "worklist.json").get("batches", [])
    batch = next((b for b in batches if isinstance(b, dict) and b.get("name") == area), None)
    if batch is None:
        raise Problem(f"{workspace / 'worklist.json'} has no batch named {area!r}")
    topics = []
    for t in batch.get("topics", []):
        survivor = t.get("survivor") if isinstance(t, dict) else None
        if not isinstance(survivor, str):
            continue
        folder = repo / "cookbook" / survivor
        name = t.get("topic") or Path(survivor).name
        if not reached_integration(area_dir / "topics" / name):
            continue                     # still in research, writing or review: nothing has left yet
        if not (folder / "artifact.json").is_file() or not (folder / "research" / "research.json").is_file():
            continue                     # not researched: nothing has left
        entries = returned(folder)
        if entries:
            topics.append({"topic": name, "artifact": survivor, "returned": entries})
    return {"area": area, "topics": sorted(topics, key=lambda t: (t["topic"], t["artifact"]))}


def render(result: dict) -> str:
    out = [f"# Team return: {result['area']}", "", INTRO]
    if not result["topics"]:
        out.append(NONE)
    for t in result["topics"]:
        out.append(f"## {t['topic']} — `{t['artifact']}`\n")
        for e in t["returned"]:
            label = (f"slot `{e['slot']}`, the team's setting" if e["kind"] == "slot" and "slot" in e
                     else "the team's setting" if e["kind"] == "slot" else "unsupported")
            out.append(f"- **{e['rule']}** ({label}): \"{e['text']}\"")
            out.append(f"  - from: `{e['from']}`")
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def main(argv: list[str] | None = None) -> int:
    from repo_path import cookbook_repo
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("area_dir", type=Path)
    ap.add_argument("--repo")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    repo = cookbook_repo(args.repo, "team_return.py")
    area_dir = args.area_dir.expanduser().resolve()
    try:
        result = build(area_dir, repo)
    except Problem as e:
        print(json.dumps({"problem": str(e)}, indent=2, ensure_ascii=False))
        return 1
    text = render(result)
    path = area_dir / FILE
    count = sum(len(t["returned"]) for t in result["topics"])
    if args.check:
        on_disk = path.read_text(encoding="utf-8") if path.is_file() else None
        ok = on_disk == text
        summary = {"area": result["area"], "file": str(path), "returned": count, "ok": ok}
    else:
        ok = True
        written = not path.is_file() or path.read_text(encoding="utf-8") != text
        if written:
            path.write_text(text, encoding="utf-8")
        summary = {"area": result["area"], "file": str(path), "returned": count, "written": written}
    print(json.dumps(result if args.json else summary, indent=2, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    from repo_path import run_main      # gapfix13 (G263, G271)
    run_main(main)

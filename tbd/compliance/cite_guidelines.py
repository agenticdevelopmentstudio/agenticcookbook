#!/usr/bin/env python3
"""Rewrite citations of the retired compliance checks as citations of guideline rules.

    python3 cite_guidelines.py <repo> [<path> ...] [--dry-run]

Reads `guideline-map.json` beside this file. Rewrites every live markdown file
under the paths (default: the repo's `cookbook/`) that cites a check, and prints
one changed artifact folder (or file) per line. Released snapshots (`versions/`),
change histories and anything in a git worktree or submodule are left alone.
Temporary: deleted with `tbd/compliance/` when no repo cites a check.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAP = json.loads((HERE / "guideline-map.json").read_text())
CHECKS = MAP["checks"]
BY_RDID = {c["check"]: c for c in CHECKS.values()}
CHECK_ID = {c["check"]: u for u, c in CHECKS.items()}
INDEX = json.loads((HERE.parents[1] / "cookbook" / "index.json").read_text())["entries"]
BY_PATH = {e["path"]: (u, e["rdid"]) for u, e in INDEX.items()}
STATUS = ["failed", "partial", "pending", "passed"]          # worst first
LINK = re.compile(r"\[([^\]\n]+)\]\((cookbook:((?:[0-9a-f-]{36}/)?)([0-9a-f-]{36})"
                  r"|agenticdevelopercookbook://([^)\s]+))\)", re.I)
BARE = re.compile(r"^\|\s*`?(adc\.check\.[a-z0-9.-]+)`?\s*\|")       # a row naming a check with no link


def target(m):
    """(rule or None, guideline rdid, link, old check name or None) a link becomes, or None."""
    label, prefix, uid, old = m[1], m[3] or "", (m[4] or "").lower(), m[5]
    if uid:
        c = CHECKS.get(uid) or BY_RDID.get(label.strip())
        return (c["rule"], c["rdid"], prefix + c["guideline"], c["check"].rsplit(".", 1)[1]) if c else None
    if old.startswith("compliance/"):
        doc, _, name = old[len("compliance/"):].partition("#")
        c = BY_RDID.get(f"adc.check.{doc.replace('/', '.')}.{name}")
        return (c["rule"], c["rdid"], own_prefix() + c["guideline"], name) if c else None
    hit = BY_PATH.get(old.split("#")[0])
    return (None, hit[1], own_prefix() + hit[0], None) if hit else None


OWN = {"prefix": ""}


def own_prefix():
    return OWN["prefix"]


def convert(text, in_compliance):
    names, out = {}, []
    for line in text.split("\n"):
        table = line.lstrip().startswith("|")
        bare = BARE.match(line)
        if bare and bare[1] in BY_RDID:
            line = f"| [{bare[1]}](cookbook:{own_prefix()}{CHECK_ID[bare[1]]}) |" + line[bare.end():]

        def sub(m):
            t = target(m)
            if t is None:
                return m[0]
            rule, rdid, link, name = t
            if name:
                names[name] = rule or rdid.rsplit(".", 1)[1]
            if rule is None:
                keep = table and not name
                return f"{m[1]} ([{rdid}](cookbook:{link}))" if keep else f"[{rdid}](cookbook:{link})"
            whole = f"[{rdid}](cookbook:{link})"
            return f"{rule} ({whole})" if table else f"`{rule}` in {whole}"

        new = LINK.sub(sub, line)
        out.append(new)
    out = merge_rows(out)
    text = "\n".join(out)
    if in_compliance:
        for name, rule in names.items():
            text = re.sub(rf"`{name}`", f"`{rule}`", text)
            text = re.sub(rf"(?<![\w.`-]){name}(?=(?::| is| as|\s*\(|,)?\s*(?:passed|partial|failed)\b)", rule, text)
    return text


def merge_rows(lines):
    """Two checks can become one rule: one row stays, with the worse status."""
    seen, out = {}, []
    for line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else None
        if cells is None:
            seen = {}
        elif len(cells) == 3 and "(cookbook:" in cells[0]:
            if cells[0] in seen:
                at = seen[cells[0]]
                old = [c.strip() for c in out[at].strip().strip("|").split("|")]
                if cells[1] in STATUS and old[1] in STATUS:
                    if STATUS.index(cells[1]) < STATUS.index(old[1]):
                        out[at] = line
                    continue
            else:
                seen[cells[0]] = len(out)
        out.append(line)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", type=Path)
    ap.add_argument("paths", nargs="*", default=["cookbook"])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    manifest = a.repo / "cookbook" / "cookbook.json"
    own = json.loads(manifest.read_text()).get("id", "").lower() if manifest.is_file() else ""
    OWN["prefix"] = "" if own == MAP["cookbook"].lower() else MAP["cookbook"] + "/"
    files = subprocess.run(["git", "-C", str(a.repo), "ls-files", "--", *a.paths],
                           check=True, capture_output=True, text=True).stdout.splitlines()
    changed = set()
    for f in files:
        p = a.repo / f
        if p.suffix != ".md" or p.is_symlink() or not p.is_file() or "versions" in Path(f).parts or p.name == "history.md":
            continue
        text = p.read_text(encoding="utf-8")
        head, sep, hist = text.partition("\n## Change History")
        new = convert(head, p.name == "compliance.md" or "\n## Compliance" in head) + sep + hist
        if new != text:
            if not a.dry_run:
                p.write_text(new, encoding="utf-8")
            changed.add(str(Path(f).parent) if (p.parent / "artifact.json").is_file() else f)
    print("\n".join(sorted(changed)))
    print(f"{len(changed)} changed", file=sys.stderr)


if __name__ == "__main__":
    main()

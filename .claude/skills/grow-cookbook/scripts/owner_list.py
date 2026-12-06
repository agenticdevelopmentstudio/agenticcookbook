#!/usr/bin/env python3
"""Route a topic's research by the rules, write its owner list and routing, and check a draft.

    python3 owner_list.py <artifact-folder> [--draft <draft.md>] [--renames <renames.json>]
        [--out <owner-list.md>] [--routing-out <routing.md>]

The rules are those of the cookbook guideline
`cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`. Research
settles each rule by them, and only what they cannot settle reaches the owner:

- `contradicted` (rule 2, rule 3): routed **replaced**; the author writes the
  rule from the verdict's research claims, never from the prior text;
- `unsupported` (rule 3): routed **returned**; the rule leaves the guideline
  and goes to the area's team-return file;
- `slot` (rule 4): routed **slotted**; the rule names a slot the draft's
  `## Slots` declares, and the team's lens sets its value;
- `split`: a real split, the one thing the owner decides. The rule stands at
  SHOULD naming both sides until the owner answers.

Two outputs for two readers, from one read of research.json:

- owner-list.md (`--out`), the owner's: `## Real splits` (each split's rule,
  question and the claims of each side) and `## Open questions` (legacy
  questions only: research written before cookr 0.24.0 that no split asks and
  the dedupe keeps).
- routing.md (`--routing-out`), the author's: `## Replace`, `## Leave out`,
  `## Slots`, `## Merge` (the merge rule, always present) and `## Deduped
  questions` (`none` when empty).

The dedupe (no question restates a rule on the list): a split's question is
shown once, with its rule; a legacy open question that names a routed rule
(a contradicted, unsupported, slot or split verdict's; its kebab name, or
that name with its hyphens read as spaces, case-insensitive, at word
boundaries) is dropped into `deduped` with the rule it names, and routing.md
prints it under `## Deduped questions`, never silently lost. A supported or
new rule is never routed, so a question naming one stays open.

With `--draft` (stage 3 onward), each routed verdict gets a status from the
draft's `## Rules` and `## Slots`; a verdict's rule name resolves through the
artifact's recorded aliases (artifact.json `rule_aliases`, `{old: current}`,
written by `cookr roles rename`) and then this run's `--renames`
(renames.json, `{old: new}`):

| verdict | right | problems |
|---|---|---|
| contradicted | `replaced` | `kept-prior`, `not-replaced`, `dropped` |
| unsupported | `returned` | `kept-unsupported` |
| slot | `slotted` | `kept-prior`, `undeclared-slot`, `slot-not-named`, `dropped` |
| split | `split` | `kept-prior`, `split-not-should`, `split-one-sided`, `dropped` |

`kept-prior`: the rule cites a prior-cookbook-text claim (old text is never
evidence, rule 3). `not-replaced`: it cites none of the verdict's research
claims. `split-one-sided`: the rule cites claims of fewer than two sides,
counting a side only by claims no other side holds. `slot-not-named`: the rule's text does not name its slot in
backticks, so it may still fix the value itself. Every other rule of the draft is checked too: one citing a prior
claim (any claim quoting the cookbook's own text, or any verdict's
`<rule>-prior`) is `kept-prior` on the verdict that claim belongs to, or
`kept-unsupported` when that verdict is `unsupported`; one whose text is an
`unsupported` verdict's prior quote, under whatever name, is
`kept-unsupported` on that verdict. A problem exits 1. Without a draft every status is `not-written`.

`malformed-input`: research.json or renames.json is no JSON, or not the
shape read here (claims with string ids, verdicts each naming its rule, a
renames object of strings); its `detail` says which, and nothing is routed.

Prints JSON {"splits", "settled": {"replaced", "returned", "slotted"},
"open_questions", "deduped", "problems"}.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PRIOR_SOURCE = "prior cookbook text"
_RULE = re.compile(r"^- \*\*([a-z0-9-]+)\*\*:\s*(.*)$")
_SLOT = re.compile(r"^[-*+]\s+`([a-z0-9]+(?:-[a-z0-9]+)*)`:\s*(.*)$")
_CITATION = re.compile(r"\s*\((?:claim|claims):[^)]*\)\s*$")
_CITED = re.compile(r"\((?:claim|claims):\s*([^)]*)\)")
_MUST = re.compile(r"\b(MUST|SHALL|REQUIRED)\b")
_SHOULD = re.compile(r"\b(SHOULD|RECOMMENDED)\b")

MERGE_RULE = ("Two or more rules of this guideline that require the same practice are written as "
              "one rule, at the lowest strength among them; where one carves out a narrower case, "
              "the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping "
              "to the survivor (rule 8). `rule_merges.py` checks the strength.")
PROBLEMS = frozenset({"kept-prior", "not-replaced", "dropped", "kept-unsupported", "undeclared-slot",
                      "slot-not-named", "split-not-should", "split-one-sided", "malformed-input"})


def is_prior(claim: dict | None) -> bool:
    """A claim quoting the cookbook's own text before research."""
    return bool(claim) and claim.get("source_type") == PRIOR_SOURCE


def _norm(text: str) -> str:
    return " ".join(text.split())


def _section(text: str, heading: str) -> list[str]:
    """The lines of a draft's `## <heading>` section."""
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.strip() == f"## {heading}"
            continue
        if inside:
            out.append(line)
    return out


def _bodies(text: str) -> dict[str, str]:
    """Each named rule of a draft's `## Rules` section: name -> its raw text,
    continuation paragraphs joined, citations kept."""
    rules: dict[str, str] = {}
    current = None
    for line in _section(text, "Rules"):
        m = _RULE.match(line)
        if m:
            current = m.group(1)
            rules[current] = m.group(2)
        elif not line.strip():
            continue  # a blank line inside a bullet: its next paragraph is indented
        elif current and line.startswith((" ", "\t")):
            rules[current] += " " + line.strip()
        else:
            current = None
    return rules


def draft_rules(text: str) -> dict[str, str]:
    """Each named rule of a draft's `## Rules` section: name -> text without its citation."""
    return {name: _norm(_CITATION.sub("", body)) for name, body in _bodies(text).items()}


def draft_slots(text: str) -> set[str]:
    """The slot names a draft's `## Slots` section declares (``- `name`: text``,
    the form cookr's `slots` role reads)."""
    return {m.group(1) for line in _section(text, "Slots") if (m := _SLOT.match(line))}


def cited(body: str) -> set[str]:
    """The claim ids a rule's text cites, in every `(claim: …)` or `(claims: …)`."""
    return {c.strip() for group in _CITED.findall(body) for c in group.split(",") if c.strip()}


def resolve(name: str, renames: dict[str, str], aliases: dict[str, str] | None = None) -> str:
    """The name a verdict's rule is written under now: a name this run renames
    resolves through renames.json; any other goes through the artifact's
    recorded aliases to the rule's published name, and then through renames.json,
    which renames published names."""
    if name in renames:
        return renames[name]
    current = (aliases or {}).get(name, name)
    return renames.get(current, current)


def recorded_aliases(folder: Path) -> dict[str, str]:
    """The artifact's `rule_aliases` ({} when it has no artifact.json or none):
    its string entries only; `cookr validate` reports a malformed one."""
    manifest = folder / "artifact.json"
    if not manifest.is_file():
        return {}
    found = json.loads(manifest.read_text(encoding="utf-8")).get("rule_aliases")
    if not isinstance(found, dict):
        return {}
    return {k: v for k, v in found.items() if isinstance(k, str) and isinstance(v, str)}


def _publisher(claim: dict) -> str:
    return "; ".join(dict.fromkeys(c.get("publisher", "") for c in claim.get("citations", [])
                                   if c.get("publisher"))) or claim.get("source_type", "")


def _names_rule(question: str, rule: str) -> bool:
    words = rule.split("-")
    kebab = r"(?<![A-Za-z0-9-])" + re.escape(rule) + r"(?![A-Za-z0-9-])"
    spaced = r"(?<![A-Za-z0-9])" + r"\s+".join(map(re.escape, words)) + r"(?![A-Za-z0-9])"
    return bool(re.search(kebab, question, re.I) or re.search(spaced, question, re.I))


def _status(verdict: dict, claims: dict, rules: dict[str, str] | None, slots: set[str],
            renames: dict[str, str], aliases: dict[str, str]) -> tuple[str, list[str], str | None]:
    """(status, every problem, the name it is written under) for one routed verdict."""
    kind, name = verdict["verdict"], resolve(verdict["rule"], renames, aliases)
    if rules is None:
        return "not-written", [], None
    body = rules.get(name)
    if kind == "unsupported":
        return ("kept-unsupported", ["kept-unsupported"], name) if body is not None else ("returned", [], None)
    if body is None:
        return "dropped", ["dropped"], None
    ids = cited(body)
    named = set(verdict.get("claims", []))
    prior = {c for c in named if is_prior(claims.get(c))} | {f"{verdict['rule']}-prior"}
    problems: list[str] = []
    if kind == "contradicted":
        if ids & prior:
            problems.append("kept-prior")
        elif not ids & (named - prior):
            problems.append("not-replaced")
        right = "replaced"
    elif kind == "slot":
        if ids & prior:
            problems.append("kept-prior")
        if verdict.get("slot") not in slots:
            problems.append("undeclared-slot")
        if f"`{verdict.get('slot')}`" not in _CITATION.sub("", body):
            problems.append("slot-not-named")
        right = "slotted"
    else:  # split
        if ids & prior:
            problems.append("kept-prior")
        text = _CITATION.sub("", body)
        if _MUST.search(text) or not _SHOULD.search(text):
            problems.append("split-not-should")
        sides = [set(s) for s in verdict.get("sides", [])]
        own = [s - set().union(*(o for j, o in enumerate(sides) if j != i)) for i, s in enumerate(sides)]
        if sum(1 for s in own if s & ids) < 2:     # a claim on two sides speaks for neither
            problems.append("split-one-sided")
        right = "split"
    return (problems[0] if problems else right), problems, name


def _draft_problems(rules: dict[str, str], verdicts: list, claims: dict, renames: dict[str, str],
                    aliases: dict[str, str], found: list[dict], returned: list[dict]) -> list[dict]:
    """The problems of draft rules no routed verdict's check saw: a rule citing a
    prior claim (`kept-prior`), and a rule whose text is an unsupported verdict's
    prior quote under another name (`kept-unsupported`, which also marks that
    verdict's entry in `returned`). A name already reported is not reported again."""
    seen = {p.get("written_as") for p in found}
    verdicts = [v for v in verdicts if isinstance(v, dict) and isinstance(v.get("rule"), str)]
    by_name = {resolve(v["rule"], renames, aliases): v for v in verdicts}
    prior_ids = {cid for cid, c in claims.items() if is_prior(c)} | {f"{v['rule']}-prior" for v in verdicts}
    left = {}
    for v in verdicts:
        if v.get("verdict") == "unsupported":
            for cid in [*v.get("claims", []), f"{v['rule']}-prior"]:
                quote = claims.get(cid, {}).get("quote") if is_prior(claims.get(cid)) else None
                if isinstance(quote, str) and quote.strip():
                    left[_norm(quote).lower()] = v["rule"]
    owner = {}                           # a prior claim id -> the verdict it belongs to
    for v in verdicts:
        for cid in [*v.get("claims", []), f"{v['rule']}-prior"]:
            if cid in prior_ids:
                owner.setdefault(cid, v)
    out = []

    def keep_unsupported(rule: str, name: str) -> None:
        out.append({"rule": rule, "verdict": "unsupported", "status": "kept-unsupported", "written_as": name})
        for entry in returned:
            if entry["rule"] == rule:
                entry["status"], entry["written_as"] = "kept-unsupported", name

    for name, body in sorted(rules.items()):
        if name in seen:
            continue
        hits = sorted(cited(body) & prior_ids)
        verdict = by_name.get(name) or next((owner[c] for c in hits if c in owner), None)
        if hits and verdict and verdict.get("verdict") == "unsupported":
            keep_unsupported(verdict["rule"], name)
        elif hits:
            out.append({"rule": verdict["rule"] if verdict else name,
                        "verdict": verdict.get("verdict", "") if verdict else "none",
                        "status": "kept-prior", "written_as": name})
        elif gone := left.get(_norm(_CITATION.sub("", body)).lower()):
            keep_unsupported(gone, name)
    return out


def _load(path: Path, what: str, why: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        why.append(f"{what} is no JSON: {e}")
        return None


def _malformed(data, names) -> list[str]:
    """What is wrong with the shapes build reads; [] when nothing is."""
    why = []
    if not (isinstance(names, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in names.items())):
        why.append("renames.json is no {old-name: new-name} object of strings")
    if not isinstance(data, dict):
        return why + ["research.json is no JSON object"]
    for key in ("claims", "verdicts", "open_questions"):
        if not isinstance(data.get(key, []), list):
            why.append(f"research.json `{key}` is no list")
    if why:
        return why
    why += [f"claim {i} has no string id" for i, c in enumerate(data.get("claims", []))
            if not (isinstance(c, dict) and isinstance(c.get("id"), str))]
    for i, v in enumerate(data.get("verdicts", [])):
        if not (isinstance(v, dict) and isinstance(v.get("rule"), str) and v["rule"]):
            why.append(f"verdict {i} names no rule")
        elif not all(isinstance(v.get(k, []), list) for k in ("claims", "sides")):
            why.append(f"verdict {i} ({v['rule']}): `claims` or `sides` is no list")
    return why


def build(folder: Path, draft: Path | None = None, renames: Path | None = None) -> dict:
    why: list[str] = []
    data = _load(folder / "research" / "research.json", "research.json", why)
    names = _load(renames, "renames.json", why) if renames and renames.is_file() else {}
    why = why or _malformed(data, names)
    if why:
        return {"splits": [], "settled": {"replaced": [], "returned": [], "slotted": []},
                "open_questions": [], "deduped": [],
                "problems": [{"rule": "", "verdict": "", "status": "malformed-input", "detail": w} for w in why]}
    claims = {c["id"]: c for c in data.get("claims", [])}
    text = draft.read_text(encoding="utf-8") if draft else None
    rules = _bodies(text) if text is not None else None
    slots = draft_slots(text) if text is not None else set()
    aliases = recorded_aliases(folder)
    splits, problems = [], []
    settled: dict[str, list] = {"replaced": [], "returned": [], "slotted": []}
    routing = {"contradicted": "replaced", "unsupported": "returned", "slot": "slotted"}
    for verdict in data.get("verdicts", []):
        kind = verdict.get("verdict")
        if kind not in (*routing, "split"):
            continue
        status, found, written = _status(verdict, claims, rules, slots, names, aliases)
        named = verdict.get("claims", [])
        prior = next((claims[c] for c in named if is_prior(claims.get(c))), None)
        entry = {"rule": verdict["rule"], "status": status}
        if written and written != verdict["rule"]:
            entry["written_as"] = written
        if kind == "split":
            entry |= {"question": verdict.get("question", ""),
                      "sides": [[{"id": c, "claim": claims.get(c, {}).get("claim", ""),
                                  "publisher": _publisher(claims.get(c, {}))} for c in side]
                                for side in verdict.get("sides", [])]}
            splits.append(entry)
        else:
            entry |= {"prior": prior.get("quote", "") if prior else "", "prior_claim": prior["id"] if prior else "",
                      "claims": [{"id": c, "claim": claims[c].get("claim", ""),
                                  "publisher": _publisher(claims[c])}
                                 for c in named if c in claims and not is_prior(claims[c])]}
            if kind == "slot":
                entry["slot"] = verdict.get("slot", "")
            settled[routing[kind]].append(entry)
        problems += [{"rule": verdict["rule"], "verdict": kind, "status": p,
                      **({"written_as": written} if written else {})} for p in found]
    if rules is not None:
        problems += _draft_problems(rules, data.get("verdicts", []), claims, names, aliases, problems,
                                    settled["returned"])
    asked = {s["question"] for s in splits}
    ruled = [v["rule"] for v in data.get("verdicts", [])
             if v.get("rule") and v.get("verdict") in (*routing, "split")]
    open_questions, deduped = [], []
    for q in data.get("open_questions", []):
        if q in asked:
            continue
        hit = next((r for r in ruled if _names_rule(q, r)), None)
        if hit:
            deduped.append({"question": q, "rule": hit})
        else:
            open_questions.append(q)
    return {"splits": splits, "settled": settled, "open_questions": open_questions,
            "deduped": deduped, "problems": problems}


def _flag(status: str) -> str:
    return f" PROBLEM: {status}" if status in PROBLEMS else ""


def render(topic: str, result: dict) -> str:
    """owner-list.md: the real splits and the legacy open questions, nothing else."""
    out = [f"# Owner list: {topic}", "",
           "Only a real split reaches the owner: research settles strength (rule 2) and values "
           "(rule 4), and a contradicted or unsupported rule is replaced or returned (rule 3). "
           "Each split's rule stands at SHOULD naming both sides until the owner answers.", "",
           "## Real splits", ""]
    if not result["splits"]:
        out.append("none")
    for s in result["splits"]:
        out.append(f"- **{s['rule']}**: {s['question']}{_flag(s['status'])}")
        for i, side in enumerate(s["sides"], 1):
            out.append(f"  - side {i}:")
            out += [f"    - {c['claim']} ({c['publisher']}; claim `{c['id']}`)" for c in side]
    out += ["", "## Open questions", ""]
    out += [f"- {q}" for q in result["open_questions"]] or ["none"]
    return "\n".join(out) + "\n"


def render_routing(topic: str, result: dict) -> str:
    """routing.md: what the rules settled, for the author to write."""
    settled = result["settled"]

    def claims(entry: dict) -> list[str]:
        return [f"  - from: {c['claim']} ({c['publisher']}; claim `{c['id']}`)" for c in entry["claims"]]

    out = [f"# Routing: {topic}", "",
           "The rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength` settled "
           "these; write them as routed. Old text is an input, never evidence: no rule cites a prior "
           "claim.", "", "## Replace", ""]
    if not settled["replaced"]:
        out.append("none")
    for r in settled["replaced"]:
        out.append(f"- **{r['rule']}** (contradicted): write it from the research claims below, at the "
                   f"strength research.md says they support; never the prior text.{_flag(r['status'])}")
        out += claims(r)
    out += ["", "## Leave out", ""]
    if not settled["returned"]:
        out.append("none")
    for r in settled["returned"]:
        out.append(f"- **{r['rule']}** (unsupported): leave it out of the guideline; it returns to the "
                   f"team as its own policy through the area's team-return file.{_flag(r['status'])}")
        if r["prior"]:
            out.append(f"  - prior text: \"{r['prior']}\"")
    out += ["", "## Slots", ""]
    if not settled["slotted"]:
        out.append("none")
    for r in settled["slotted"]:
        out.append(f"- **{r['rule']}** (slot `{r['slot']}`): declare `{r['slot']}` in `## Slots` and "
                   f"write the rule naming it; no source fixes its value, so the team's lens sets it."
                   f"{_flag(r['status'])}")
        out += claims(r)
        if r["prior"]:
            out.append(f"  - the old value, which returns as the team's setting: \"{r['prior']}\"")
    out += ["", "## Merge", "", MERGE_RULE, "", "## Deduped questions", ""]
    out += [f"- {d['question']} (names `{d['rule']}`, routed above)" for d in result["deduped"]] or ["none"]
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder", type=Path)
    ap.add_argument("--draft", type=Path)
    ap.add_argument("--renames", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--routing-out", type=Path)
    args = ap.parse_args(argv)
    result = build(args.folder, args.draft, args.renames)
    if args.out:
        args.out.write_text(render(args.folder.name, result), encoding="utf-8")
    if args.routing_out:
        args.routing_out.write_text(render_routing(args.folder.name, result), encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too
    from repo_path import run_main      # gapfix13 (G263, G271)
    run_main(main)

#!/usr/bin/env python3
"""Fill the skill's prompts and keep a topic's write brief, round by round.

    python3 write_brief.py prompt <name> --repo R --cookr-py P [--today D] [--set k=v ...]
    python3 write_brief.py write  <topic-dir> --repo R --cookr-py P --artifact A [--kind K] [--today D] [--restart]
    python3 write_brief.py append <topic-dir>
    python3 write_brief.py review <topic-dir> --repo R --cookr-py P --artifact A [--today D]
    python3 write_brief.py lossless <topic-dir> --report <roles-lossless-output.json>
    python3 write_brief.py draft-lossless <topic-dir> --report <roles-lossless-draft-output.json>

Every prompt the skill dispatches is a template in prompts/ with `{{name}}`
placeholders; this fills it. Each fill carries today's date, the privacy line
and the exact cookr line (`<python> -P <cookr> -p <repo>`, `<cookr>` being the
installed cookr command: `--cookr PATH` where --repo is taken, else $COOKR_CMD, else `cookr` on PATH; cookr_command.py; with
no cookr command a fill is an error, exit 2); `{{criteria}}` is prompts/criteria.md, the review criteria, filled
in place. A placeholder left unfilled is an error (exit 2), never a blank.

`write` builds <topic-dir>/write-brief.md: the criteria verbatim, the strength
rule, the verdicts, the second check's corrections per claim (the `- correction:`
lines apply_second_check.py writes), the frontmatter rule, the owner list and
the routing (owner_list.py, built once: `{{owner}}` holds the real splits and
open questions, `{{routing}}` what the rules settled), with absolute paths. It
writes owner-list.md and routing.md beside the brief. It runs in round 1
only: once the topic dir holds a `review-<N>.md` or a `lossless-<N>.md`,
`write` refuses (exit 4, naming the file), since rebuilding the brief would drop the `## Round <N>
findings` and `## Lossless failure after round <N>` sections. With
`--restart` (after stage 5 sent a research finding back to stage 2) it first
moves the stopped run whole into a new `run-<k>/` subfolder (k the next free
number): every file and folder at the topic's top level but the inputs in
RESTART_KEEPS (base.txt, current.md, stage 2's research-brief.md,
team-run.md, agent-run.md and second-check.md, a research/ folder, earlier
run-<k>/ folders and dotfiles), so review-N.md, lossless-N.md, draft-N.md,
diff-N.md, disputes.md (its ids belong to the old run), draft.md, review.md,
integrate.md, owner-list.md, routing.md, renames.json (the author's renames
and merges belong to the old draft), the filled prompts, lossless-run.json and
any log all go; write-brief.md stays, rebuilt, its `## From` sections kept.
integrate.md goes whole (its `## For the owner` findings carry the old run's
round ids, and its `integrated:` line the old run's end), but every
`## From <topic>'s review` section in it (a finding a sibling's review routed
there) is written back to a new top-level integrate.md, so it still reaches
the owner. Then
it writes as usual: the topic starts again at round 1 and keeps its earlier
runs. Everything
`write` reads (research.json, the owner list, second-check.md) is read
before anything moves: a failure (exit 5) moves nothing. `write` keeps every
`## From <topic>'s review` section already in write-brief.md (a finding a
sibling's review routed here), verbatim, at the end of the rebuilt brief.
When the artifact's lossless.json (committed by an earlier run of the topic)
names another base than the topic's base.txt, or none, `write` moves it to
<topic-dir>/lossless-previous.json, so this run's author starts the
accounting afresh against this run's base.

`append`, run after each review, saves draft.md as draft-N.md and review.md as
review-N.md (N = the round) and appends `## Round N findings` to the brief:
each finding with its id (R<N>.<n>) and any new disputes.md lines. The same
review twice is no new round. A round past the cap is refused (exit 3): after
round 3 open findings go to the owner (review_findings.py owner). The cap is
3 plus one round per recorded lossless failure, plus the extra round when
earned. A round after the topic stopped (review_findings.py status says
`stop`) is refused too (exit 3), whatever the cap.

`lossless`, run on a hard failure of stage 5's `cookr roles lossless` (its
JSON output saved to a file), records the failure: each failed account and
each missing sentence becomes a finding `L<N>.<n>` (N the review rounds so
far) in <topic-dir>/lossless-<N>.md, and the brief gets `## Lossless failure
after round N` listing them. The failure opens one round past the cap: the
author restores each sentence, or records it in lossless.json in the same
turn (a `moved` entry with `follows`, a `revised` one naming claims, or a
`dropped` one naming claims) with the reason in disputes.md, and the next
scoped review, which lists it among the open findings, rules on it. Run twice
on the same report it changes nothing; a report with no failure is refused
(exit 1).

`draft-lossless`, run in stage 3 after the step-7 checks pass, on the JSON
output of `cookr roles lossless <artifact> --base <base> --draft`, catches
lost sentences and failed accounts before review:
- each `missing` sentence (a base sentence in the draft nowhere that no
  entry accounts for) is listed in the brief under `## Lost sentences in the
  draft before round N` (N the next review round), and each failed entry
  (a tripwire, an unrouted `follows`, a judged fail; not one only awaiting
  its judge) under `## Lossless entries failed before round N`, each
  replacing that section's earlier copy; it exits 1, which sends the draft
  back to the author;
- with none of those, each entry not verbatim that has no judged pass, or a
  stale one, is printed as `{"round", "judge": [...]}` and it exits 6: the
  orchestrator runs the lossless judge on them, then `--draft` and
  `draft-lossless` again;
- with nothing left it writes nothing and exits 0.
None of this spends a review round. A report with no `missing` list is
refused (exit 5).

`review` writes <topic-dir>/review-prompt.md for the next round: round 1 the
full review, from round 2 the scoped re-review, given the earlier review-N.md
files, disputes.md, the findings still open and the diff from the last draft
(written to diff-N.md).
"""

from __future__ import annotations

import argparse
import datetime as _dt
import difflib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

import apply_second_check  # noqa: E402
import cookr_command  # noqa: E402
import owner_list  # noqa: E402
import repo_path  # noqa: E402
import review_findings  # noqa: E402

PROMPT_DIR = HERE / "prompts"
PROMPTS = ("research", "second-check", "write-brief", "author", "review-full", "review-scoped",
           "lossless-judge")
PRIVACY = ("Privacy: put no personal names, email addresses or project details in any web "
           "search or fetch; search for the topic only.")
FRONTMATTER = ("updates `summary` (one line that says what the new text covers and when it applies, "
               "with no size limit: cookr cuts it at 1,024 characters), `tags`, `platforms` and "
               "`related` to match the new text, and leaves `version`, `modified` and Change History to "
               "stage 5's `cookr bump`.")
_SLOT = re.compile(r"\{\{([a-z_]+)\}\}")


class Unfilled(ValueError):
    """A template placeholder with no value."""


class TooManyRounds(RuntimeError):
    """A review round past review_findings.MAX_ROUNDS."""


class AlreadyWritten(RuntimeError):
    """`write` run on a topic whose rounds have begun."""


class Unreadable(RuntimeError):
    """Something `write` reads is missing or malformed."""


_from_sections = review_findings.from_sections   # a `## From <topic>'s review` section, verbatim


def cookr_line(repo: str, cookr_py: str) -> str:
    """The cookr line: the installed cookr command, run under `cookr_py`."""
    command = cookr_command.find()
    if command is None:
        raise Unfilled(cookr_command.MISSING)
    return cookr_command.line(repo, cookr_py, command)


def require_dependencies(repo: str, cookr_py: str) -> str:
    """` --require-dependencies` when `cookr dependencies --json` lists any dependency of the repo, else "": every
    `cookr validate` a prompt runs passes it then (SKILL.md, *The cookr this skill runs*; review f6)."""
    try:
        return " --require-dependencies" if repo_path.dependencies(repo, cookr_py) else ""
    except SystemExit as e:
        raise Unfilled(str(e)) from None


def common(repo: str, cookr_py: str, today: str | None = None, **extra) -> dict:
    return {"repo": repo, "cookr": cookr_line(repo, cookr_py), "privacy": PRIVACY,
            "require_dependencies": require_dependencies(repo, cookr_py),
            "today": today or _dt.date.today().isoformat(),
            "max_rounds": str(review_findings.MAX_ROUNDS), **extra}


def fill(name: str, values: dict) -> str:
    text = (PROMPT_DIR / f"{name}.md").read_text(encoding="utf-8")
    if "{{criteria}}" in text:
        text = text.replace("{{criteria}}", (PROMPT_DIR / "criteria.md").read_text(encoding="utf-8").rstrip("\n"))
    missing = sorted({m for m in _SLOT.findall(text) if m not in values})
    if missing:
        raise Unfilled(f"{name}: unfilled {', '.join(missing)}")
    return _SLOT.sub(lambda m: str(values[m.group(1)]), text)


def _research(repo: str, artifact: str) -> dict:
    return json.loads((Path(repo) / artifact / "research" / "research.json").read_text(encoding="utf-8"))


def _corrections(tdir: Path) -> tuple[str, str]:
    """The second check's corrections, split: claims it refuted (criteria 3:
    they cannot carry MUST), and claims that only lost a citation (still
    supported; their strength is unchanged)."""
    check = tdir / "second-check.md"
    blocks = apply_second_check.parse(check.read_text(encoding="utf-8")) if check.exists() else []
    refuted = [f"- {b['id']}: {b['correction']}" for b in blocks
               if "correction" in b and apply_second_check.is_refuted(b)]
    dropped = [f"- {b['id']}: {b['correction']}" for b in blocks
               if "correction" in b and not apply_second_check.is_refuted(b)]
    return "\n".join(refuted) or "none", "\n".join(dropped) or "none"


# What `write --restart` leaves at a topic's top level: its inputs, which
# stage 2 (re)wrote or stage 3 keeps for every run (base.txt, current.md), and
# write-brief.md, which `write` rebuilds in place keeping its `## From`
# sections. Everything else there is the stopped run's and moves; integrate.md's
# `## From` sections (ROUTED) are then written back to the top level.
RESTART_KEEPS = ("base.txt", "current.md", "research-brief.md", "team-run.md", "agent-run.md",
                 "second-check.md", "research", "write-brief.md")
ROUTED = "integrate.md"
_RUN_DIR = re.compile(r"^run-\d+$")
_INTEGRATED = re.compile(r"(?m)^integrated:.*(?:\n|$)")   # the stopped run's end, never routed


def restart(tdir: Path) -> Path | None:
    """Move the stopped run whole into a new run-<k>/ (k the next free
    number): every file and folder at the topic's top level except
    RESTART_KEEPS, the run-<k>/ folders and dotfiles. The numbered round
    files, disputes.md (its ids belong to the old run), draft.md, review.md,
    integrate.md, owner-list.md, routing.md, renames.json, the filled
    prompts, lossless-run.json and any log all go. Then only what sibling topics routed to integrate.md (its
    `## From <topic>'s review` sections, verbatim) is written back to a new
    top-level integrate.md; the run's own `## For the owner` and its
    `integrated:` line stay in run-<k>/. None when there is nothing to move."""
    files = sorted(p for p in tdir.iterdir()
                   if p.name not in RESTART_KEEPS and not p.name.startswith(".")
                   and not (p.is_dir() and _RUN_DIR.match(p.name)))
    if not files:
        return None
    k = 1
    while (tdir / f"run-{k}").exists():
        k += 1
    run = tdir / f"run-{k}"
    run.mkdir()
    for p in files:
        p.rename(run / p.name)
    moved = run / ROUTED
    routed = _from_sections(moved.read_text(encoding="utf-8")) if moved.is_file() else []
    if routed:
        body = "\n".join(_INTEGRATED.sub("", s).rstrip("\n") + "\n" for s in routed)
        (tdir / ROUTED).write_text(f"# Integrate: {tdir.name}\n\n{body}", encoding="utf-8")
    return run


PREVIOUS_LOSSLESS = "lossless-previous.json"


def _stale_lossless(tdir: Path, repo: str, artifact: str) -> Path | None:
    """The artifact's lossless.json when it was written for another base than
    the topic's base.txt (a topic grown again, its last run's accounting
    committed with it), else None. A file with no readable `base` is stale."""
    acct = Path(repo) / artifact / "lossless.json"
    base_txt = tdir / "base.txt"
    if not acct.is_file() or not base_txt.is_file():
        return None
    base = base_txt.read_text(encoding="utf-8").strip()
    try:
        old = json.loads(acct.read_text(encoding="utf-8")).get("base")
    except (ValueError, AttributeError):
        old = None
    return None if isinstance(old, str) and old.strip() == base else acct


def write(tdir: Path, repo: str, cookr_py: str, artifact: str, kind: str = "existing",
          today: str | None = None, restart_run: bool = False) -> Path:
    started = [p for stem in ("review", "lossless") for _, p in _saved(tdir, stem)]
    if started and not restart_run:
        raise AlreadyWritten(f"{started[0]} exists: `write` runs in round 1 only, and a later round runs "
                             "nothing; after stage 2 re-ran this topic's research, use `write --restart`")
    # Read and build everything first: a failure here moves and writes nothing.
    path = tdir / "write-brief.md"
    try:
        data = _research(repo, artifact)
        verdicts = "\n".join(f"- {v['rule']}: {v['verdict']} (claims: {', '.join(v.get('claims', []))})"
                             for v in data.get("verdicts", [])) or "none"
        routed = owner_list.build(Path(repo) / artifact)
        owner = owner_list.render(tdir.name, routed)
        routing = owner_list.render_routing(tdir.name, routed)
        refuted, dropped = _corrections(tdir)
        kept = _from_sections(path.read_text(encoding="utf-8")) if path.exists() else []
        stale = _stale_lossless(tdir, repo, artifact)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        raise Unreadable(f"cannot build the brief, nothing changed: {type(e).__name__}: {e}") from e
    text = fill("write-brief", common(repo, cookr_py, today, artifact=artifact, topic=tdir.name,
                                      topic_dir=str(tdir), kind=kind, verdicts=verdicts,
                                      refuted=refuted, dropped=dropped,
                                      owner=owner.split("\n", 2)[2].strip(),
                                      routing=routing.split("\n", 2)[2].strip(), frontmatter=FRONTMATTER))
    if kept:
        text = text.rstrip("\n") + "\n\n" + "\n".join(kept)
    if restart_run:
        restart(tdir)
    if stale is not None:
        # The last run's accounting is for another base: this run starts its own.
        stale.rename(tdir / PREVIOUS_LOSSLESS)
    (tdir / "owner-list.md").write_text(owner, encoding="utf-8")
    (tdir / "routing.md").write_text(routing, encoding="utf-8")
    path.write_text(text, encoding="utf-8")
    return path


def _saved(tdir: Path, stem: str) -> list[tuple[int, Path]]:
    pat = re.compile(rf"^{stem}-(\d+)\.md$")
    return sorted((int(m.group(1)), p) for p in tdir.glob(f"{stem}-*.md") if (m := pat.match(p.name)))


def append(tdir: Path) -> dict:
    review = (tdir / "review.md").read_text(encoding="utf-8")
    reviews = _saved(tdir, "review")
    if reviews and reviews[-1][1].read_text(encoding="utf-8") == review:
        return {"round": reviews[-1][0], "new": False}
    n = len(reviews) + 1
    before = review_findings.status(tdir)
    if before["next"] == "stop":
        raise TooManyRounds(f"round {n} refused: the topic stopped ({before['why']}); "
                            "see review_findings.py status")
    cap = before["allowed_rounds"]
    if n > cap:
        raise TooManyRounds(f"round {n} is past {cap}: see review_findings.py status for the "
                            "topic's next step (owner or stop)")
    (tdir / f"review-{n}.md").write_text(review, encoding="utf-8")
    if (tdir / "draft.md").exists():
        (tdir / f"draft-{n}.md").write_text((tdir / "draft.md").read_text(encoding="utf-8"), encoding="utf-8")
    parsed = review_findings.parse(review, n)
    brief_path = tdir / "write-brief.md"
    brief = brief_path.read_text(encoding="utf-8") if brief_path.exists() else ""
    out = [f"## Round {n} findings", "",
           f"Verdict: {parsed['verdict']}. Fix each finding, or dispute it in disputes.md "
           "(`- <id>: <why, citing the claim or rule>`); a disputed finding is not obeyed. "
           + LOSSLESS_DISPUTE, ""]
    out += [f"- {f['id']}: " + f["text"].replace("\n", "\n  ") for f in parsed["findings"]] or ["none"]
    out += _lint_for_author(parsed["lint"])
    disputes = tdir / "disputes.md"
    if disputes.exists():
        new = [ln for ln in disputes.read_text(encoding="utf-8").splitlines() if ln.strip() and ln not in brief]
        if new:
            out += ["", f"Disputes so far (disputes.md):", ""] + new
    brief_path.write_text(brief.rstrip("\n") + "\n\n" + "\n".join(out) + "\n", encoding="utf-8")
    return {"round": n, "new": True, "findings": len(parsed["findings"]), "verdict": parsed["verdict"]}


def _fence(lines: list[str]) -> str:
    """A code fence no line inside can close: four backticks, or one more than
    the longest backtick run in `lines`."""
    longest = max((len(run) for l in lines for run in re.findall(r"`+", l)), default=0)
    return "`" * max(4, longest + 1)


def _lint_for_author(lint: dict) -> list[str]:
    """The round's lint result for the brief: a failed lint is the draft's to
    fix; a missing or malformed lint line is the reviewer's, not the draft's."""
    if lint["state"] == "clean":
        return []
    if lint["state"] == "fail":
        fence = _fence(lint["report"])
        return ["", f"Lint failed (`{lint['reason']}`): fix each lint error in the draft. The review's "
                "`## Lint` section:", "", fence, *lint["report"], fence]
    return ["", f"The review's lint result could not be read ({lint['reason']}). That is the reviewer's "
            "fault, not the draft's: the next review restates the lint-line rule. Leave the draft "
            "unchanged on lint grounds."]


LINT_RULE = ("Round {n}'s review did not end `## Lint` with the lint line. End `## Lint` with exactly "
             "`lint: clean` or `lint: fail <n>` as its last line, before the verdict line; a script reads "
             "only that line, and a missing or malformed one fails the round.")


EXTRA_ROUND = ("This is the extra round after the lossless round: rule only on the findings listed "
               "above. Raise no new finding, not even on text the diff shows changed.")


def review(tdir: Path, repo: str, cookr_py: str, artifact: str, today: str | None = None) -> dict:
    reviews = _saved(tdir, "review")
    n = len(reviews) + 1
    before = review_findings.status(tdir)
    if before["next"] == "stop":
        raise TooManyRounds(f"round {n} refused: the topic stopped ({before['why']}); "
                            "see review_findings.py status")
    cap = before["allowed_rounds"]
    if n > cap:
        raise TooManyRounds(f"round {n} is past {cap}")
    values = common(repo, cookr_py, today, artifact=artifact, topic=tdir.name, topic_dir=str(tdir),
                    max_rounds=str(cap))
    result: dict = {"round": n}
    if n == 1:
        text = fill("review-full", values)
    else:
        drafts = dict(_saved(tdir, "draft"))
        before = drafts.get(n - 1)
        old = before.read_text(encoding="utf-8").splitlines(keepends=True) if before else []
        new = (tdir / "draft.md").read_text(encoding="utf-8").splitlines(keepends=True)
        diff = tdir / f"diff-{n}.md"
        diff.write_text("".join(difflib.unified_diff(old, new, f"draft-{n - 1}.md", "draft.md")), encoding="utf-8")
        status = review_findings.status(tdir)
        opened = "\n".join(f"- {f['id']}: " + f["text"].replace("\n", "\n  ") for f in status["open"]) or "none"
        if status["extra"] and n == status["lossless"][-1] + 2:
            opened += "\n\n" + EXTRA_ROUND
        last = review_findings.parse(reviews[-1][1].read_text(encoding="utf-8"), n - 1)["lint"]
        rule = "" if last["state"] in ("clean", "fail") else "\n" + LINT_RULE.format(n=n - 1) + "\n"
        text = fill("review-scoped", {**values, "round": str(n), "diff": str(diff), "open": opened,
                                      "lint_rule": rule,
                                      "reviews": ", ".join(str(p) for _, p in reviews)})
        result["diff"] = diff
    path = tdir / "review-prompt.md"
    path.write_text(text, encoding="utf-8")
    result["prompt"] = path
    return result


LOSSLESS_DISPUTE = ("A disputed lossless finding (an `L` id) is recorded in lossless.json in the "
                    "same turn, never left for a review to accept: a `moved` entry with `follows` "
                    "when the sentence left with a rule the routing returned or replaced, a `moved` "
                    "entry with `revised` (its reason naming the claim ids that support the new "
                    "wording) for a research-backed partial change, or a `dropped` entry whose "
                    "reason names the claim ids for a removal.")
LOSSLESS_CITES = ("When carrying a lost sentence into a rule, every word added to the rule must be "
                  "covered by a claim the rule cites (add the claim to its citations, at the strength "
                  "the claims allow); a lost sentence no cited claim can cover is not added "
                  "uncovered: record it in lossless.json in the same turn and give the reason in "
                  "disputes.md.")


class NoFailure(ValueError):
    """A lossless report with nothing failed."""


def record_lossless(tdir: Path, report: dict) -> dict:
    items = [f"Lost sentence, accounted for nowhere: \"{s}\"" for s in report.get("missing", [])]
    for f in report.get("failures", []):
        where = f" (moved to {f['to']})" if f.get("to") else (
            f" (obsolete: {f['obsolete']})" if f.get("obsolete") else "")
        head = f"\"{f['sentence']}\"{where}: " if f.get("sentence") else ""
        items.append(f"Lossless failure: {head}{f.get('reason', 'failed')}")
    if not items:
        raise NoFailure("the report has no missing sentence and no failure")
    n = len(_saved(tdir, "review"))
    text = (f"# Lossless failure after round {n}\n\n`cookr roles lossless` failed hard in stage 5.\n\n"
            "## Findings\n\n" + "\n".join(f"- {i}" for i in items) + "\n")
    path = tdir / f"lossless-{n}.md"
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return {"round": n, "new": False, "findings": len(items)}
    path.write_text(text, encoding="utf-8")
    parsed = review_findings.parse(text, n, prefix="L")
    brief_path = tdir / "write-brief.md"
    brief = brief_path.read_text(encoding="utf-8") if brief_path.exists() else ""
    head = f"## Lossless failure after round {n}"
    if head in brief:
        brief = brief[: brief.index(head)].rstrip("\n")
    out = [head, "", "Nothing the topic held may be lost. Restore each sentence below in the draft, "
           "or, for each not restored, change its lossless.json entry in this same turn and give the "
           "reason in disputes.md; the next review rules on each.", "", LOSSLESS_DISPUTE, "",
           LOSSLESS_CITES, ""]
    out += [f"- {f['id']}: {f['text']}" for f in parsed["findings"]]
    brief_path.write_text(brief.rstrip("\n") + "\n\n" + "\n".join(out) + "\n", encoding="utf-8")
    return {"round": n, "new": True, "findings": len(items), "file": str(path)}


class LostInDraft(RuntimeError):
    """The draft lost base sentences no entry accounts for: back to the author."""


DRAFT_LOST = ("Each sentence below was in the topic at the base and is in the draft nowhere, and "
              "lossless.json accounts for none of them. Account for every one before the draft goes "
              "to review: carry it into a rule or part, or record it in lossless.json in this same "
              "turn (a `moved` entry, with `follows` when it left with a rule the routing returned "
              "or replaced, or with `revised` naming the claim ids for a research-backed partial "
              "change; a `follows` entry; or, for a deliberate drop, a `dropped` entry whose reason "
              "names its evidence), with the reason in disputes.md.")
DRAFT_FAILED = ("Each lossless.json entry below fails before any review. Fix the draft so its targets "
                "carry the sentence, or change the entry in this same turn (another `to`, `follows` "
                "for a rule the routing returned or replaced, `revised` naming the claim ids for a "
                "research-backed partial change, or `dropped` naming the claim ids for a removal), "
                "with the reason in disputes.md.")
DRAFT_CITES = ("When carrying a lost sentence into a rule, every word added to the rule must be "
               "covered by a claim the rule cites (add the claim to its citations, at the strength "
               "the claims allow); a lost sentence no cited claim can cover is never added uncovered: "
               "it is a `revised` entry naming the claims that support the new wording, or a "
               "`dropped` entry whose reason names the claims that refute it or leave it "
               "unsupported.")


class JudgeFirst(RuntimeError):
    """Entries await the lossless judge before review: the orchestrator runs
    it, then the draft check again."""

    def __init__(self, result: dict):
        super().__init__(f"{len(result['judge'])} lossless entr(y/ies) unjudged or stale: run the "
                         "lossless judge on them, then `--draft` and `draft-lossless` again")
        self.result = result


def _awaits_judge(entry: dict) -> bool:
    """An accounted entry of the draft report still waiting for a judged pass
    (none, or a stale one); a verbatim move needs none."""
    return not entry.get("verbatim") and (not entry.get("judged") or bool(entry.get("stale")))


def _failed_line(f: dict) -> str:
    where = (f" (moved to {f['to']})" if f.get("to") else f" (follows {f['follows']})" if f.get("follows")
             else f" (obsolete: {f['obsolete']})" if f.get("obsolete")
             else f" (dropped: {f['dropped']})" if f.get("dropped") else "")
    return f"- \"{f.get('sentence', '')}\"{where}: {f.get('reason', 'failed')}"


def _replace_section(brief: str, head: str, section: str | None) -> str:
    """`brief` with its `head` section (to the next `## ` heading or the end)
    replaced by `section`, or with `section` appended when it has none; a
    `section` of None removes the `head` section (nothing when it has none)."""
    lines = brief.splitlines(keepends=True)
    start = next((i for i, ln in enumerate(lines) if ln.rstrip("\n") == head), None)
    if start is None:
        return brief if section is None else brief.rstrip("\n") + "\n\n" + section
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    rest = "".join(lines[end:])
    if section is None:
        kept = "".join(lines[:start]) + rest
        return kept.rstrip("\n") + "\n" if kept.strip() else ""
    return "".join(lines[:start]) + section + ("\n" + rest if rest else "")


def draft_lossless(tdir: Path, report: dict) -> dict:
    """Stage 3's check before review, on a `cookr roles lossless --draft`
    report (N the next review round):
    - its `missing` sentences go into the brief under `## Lost sentences in
      the draft before round <N>`, and its failed entries (not those only
      awaiting a judge) under `## Lossless entries failed before round <N>`,
      each in place of that section's earlier copy: raises LostInDraft; a
      section the report has nothing for is removed from the brief, since
      what it listed is resolved;
    - else the entries awaiting a judged pass (`_awaits_judge`, and failures
      marked `unjudged`): raises JudgeFirst, nothing written;
    - else returns {"round", "missing": 0}."""
    missing = report.get("missing") if isinstance(report, dict) else None
    if not isinstance(missing, list) or not all(isinstance(s, str) for s in missing):
        raise Unreadable("the report is not `cookr roles lossless` JSON output: it has no `missing` list")
    n = len(_saved(tdir, "review")) + 1
    failures = [f for f in report.get("failures") or [] if isinstance(f, dict)]
    failed = [f for f in failures if not f.get("unjudged")]
    brief_path = tdir / "write-brief.md"
    brief = brief_path.read_text(encoding="utf-8") if brief_path.exists() else ""
    updated = brief
    lost_head = f"## Lost sentences in the draft before round {n}"
    failed_head = f"## Lossless entries failed before round {n}"
    # A section this report has nothing for is resolved: an earlier copy goes.
    updated = _replace_section(updated, lost_head, "\n".join(
        [lost_head, "", DRAFT_LOST, "", DRAFT_CITES, ""] + [f"- \"{s}\"" for s in missing]) + "\n"
        if missing else None)
    updated = _replace_section(updated, failed_head, "\n".join(
        [failed_head, "", DRAFT_FAILED, "", DRAFT_CITES, ""] + [_failed_line(f) for f in failed]) + "\n"
        if failed else None)
    heads = [h for h, items in ((lost_head, missing), (failed_head, failed)) if items]
    if updated != brief:
        brief_path.write_text(updated, encoding="utf-8")
    if heads:
        raise LostInDraft(f"{len(missing)} base sentence(s) lost in the draft, none accounted for, and "
                          f"{len(failed)} lossless entr(y/ies) failed: listed in {brief_path} under "
                          + " and ".join(f"`{h[3:]}`" for h in heads)
                          + "; back to the author (stage 3 step 4)")
    judge = [f for f in failures if f.get("unjudged")]
    for kind in ("moved", "obsolete", "follows", "dropped"):
        judge += [{**e, "kind": kind} for e in report.get(kind) or [] if isinstance(e, dict) and _awaits_judge(e)]
    if judge:
        raise JudgeFirst({"round": n, "judge": judge})
    return {"round": n, "missing": 0}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    def paths(p, topic=True):
        if topic:
            p.add_argument("topic_dir", type=Path)
        p.add_argument("--repo", required=True)
        p.add_argument("--cookr-py", default=os.environ.get("COOKR_PY"), required="COOKR_PY" not in os.environ)
        p.add_argument("--cookr", help="the installed cookr command (default: $COOKR_CMD, else `cookr` on PATH)")
        p.add_argument("--today")

    p = sub.add_parser("prompt")
    p.add_argument("name", choices=PROMPTS)
    paths(p, topic=False)
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    p = sub.add_parser("write")
    paths(p)
    p.add_argument("--artifact", required=True)
    p.add_argument("--kind", default="existing")
    p.add_argument("--restart", action="store_true",
                   help="move the earlier rounds into run-<k>/ and start again at round 1")
    p = sub.add_parser("append")
    p.add_argument("topic_dir", type=Path)
    p = sub.add_parser("review")
    paths(p)
    p.add_argument("--artifact", required=True)
    p = sub.add_parser("lossless")
    p.add_argument("topic_dir", type=Path)
    p.add_argument("--report", type=Path, required=True)
    p = sub.add_parser("draft-lossless")
    p.add_argument("topic_dir", type=Path)
    p.add_argument("--report", type=Path, required=True)
    args = ap.parse_args(argv)
    # A `~` that reached here unexpanded (quoted, or an env value set in
    # quotes) is the user's home, so every path argument is expanded first.
    for name in ("topic_dir", "report"):
        if getattr(args, name, None) is not None:
            setattr(args, name, Path(os.path.expanduser(getattr(args, name))))
    if getattr(args, "repo", None):
        # The prompts carry these to a subagent that may run from anywhere: a
        # relative path, relative to this cwd, is written out absolute
        # (abspath, not resolve, so a venv's python symlink is kept). A bare
        # command name such as `python3` is left for PATH.
        args.repo = os.path.abspath(os.path.expanduser(args.repo))
        args.cookr_py = os.path.expanduser(args.cookr_py)
        if os.sep in args.cookr_py:
            args.cookr_py = os.path.abspath(args.cookr_py)
        cookr_command.use(args.cookr)
        if cookr_command.find() is None:      # before `write --restart` moves anything
            print(f"error: {cookr_command.MISSING}", file=sys.stderr)
            return 2
    try:
        if args.cmd == "prompt":
            extra = dict(kv.split("=", 1) for kv in args.set)
            print(fill(args.name, common(args.repo, args.cookr_py, args.today, **extra)), end="")
            return 0
        if args.cmd == "write":
            print(write(args.topic_dir.resolve(), args.repo, args.cookr_py, args.artifact, args.kind, args.today,
                        restart_run=args.restart))
            return 0
        if args.cmd == "append":
            print(json.dumps(append(args.topic_dir.resolve())))
            return 0
        if args.cmd == "lossless":
            report = json.loads(args.report.read_text(encoding="utf-8"))
            print(json.dumps(record_lossless(args.topic_dir.resolve(), report)))
            return 0
        if args.cmd == "draft-lossless":
            try:
                report = json.loads(args.report.read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                raise Unreadable(f"{args.report}: {e}") from e
            print(json.dumps(draft_lossless(args.topic_dir.resolve(), report)))
            return 0
        result = review(args.topic_dir.resolve(), args.repo, args.cookr_py, args.artifact, args.today)
        print(json.dumps({k: str(v) for k, v in result.items()}))
        return 0
    except Unfilled as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    except NoFailure as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    except LostInDraft as e:
        print(f"lost: {e}", file=sys.stderr)
        return 1
    except JudgeFirst as e:
        print(json.dumps(e.result))
        print(f"judge: {e}", file=sys.stderr)
        return 6
    except TooManyRounds as e:
        print(f"error: {e}", file=sys.stderr)
        return 3
    except AlreadyWritten as e:
        print(f"error: {e}", file=sys.stderr)
        return 4
    except Unreadable as e:
        print(f"error: {' '.join(str(e).split())}", file=sys.stderr)
        return 5


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too
    from repo_path import run_main      # gapfix13 (G263, G271)
    run_main(main)

#!/usr/bin/env python3
"""The team stage 1 measures an area against, and the two commands that measure it (1.4.45; rules-decide 7.2).

Stage 1 measures what an area lacks against a team's specialities: the
`reference` command writes each speciality's own text into A/reference and
prints its rows (A/reference.json), and the `map` command gives
`<workspace>/speciality-map.json`. Prints one JSON object naming the team and
both commands as argv lists, or exits 2 with one plain message. No team is
ever guessed.

- `--team DIR --pool DIR [--pipeline DIR]`: the named team (an author's
  cookbook names its own). Its commands are the engine's `teamtools demand
  reference` and `teamtools demand map`, run from the pipeline checkout
  `--pipeline`, else `$MYAGENTICTEAMS_PIPELINE_CHECKOUT` (neither: exit 2
  naming both). Prints `{"team", "pool", "kind": "team", "pipeline", "gaps",
  "reference", "map"}`; `map` writes the file itself (`--out`). `gaps` is
  `<team>/cookbook-gaps.md` when the team carries one (else null), and the
  reference command then passes it as `--gaps`, so each ungrounded speciality
  an entry requests is measured too.
- neither flag: the devteam, as before: the agenticdevteam checkout two
  folders above `<repo>` (where the cookbook sits as its submodule) or
  `--devteam`, whose `speciality_reference.py` must write the reference
  format stage 1 measures (1.4.46: an older one would count copied review
  text as the speciality's own; exit 2 saying to pull it). Prints
  `{"team": "devteam", "kind": "devteam", "devteam", "pool": null, "gaps":
  null, "reference", "map"}`: `<devteam>/speciality_reference.py`, and
  `<devteam>/speciality_map.py --json`, which prints its rows (the shared
  workspace's speciality-map.json is kept by the roles plan).
- neither flag and no devteam checkout: exit 2 with one message, which says
  an author's cookbook names its team with `--team <team dir> --pool <pool>`.

With `--area AREA`, `reference` is step 1.1's whole command: `--area AREA
--worklist <workspace>/worklist.json --workspace <workspace> --out
<workspace>/areas/<AREA>/reference`; without it, the command up to the
selection. Every command runs under this python (`$COOKR_PY`). Stdlib only.

    $COOKR_PY team_checkout.py --repo <repo> [--area <area>] [--workspace <workspace>]
        [--team <team dir> --pool <pool> [--pipeline <pipeline checkout>] | --devteam <checkout>]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))      # run with -I too

from reference_format import REFERENCE_FORMAT, is_current, writer_format  # noqa: E402
from repo_path import cookbook_repo, run_main  # noqa: E402

SCRIPT = "speciality_reference.py"
MAP_SCRIPT = "speciality_map.py"
PIPELINE_ENV = "MYAGENTICTEAMS_PIPELINE_CHECKOUT"
GAPS = "cookbook-gaps.md"
DEMAND = Path("teamtools") / "src" / "teamtools" / "demand.py"
NAME_THE_TEAM = "An author's cookbook names its team with --team <team dir> --pool <pool>."


def _abs(p: str | os.PathLike) -> Path:
    return Path(os.path.abspath(os.path.expanduser(p)))


def devteam_checkout(given: str | os.PathLike | None, repo: Path) -> Path:
    """The devteam checkout holding SCRIPT; SystemExit (the plain message) when there is none."""
    where = _abs(given) if given else repo.parent.parent
    if (where / SCRIPT).is_file():
        fmt = writer_format(where / SCRIPT)
        if is_current(fmt):
            return where
        raise SystemExit(
            f"team_checkout.py: {where / SCRIPT} writes reference format {fmt if fmt is not None else 'unknown'}, "
            f"older than the {REFERENCE_FORMAT} stage 1 measures: its references would count a roled skill's copied "
            f"Review focus and review bar as the speciality's own text. Pull the devteam checkout ({where}) and run "
            "this again.")
    how = f"--devteam {given} holds" if given else f"{where} (two folders above the cookbook repo) holds"
    raise SystemExit(
        f"team_checkout.py: stage 1 needs an agenticdevteam checkout: it measures the area against the devteam's "
        f"specialities, whose text that checkout's {SCRIPT} writes, and {how} no {SCRIPT}. Clone agenticdevteam "
        f"and pass --devteam <its checkout> here and to run_gaps.py; stages 2 to 5 need no devteam checkout."
        + ("" if given else f" {NAME_THE_TEAM}"))


def pipeline_checkout(given: str | os.PathLike | None) -> Path:
    """The pipeline checkout `teamtools demand` runs from: `--pipeline`, else $MYAGENTICTEAMS_PIPELINE_CHECKOUT.
    SystemExit naming both when neither is given, or naming the one given when it holds no `teamtools demand`."""
    named = given or os.environ.get(PIPELINE_ENV)
    if not named:
        raise SystemExit(
            f"team_checkout.py: --team needs the pipeline checkout whose teamtools measures it: pass --pipeline "
            f"<pipeline checkout> or set ${PIPELINE_ENV}")
    where = _abs(named)
    if not (where / DEMAND).is_file():
        how = f"--pipeline {given}" if given else f"${PIPELINE_ENV} ({named})"
        raise SystemExit(f"team_checkout.py: {how} holds no {DEMAND.as_posix()}: pass a pipeline checkout with "
                         f"`teamtools demand` as --pipeline <pipeline checkout> or in ${PIPELINE_ENV}")
    return where


def _area_args(area: str | None, workspace: Path) -> list[str]:
    if area is None:
        return []
    return ["--area", area, "--worklist", str(workspace / "worklist.json"), "--workspace", str(workspace),
            "--out", str(workspace / "areas" / area / "reference")]


def team_commands(team: Path, pool: Path, pipeline: Path, workspace: Path, area: str | None = None,
                  python: str = sys.executable) -> dict:
    """The named team's `teamtools demand` commands, as argv lists."""
    # A leading NAME=VALUE word, never `env`: write_on_success.py reads it as the command's environment, and the
    # form documented under it is the python as the first command word (stage-1.md, G17).
    teamtools = [f"PYTHONPATH={pipeline / 'teamtools' / 'src'}", python, "-P", "-m", "teamtools", "demand"]
    which = ["--team", str(team), "--pool", str(pool)]
    gaps = team / GAPS
    return {"team": str(team), "pool": str(pool), "kind": "team", "pipeline": str(pipeline),
            "gaps": str(gaps) if gaps.is_file() else None,
            "reference": [*teamtools, "reference", *which, *(["--gaps", str(gaps)] if gaps.is_file() else []),
                          *_area_args(area, workspace)],
            "map": [*teamtools, "map", *which, "--out", str(workspace / "speciality-map.json")]}


def devteam_commands(devteam: Path, workspace: Path, area: str | None = None, python: str = sys.executable) -> dict:
    """The devteam's own two scripts, as argv lists: the measure as it was before rules-decide 7.2."""
    return {"team": "devteam", "kind": "devteam", "devteam": str(devteam), "pool": None, "gaps": None,
            "reference": [python, str(devteam / SCRIPT), *_area_args(area, workspace)],
            "map": [python, str(devteam / MAP_SCRIPT), "--json"]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--repo", help="the cookbook repo (default: the nearest one at or above here)")
    ap.add_argument("--devteam", help="the agenticdevteam checkout (default: <repo>/../..), when no --team")
    ap.add_argument("--team", help="the team directory to measure against (an author's cookbook names its team)")
    ap.add_argument("--pool", help="the participant pool the team's specialities are read from (with --team)")
    ap.add_argument("--pipeline", help=f"the pipeline checkout teamtools runs from (default: ${PIPELINE_ENV})")
    ap.add_argument("--area", help="the area: the reference command is then step 1.1's whole command")
    ap.add_argument("--workspace", help="default: <repo>/docs/grow-cookbook")
    a = ap.parse_args(argv)
    try:
        repo = cookbook_repo(a.repo, "team_checkout.py")
        ws = _abs(a.workspace) if a.workspace else repo / "docs" / "grow-cookbook"
        if a.team or a.pool:
            if not (a.team and a.pool):
                raise SystemExit("team_checkout.py: --team and --pool go together: the team directory and the "
                                 "participant pool its specialities are read from")
            if a.devteam:
                raise SystemExit("team_checkout.py: --devteam names the devteam; with --team, leave it out")
            team, pool = _abs(a.team), _abs(a.pool)
            for flag, folder in (("--team", team), ("--pool", pool)):
                if not folder.is_dir():
                    raise SystemExit(f"team_checkout.py: {flag} {folder} is no directory")
            out = team_commands(team, pool, pipeline_checkout(a.pipeline), ws, a.area)
        else:
            if a.pipeline:
                raise SystemExit("team_checkout.py: --pipeline goes with --team <team dir> --pool <pool>")
            out = devteam_commands(devteam_checkout(a.devteam, repo), ws, a.area)
    except SystemExit as e:       # a str SystemExit would exit 1: this one is a usage refusal, 2
        print(e, file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    run_main(main)

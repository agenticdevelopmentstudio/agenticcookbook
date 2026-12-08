"""team_checkout.py: the team stage 1 measures against, and its two commands (1.4.45; rules-decide 7.2).

Without a team, stage 1 exits with one plain message.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import team_checkout  # noqa: E402
from reference_format import REFERENCE_FORMAT  # noqa: E402

SCRIPT = Path(__file__).resolve().parent / "team_checkout.py"
AREA = "implementing/data"


def cookbook(tmp_path: Path) -> Path:
    repo = tmp_path / "dt" / "external" / "agenticcookbook"
    (repo / "cookbook" / "guidelines").mkdir(parents=True)
    return repo


def author_cookbook(tmp_path: Path) -> Path:
    """An author's new cookbook: cookbook/cookbook.json, no guidelines yet, no devteam above it."""
    repo = tmp_path / "author" / "myproject"
    (repo / "cookbook").mkdir(parents=True)
    (repo / "cookbook" / "cookbook.json").write_text(json.dumps(
        {"format": 2, "id": "11111111-2222-3333-4444-555555555555", "rdid": "acme",
         "attribution": {"authors": [{"name": "Ada Author"}]}}), encoding="utf-8")
    return repo


def pipeline(tmp_path: Path) -> Path:
    where = tmp_path / "pipeline"
    (where / "teamtools" / "src" / "teamtools").mkdir(parents=True)
    (where / "teamtools" / "src" / "teamtools" / "demand.py").write_text("", encoding="utf-8")
    return where


def run(argv: list[str], env: dict | None = None) -> subprocess.CompletedProcess:
    base = {k: v for k, v in os.environ.items() if k != team_checkout.PIPELINE_ENV}
    return subprocess.run([sys.executable, str(SCRIPT), *argv], capture_output=True, text=True,
                          env={**base, **(env or {})})


def test_the_checkout_two_folders_above_the_repo_is_the_default(tmp_path):
    repo = cookbook(tmp_path)
    (tmp_path / "dt" / "speciality_reference.py").write_text(f"FORMAT = {REFERENCE_FORMAT}\n")
    assert team_checkout.devteam_checkout(None, repo) == tmp_path / "dt"


def test_a_given_checkout_is_used(tmp_path):
    repo = cookbook(tmp_path)
    (tmp_path / "other").mkdir()
    (tmp_path / "other" / "speciality_reference.py").write_text(f"FORMAT = {REFERENCE_FORMAT}\n")
    assert team_checkout.devteam_checkout(str(tmp_path / "other"), repo) == tmp_path / "other"


@pytest.mark.parametrize("isolated", [[], ["-I"]])
@pytest.mark.parametrize("given", [None, "elsewhere"])
def test_no_checkout_exits_2_with_one_plain_message(tmp_path, given, isolated):
    # -I (review f3): isolated mode leaves the script's folder off sys.path; the sibling import still loads
    repo = cookbook(tmp_path)
    argv = [sys.executable, *isolated, str(SCRIPT), "--repo", str(repo)] + (["--devteam", str(tmp_path / given)] if given else [])
    r = subprocess.run(argv, capture_output=True, text=True)
    assert r.returncode == 2 and r.stdout == "", r
    err = r.stderr.strip()
    assert len(err.splitlines()) == 1 and "Traceback" not in err, err
    assert "agenticdevteam checkout" in err and "speciality_reference.py" in err and "--devteam" in err, err
    assert str(tmp_path / given if given else tmp_path / "dt") in err, err
    # rules-decide 7.2: with no flag, the message also says how an author's cookbook names its team
    assert ("--team <team dir> --pool <pool>" in err) == (given is None), err


@pytest.mark.parametrize("text", ["", f"FORMAT = {REFERENCE_FORMAT - 1}\n"])
def test_a_checkout_writing_an_older_format_exits_2_saying_pull_it(tmp_path, capsys, text):
    # 1.4.46 (review f3): an unpulled devteam writes copied review text into
    # its references; stage 1 refuses it rather than measure that as current.
    repo = cookbook(tmp_path)
    (tmp_path / "dt" / "speciality_reference.py").write_text(text)
    assert team_checkout.main(["--repo", str(repo)]) == 2
    err = capsys.readouterr().err
    assert "Pull the devteam checkout" in err and str(REFERENCE_FORMAT) in err, err


def test_devteam_default_unchanged(tmp_path):
    # 7.2.4: the shared cookbook with no flag measures against the devteam exactly as before:
    # its own speciality_reference.py with step 1.1's arguments, and speciality_map.py --json.
    repo = cookbook(tmp_path)
    dt = tmp_path / "dt"
    (dt / "speciality_reference.py").write_text(f"FORMAT = {REFERENCE_FORMAT}\n")
    ws = repo / "docs" / "grow-cookbook"
    r = run(["--repo", str(repo), "--area", AREA])
    assert r.returncode == 0, r.stderr
    out = json.loads(r.stdout)
    assert out["team"] == "devteam" and out["kind"] == "devteam" and out["devteam"] == str(dt)
    assert out["pool"] is None and out["gaps"] is None
    assert out["reference"][1:] == [str(dt / "speciality_reference.py"), "--area", AREA,
                                    "--worklist", str(ws / "worklist.json"), "--workspace", str(ws),
                                    "--out", str(ws / "areas" / AREA / "reference")]
    assert out["map"][1:] == [str(dt / "speciality_map.py"), "--json"]
    # without --area, the reference command stops at the selection
    out = json.loads(run(["--repo", str(repo)]).stdout)
    assert out["reference"][1:] == [str(dt / "speciality_reference.py")]


def test_named_team_commands(tmp_path):
    # 7.2.1: an author's cookbook names its team; its commands are teamtools demand's, run from the pipeline.
    repo = author_cookbook(tmp_path)
    team, pool, pipe = tmp_path / "myteam", tmp_path / "pool", pipeline(tmp_path)
    team.mkdir()
    pool.mkdir()
    ws = repo / "docs" / "grow-cookbook"
    # A NAME=VALUE word, then the python: no `env`, the form write_on_success.py documents (G17)
    teamtools = [f"PYTHONPATH={pipe / 'teamtools' / 'src'}"]
    tail = ["-P", "-m", "teamtools", "demand"]

    r = run(["--repo", str(repo), "--team", str(team), "--pool", str(pool), "--pipeline", str(pipe), "--area", AREA])
    assert r.returncode == 0, r.stderr
    out = json.loads(r.stdout)
    assert {k: out[k] for k in ("team", "pool", "kind", "pipeline", "gaps")} == {
        "team": str(team), "pool": str(pool), "kind": "team", "pipeline": str(pipe), "gaps": None}
    assert "env" not in out["reference"] and "env" not in out["map"]
    assert out["reference"][:1] == teamtools and out["reference"][2:6] == tail
    assert out["reference"][6:] == ["reference", "--team", str(team), "--pool", str(pool), "--area", AREA,
                                    "--worklist", str(ws / "worklist.json"), "--workspace", str(ws),
                                    "--out", str(ws / "areas" / AREA / "reference")]
    assert out["map"][:1] == teamtools and out["map"][2:6] == tail
    assert out["map"][6:] == ["map", "--team", str(team), "--pool", str(pool),
                              "--out", str(ws / "speciality-map.json")]

    # 7.2.11: a team carrying cookbook-gaps.md passes it to the reference command
    (team / "cookbook-gaps.md").write_text("- rough-spots: Where a design is rough\n", encoding="utf-8")
    out = json.loads(run(["--repo", str(repo), "--team", str(team), "--pool", str(pool),
                          "--pipeline", str(pipe)]).stdout)
    assert out["gaps"] == str(team / "cookbook-gaps.md")
    assert out["reference"][6:] == ["reference", "--team", str(team), "--pool", str(pool),
                                    "--gaps", str(team / "cookbook-gaps.md")]

    # the pipeline may come from $MYAGENTICTEAMS_PIPELINE_CHECKOUT
    r = run(["--repo", str(repo), "--team", str(team), "--pool", str(pool)],
            env={team_checkout.PIPELINE_ENV: str(pipe)})
    assert r.returncode == 0 and json.loads(r.stdout)["pipeline"] == str(pipe), r.stderr

    # neither: exit 2 naming both
    r = run(["--repo", str(repo), "--team", str(team), "--pool", str(pool)])
    assert r.returncode == 2 and r.stdout == "", r
    assert "--pipeline" in r.stderr and f"${team_checkout.PIPELINE_ENV}" in r.stderr, r.stderr

    # --team without --pool is refused
    r = run(["--repo", str(repo), "--team", str(team), "--pipeline", str(pipe)])
    assert r.returncode == 2 and "--pool" in r.stderr, r.stderr


def test_no_team_message(tmp_path):
    # An author's cookbook with no flag and no devteam above it: one message naming --team and --pool.
    repo = author_cookbook(tmp_path)
    r = run(["--repo", str(repo)])
    assert r.returncode == 2 and r.stdout == "", r
    err = r.stderr.strip()
    assert len(err.splitlines()) == 1 and "Traceback" not in err, err
    assert "An author's cookbook names its team with --team <team dir> --pool <pool>" in err, err

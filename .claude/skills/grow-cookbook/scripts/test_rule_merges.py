"""rule_merges.py: merged rules keep the lower strength.

    python3 -m pytest .claude/skills/grow-cookbook/scripts -q
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import rule_merges  # noqa: E402

ART = "guidelines/x/t"


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
                   cwd=repo, check=True, capture_output=True)


def rules_md(rules: dict[str, str], header: bool = False) -> str:
    body = "".join(f"- **{n}**: {t}\n" for n, t in rules.items())
    return ("## Rules\n\n" if header else "") + body


def run(tmp: Path, capsys, base: dict, draft: dict, renames: dict | None):
    git(tmp, "init", "-q")
    (tmp / ART).mkdir(parents=True, exist_ok=True)
    (tmp / ART / "rules.md").write_text(rules_md(base), encoding="utf-8")
    git(tmp, "add", ".")
    git(tmp, "commit", "-q", "-m", "base")
    (tmp / "draft.md").write_text("# T\n\n" + rules_md(draft, header=True), encoding="utf-8")
    argv = [str(tmp), ART, "--base", "HEAD", "--draft", str(tmp / "draft.md")]
    if renames is not None:
        (tmp / "renames.json").write_text(json.dumps(renames), encoding="utf-8")
        argv += ["--renames", str(tmp / "renames.json")]
    code = rule_merges.main(argv)
    return code, json.loads(capsys.readouterr().out)


BASE = {"a": "Teams MUST do a.", "b": "Teams SHOULD do b."}


def test_merge_kept_at_the_lower_strength_is_clean(tmp_path, capsys):
    code, out = run(tmp_path, capsys, BASE, {"ab": "Teams SHOULD do a and b."}, {"a": "ab", "b": "ab"})
    assert code == 0 and out["problems"] == []
    assert out["merges"] == [{"survivor": "ab", "from": ["a", "b"],
                              "strength": "SHOULD", "lowest": "SHOULD"}]


def test_merge_kept_at_the_higher_strength_is_a_problem(tmp_path, capsys):
    code, out = run(tmp_path, capsys, BASE, {"ab": "Teams MUST do a and b."}, {"a": "ab", "b": "ab"})
    assert code == 1
    assert out["problems"] == [{"kind": "merged-above-lower-strength", "survivor": "ab",
                                "from": ["a", "b"], "strength": "MUST", "lowest": "SHOULD"}]


def test_rename_to_a_rule_the_draft_lacks_is_a_problem(tmp_path, capsys):
    code, out = run(tmp_path, capsys, BASE, {"a": "Teams MUST do a.", "b": "Teams SHOULD do b."},
                    {"b": "gone"})
    assert code == 1
    assert out["problems"] == [{"kind": "merge-target-missing", "old": "b", "survivor": "gone"}]


def test_no_renames_and_kept_names_is_no_merge(tmp_path, capsys):
    code, out = run(tmp_path, capsys, BASE, dict(BASE), None)
    assert code == 0 and out == {"merges": [], "problems": []}


def test_merge_by_keeping_a_name_checks_strength(tmp_path, capsys):
    base = {"a": "Teams MUST do a.", "b": "Teams MAY do b."}
    code, out = run(tmp_path, capsys, base, {"a": "Teams MUST do a and b."}, {"b": "a"})
    assert code == 1
    assert out["merges"] == [{"survivor": "a", "from": ["a", "b"],
                              "strength": "MUST", "lowest": "MAY"}]
    assert out["problems"][0]["kind"] == "merged-above-lower-strength"


def test_a_merge_recorded_only_as_aliases_is_checked(tmp_path, capsys):
    (tmp_path / ART).mkdir(parents=True)
    (tmp_path / ART / "artifact.json").write_text(
        json.dumps({"format": 2, "rule_aliases": {"a": "ab", "b": "ab"}}), encoding="utf-8")
    code, out = run(tmp_path, capsys, BASE, {"ab": "Teams MUST do a and b."}, None)
    assert code == 1
    assert out["merges"] == [{"survivor": "ab", "from": ["a", "b"], "strength": "MUST", "lowest": "SHOULD"}]


def test_strength_levels():
    s = rule_merges.strength
    assert s("It MUST NOT x") == 3
    assert s("It SHALL x") == 3
    assert s("It is NOT RECOMMENDED to x") == 2
    assert s("It SHOULD x") == 2
    assert s("It is OPTIONAL") == 1
    assert s("It MAY x") == 1
    assert s("it must x, may y") == 0
    assert s("It MAY x but MUST y") == 3

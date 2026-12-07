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


MANIFEST = {"format": 2, "parts": [{"part": "intro"}, {"part": "rules", "heading": "Rules", "role": "rules"}]}


def run(tmp: Path, capsys, base: dict, draft: dict, renames: dict | None,
        aliases: dict | None = None):
    git(tmp, "init", "-q")
    (tmp / ART).mkdir(parents=True, exist_ok=True)
    (tmp / ART / "artifact.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
    (tmp / ART / "rules.md").write_text(rules_md(base), encoding="utf-8")
    git(tmp, "add", ".")
    git(tmp, "commit", "-q", "-m", "base")
    if aliases is not None:              # recorded after the base, as `cookr roles rename` does
        (tmp / ART / "artifact.json").write_text(json.dumps({**MANIFEST, "rule_aliases": aliases}),
                                                 encoding="utf-8")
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
    code, out = run(tmp_path, capsys, BASE, {"ab": "Teams MUST do a and b."}, None,
                    aliases={"a": "ab", "b": "ab"})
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


# --- f2: the base is read from the artifact's parts, and a new topic has none ---

def _commit_draft(tmp: Path, draft: dict, renames: dict) -> list[str]:
    git(tmp, "add", ".")
    git(tmp, "commit", "-q", "-m", "base")
    (tmp / "draft.md").write_text("# T\n\n" + rules_md(draft, header=True), encoding="utf-8")
    (tmp / "renames.json").write_text(json.dumps(renames), encoding="utf-8")
    return [str(tmp), ART, "--base", "HEAD", "--draft", str(tmp / "draft.md"),
            "--renames", str(tmp / "renames.json")]


def test_a_new_topic_has_no_base_rules_and_no_merge(tmp_path, capsys):
    git(tmp_path, "init", "-q")
    (tmp_path / "elsewhere.md").write_text("x\n", encoding="utf-8")
    argv = _commit_draft(tmp_path, {"a": "Teams MUST do a."}, {})
    assert rule_merges.main(argv) == 0
    assert json.loads(capsys.readouterr().out) == {"merges": [], "problems": []}


def test_rules_in_differently_named_parts_are_the_base(tmp_path, capsys):
    git(tmp_path, "init", "-q")
    (tmp_path / ART).mkdir(parents=True)
    (tmp_path / ART / "artifact.json").write_text(json.dumps(
        {"format": 2, "parts": [{"part": "intro"}, {"part": "do-a", "heading": "Do a"},
                                {"part": "do-b", "heading": "Do b"}]}), encoding="utf-8")
    (tmp_path / ART / "do-a.md").write_text("- **a**: Teams MUST do a.\n", encoding="utf-8")
    (tmp_path / ART / "do-b.md").write_text("- **b**: Teams SHOULD do b.\n", encoding="utf-8")
    argv = _commit_draft(tmp_path, {"ab": "Teams MUST do a and b."}, {"a": "ab", "b": "ab"})
    assert rule_merges.main(argv) == 1
    out = json.loads(capsys.readouterr().out)
    assert out["problems"] == [{"kind": "merged-above-lower-strength", "survivor": "ab",
                                "from": ["a", "b"], "strength": "MUST", "lowest": "SHOULD"}]


def test_only_the_rules_parts_are_read_when_a_part_has_that_role(tmp_path, capsys):
    git(tmp_path, "init", "-q")
    (tmp_path / ART).mkdir(parents=True)
    (tmp_path / ART / "artifact.json").write_text(json.dumps(
        {"format": 2, "parts": [{"part": "examples", "role": "examples"},
                                {"part": "rules", "role": "rules"}]}), encoding="utf-8")
    (tmp_path / ART / "examples.md").write_text("- **b**: Teams MAY do b.\n", encoding="utf-8")
    (tmp_path / ART / "rules.md").write_text("- **a**: Teams MUST do a.\n", encoding="utf-8")
    argv = _commit_draft(tmp_path, {"a": "Teams MUST do a and b."}, {"b": "a"})
    assert rule_merges.main(argv) == 0
    assert json.loads(capsys.readouterr().out)["merges"] == []


def test_a_base_that_is_no_commit_is_a_json_problem(tmp_path, capsys):
    git(tmp_path, "init", "-q")
    (tmp_path / "elsewhere.md").write_text("x\n", encoding="utf-8")
    argv = _commit_draft(tmp_path, {"a": "Teams MUST do a."}, {})
    argv[argv.index("HEAD")] = "no-such-rev"
    assert rule_merges.main(argv) == 1
    [problem] = json.loads(capsys.readouterr().out)["problems"]
    assert problem["kind"] == "base-unreadable" and "no-such-rev" in problem["detail"]


# --- f7: a legacy topic's unnamed rules are named by research ---

def _legacy(tmp: Path, quotes: dict[str, str], verdicts: dict[str, str] | None = None) -> None:
    git(tmp, "init", "-q")
    (tmp / ART).mkdir(parents=True)
    (tmp / ART / "artifact.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
    (tmp / ART / "rules.md").write_text("".join(f"- {q}\n" for q in quotes.values()), encoding="utf-8")
    (tmp / ART / "research").mkdir()
    (tmp / ART / "research" / "research.json").write_text(json.dumps({
        "claims": [{"id": f"{n}-prior", "source_type": "prior cookbook text", "claim": q, "quote": q}
                   for n, q in quotes.items()],
        "verdicts": [{"rule": n, "verdict": (verdicts or {}).get(n, "supported"), "claims": [f"{n}-prior"]}
                     for n in quotes]}),
        encoding="utf-8")


LEGACY = {"a": "Logs SHOULD be structured.", "b": "Logs MUST include a request id."}


def test_a_merge_of_unnamed_legacy_rules_is_checked(tmp_path, capsys):
    _legacy(tmp_path, LEGACY)
    argv = _commit_draft(tmp_path, {"logs": "Logs MUST be structured and carry an id."},
                         {"a": "logs", "b": "logs"})
    assert rule_merges.main(argv) == 1
    assert json.loads(capsys.readouterr().out)["problems"] == [
        {"kind": "merged-above-lower-strength", "survivor": "logs", "from": ["a", "b"],
         "strength": "MUST", "lowest": "SHOULD"}]


def test_a_merge_of_unnamed_legacy_rules_at_the_lower_strength_is_clean(tmp_path, capsys):
    _legacy(tmp_path, LEGACY)
    argv = _commit_draft(tmp_path, {"logs": "Logs SHOULD be structured and carry an id."},
                         {"a": "logs", "b": "logs"})
    assert rule_merges.main(argv) == 0
    assert json.loads(capsys.readouterr().out)["merges"][0]["from"] == ["a", "b"]


def test_a_contradicted_rule_sets_no_floor_for_its_survivor(tmp_path, capsys):
    # 1.7.1: the contradicted rule's prior SHOULD is old text, not evidence (rule 3 replaces it
    # at the strength its claims support); the live MUST it merges into keeps the floor.
    _legacy(tmp_path, LEGACY, {"a": "contradicted"})
    argv = _commit_draft(tmp_path, {"b": "Logs MUST be structured and carry an id."}, {"a": "b"})
    assert rule_merges.main(argv) == 0
    assert json.loads(capsys.readouterr().out) == {"merges": [
        {"survivor": "b", "from": ["a", "b"], "strength": "MUST", "lowest": "MUST", "replaced": ["a"]}],
        "problems": []}


def test_the_live_rules_still_floor_a_merge_with_a_contradicted_one(tmp_path, capsys):
    _legacy(tmp_path, {"a": "Logs MUST be structured.", "b": "Logs MAY carry an id.",
                       "c": "Logs SHOULD be JSON."}, {"c": "contradicted"})
    argv = _commit_draft(tmp_path, {"logs": "Logs MUST be structured, JSON, with an id."},
                         {"a": "logs", "b": "logs", "c": "logs"})
    assert rule_merges.main(argv) == 1
    assert json.loads(capsys.readouterr().out)["problems"] == [
        {"kind": "merged-above-lower-strength", "survivor": "logs", "from": ["a", "b", "c"],
         "strength": "MUST", "lowest": "MAY", "replaced": ["c"]}]


def test_a_merge_of_only_contradicted_rules_has_no_floor(tmp_path, capsys):
    _legacy(tmp_path, LEGACY, {"a": "contradicted", "b": "contradicted"})
    argv = _commit_draft(tmp_path, {"logs": "Logs MUST be structured and carry an id."},
                         {"a": "logs", "b": "logs"})
    assert rule_merges.main(argv) == 0
    assert json.loads(capsys.readouterr().out)["merges"] == [
        {"survivor": "logs", "from": ["a", "b"], "strength": "MUST", "lowest": None,
         "replaced": ["a", "b"]}]


def test_a_rule_named_in_a_part_wins_over_its_research_quote(tmp_path):
    _legacy(tmp_path, {"a": "Teams MAY do a.", "b": "Teams MUST do b."})
    (tmp_path / ART / "rules.md").write_text("- **a**: Teams MUST do a.\n", encoding="utf-8")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-q", "-m", "base")
    assert rule_merges.base_rules(tmp_path, ART, "HEAD") == {"a": "Teams MUST do a.", "b": "Teams MUST do b."}


def test_a_new_topic_with_research_still_has_no_base_rules(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "elsewhere.md").write_text("x\n", encoding="utf-8")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-q", "-m", "base")
    (tmp_path / ART / "research").mkdir(parents=True)
    (tmp_path / ART / "research" / "research.json").write_text(json.dumps({
        "claims": [{"id": "a-prior", "source_type": "prior cookbook text", "quote": "Teams MAY do a."}],
        "verdicts": [{"rule": "a", "verdict": "contradicted", "claims": ["a-prior"]}]}), encoding="utf-8")
    assert rule_merges.base_rules(tmp_path, ART, "HEAD") == {}


# --- f10: a malformed renames file is a JSON problem ---

def test_a_renames_file_that_is_a_list_is_a_json_problem(tmp_path, capsys):
    code, out = run(tmp_path, capsys, BASE, {"ab": "Teams SHOULD do a and b."}, ["a", "ab"])
    assert code == 1 and out["merges"] == []
    assert [p["kind"] for p in out["problems"]] == ["renames-malformed"]

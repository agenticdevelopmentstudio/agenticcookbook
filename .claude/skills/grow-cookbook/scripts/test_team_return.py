"""team_return.py: the area's team-return file lists the prior rules research routed to the team.

    python3 -m pytest .claude/skills/grow-cookbook/scripts -q
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import team_return  # noqa: E402

AREA = "planning/project-management"


def prior(rule: str, quote: str) -> dict:
    return {"id": f"{rule}-prior", "source_type": "prior cookbook text", "quote": quote,
            "citations": [{"url": f"git:abc123:guidelines/{AREA}/x/rules.md"}]}


def topic(repo: Path, name: str, rules: dict[str, str], claims: list[dict], verdicts: list[dict],
          aliases: dict[str, str] | None = None) -> str:
    survivor = f"guidelines/{AREA}/{name}"
    folder = repo / "cookbook" / survivor
    (folder / "research").mkdir(parents=True)
    manifest = {"format": 2, "parts": [{"part": "intro"}, {"part": "rules", "heading": "Rules", "role": "rules"}]}
    if aliases:
        manifest["rule_aliases"] = aliases
    (folder / "artifact.json").write_text(json.dumps(manifest), encoding="utf-8")
    (folder / "rules.md").write_text("".join(f"- **{n}**: {t}\n" for n, t in rules.items()), encoding="utf-8")
    (folder / "research" / "research.json").write_text(json.dumps({"claims": claims, "verdicts": verdicts}),
                                                       encoding="utf-8")
    return survivor


PASS = "## Findings\n\n- none\n\n## Lint\n\nlint: clean\n\nverdict: pass\n"


def reviewed(area_dir: Path, name: str) -> Path:
    """A topic folder whose review passed: the topic is at stage 5."""
    tdir = area_dir / "topics" / name
    tdir.mkdir(parents=True, exist_ok=True)
    (tdir / "review-1.md").write_text(PASS, encoding="utf-8")
    return tdir


def area(tmp: Path) -> tuple[Path, Path]:
    """A repo with two topics in one area; returns (repo, area-dir)."""
    repo = tmp / "repo"
    (repo / "cookbook" / "guidelines").mkdir(parents=True)
    records = topic(
        repo, "decision-records",
        {"records-are-dated": "A record SHOULD carry its date. (claim: s1)"},
        [prior("records-live-in-sites", "Decision records MUST live under\n`sites/<name>/decisions/`."),
         prior("records-are-dated", "Records MUST be dated."),
         {"id": "s1", "source_type": "standard", "quote": "Date each record."}],
        [{"rule": "records-live-in-sites", "verdict": "unsupported", "claims": ["records-live-in-sites-prior"]},
         {"rule": "records-are-dated", "verdict": "unsupported", "claims": ["records-are-dated-prior"]}])
    cadence = topic(
        repo, "review-cadence",
        {"check-in-at-the-team-cadence": "A reviewer SHOULD check in at the team's `review-cadence`. (claim: s2)",
         "name-the-reviewer": "A run SHOULD name its reviewer. (claim: s3)"},
        [prior("review-every-25-steps", "A reviewer MUST check in every 25 browser steps."),
         prior("old-reviewer-name", "A run MUST name who reviews it."),
         {"id": "s2", "source_type": "standard", "quote": "Review at a set cadence."},
         {"id": "s3", "source_type": "standard", "quote": "Name the reviewer."}],
        [{"rule": "review-every-25-steps", "verdict": "slot", "slot": "review-cadence",
          "claims": ["review-every-25-steps-prior", "s2"]},
         {"rule": "old-reviewer-name", "verdict": "unsupported", "claims": ["old-reviewer-name-prior"]}],
        aliases={"old-reviewer-name": "name-the-reviewer"})
    ws = tmp / "ws"
    (ws / "areas" / AREA).mkdir(parents=True)
    for name in ("review-cadence", "decision-records"):
        reviewed(ws / "areas" / AREA, name)
    (ws / "worklist.json").write_text(json.dumps({"batches": [
        {"name": "other/area", "topics": []},
        {"name": AREA, "topics": [{"topic": "review-cadence", "survivor": cadence},
                                  {"topic": "decision-records", "survivor": records}]}]}), encoding="utf-8")
    return repo, ws / "areas" / AREA


def run(capsys, repo: Path, area_dir: Path, *flags: str) -> tuple[int, dict]:
    code = team_return.main([str(area_dir), "--repo", str(repo), *flags])
    return code, json.loads(capsys.readouterr().out)


def test_json_lists_what_left_and_slot_priors_sorted(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    code, out = run(capsys, repo, area_dir, "--json")
    assert code == 0
    assert out == {"area": AREA, "topics": [
        {"topic": "decision-records", "artifact": f"guidelines/{AREA}/decision-records", "returned": [
            {"rule": "records-live-in-sites", "kind": "unsupported",
             "text": "Decision records MUST live under `sites/<name>/decisions/`.",
             "from": f"git:abc123:guidelines/{AREA}/x/rules.md"}]},
        {"topic": "review-cadence", "artifact": f"guidelines/{AREA}/review-cadence", "returned": [
            {"rule": "review-every-25-steps", "kind": "slot", "slot": "review-cadence",
             "text": "A reviewer MUST check in every 25 browser steps.",
             "from": f"git:abc123:guidelines/{AREA}/x/rules.md"}]}]}


def test_an_unsupported_rule_still_in_its_folder_is_not_listed(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    _, out = run(capsys, repo, area_dir, "--json")
    rules = {e["rule"] for t in out["topics"] for e in t["returned"]}
    assert "records-are-dated" not in rules


def test_a_renamed_rule_resolves_through_its_alias(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    _, out = run(capsys, repo, area_dir, "--json")
    rules = {e["rule"] for t in out["topics"] for e in t["returned"]}
    assert "old-reviewer-name" not in rules       # aliased to name-the-reviewer, which is still a rule


def test_the_file_quotes_each_rule_word_for_word(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    code, out = run(capsys, repo, area_dir)
    assert code == 0 and out["written"] is True and out["returned"] == 2
    text = (area_dir / "team-return.md").read_text(encoding="utf-8")
    assert text.startswith(f"# Team return: {AREA}\n")
    assert (f"## decision-records — `guidelines/{AREA}/decision-records`\n\n"
            "- **records-live-in-sites** (unsupported): "
            "\"Decision records MUST live under `sites/<name>/decisions/`.\"\n"
            f"  - from: `git:abc123:guidelines/{AREA}/x/rules.md`\n") in text
    assert ("- **review-every-25-steps** (slot `review-cadence`, the team's setting): "
            "\"A reviewer MUST check in every 25 browser steps.\"\n") in text
    assert text.index("## decision-records") < text.index("## review-cadence")


def test_a_second_run_writes_the_same_bytes(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    run(capsys, repo, area_dir)
    first = (area_dir / "team-return.md").read_bytes()
    code, out = run(capsys, repo, area_dir)
    assert code == 0 and out["written"] is False
    assert (area_dir / "team-return.md").read_bytes() == first


def test_check_passes_after_a_write_and_fails_after_a_hand_edit(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    assert run(capsys, repo, area_dir, "--check")[0] == 1          # no file yet
    run(capsys, repo, area_dir)
    code, out = run(capsys, repo, area_dir, "--check")
    assert code == 0 and out["ok"] is True
    path = area_dir / "team-return.md"
    path.write_text(path.read_text(encoding="utf-8") + "- **hand-added** (unsupported): \"x\"\n", encoding="utf-8")
    code, out = run(capsys, repo, area_dir, "--check")
    assert code == 1 and out["ok"] is False


def test_an_area_with_no_batch_is_a_problem(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    other = area_dir.parent.parent / "nope" / "area"
    other.mkdir(parents=True)
    code, out = run(capsys, repo, other)
    assert code == 1 and "no batch named 'nope/area'" in out["problem"]


def test_an_area_where_nothing_left_says_so(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    for f in (repo / "cookbook").rglob("research.json"):
        f.write_text(json.dumps({"claims": [], "verdicts": []}), encoding="utf-8")
    code, out = run(capsys, repo, area_dir)
    assert code == 0 and out["returned"] == 0
    assert team_return.NONE in (area_dir / "team-return.md").read_text(encoding="utf-8")


# --- f3: only a topic at stage 5 or integrated has had anything leave ---

def test_a_sibling_still_in_review_or_research_is_not_listed(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    tdir = area_dir / "topics" / "decision-records"
    (tdir / "review-1.md").unlink()                              # no review yet: at stage 2 or 3
    _, out = run(capsys, repo, area_dir, "--json")
    assert [t["topic"] for t in out["topics"]] == ["review-cadence"]
    (tdir / "review-1.md").write_text(PASS.replace("verdict: pass", "verdict: fail"), encoding="utf-8")
    _, out = run(capsys, repo, area_dir, "--json")                # a failed round: back to stage 3
    assert [t["topic"] for t in out["topics"]] == ["review-cadence"]


def test_a_topic_with_no_topic_folder_is_not_listed(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    import shutil
    shutil.rmtree(area_dir / "topics" / "review-cadence")
    _, out = run(capsys, repo, area_dir, "--json")
    assert [t["topic"] for t in out["topics"]] == ["decision-records"]


def test_an_integrated_topic_is_listed_whatever_its_reviews(tmp_path, capsys):
    repo, area_dir = area(tmp_path)
    tdir = area_dir / "topics" / "decision-records"
    (tdir / "review-1.md").unlink()
    (tdir / "integrate.md").write_text("# Integrate: decision-records\n\nintegrated: 2026-12-06\n",
                                       encoding="utf-8")
    _, out = run(capsys, repo, area_dir, "--json")
    assert [t["topic"] for t in out["topics"]] == ["decision-records", "review-cadence"]

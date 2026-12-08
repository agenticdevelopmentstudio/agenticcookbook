"""owner_list.py: research routed by the rules, the owner list of real splits, and the draft check.

    python3 -m pytest .claude/skills/grow-cookbook/scripts -q
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import owner_list  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"
ROUTING = FIXTURES / "routing"


def artifact(tmp: Path, topic: str) -> Path:
    art = tmp / topic
    (art / "research").mkdir(parents=True)
    shutil.copy(FIXTURES / topic / "research.json", art / "research" / "research.json")
    return art


def routed(tmp: Path, draft: Path | None = ROUTING / "draft.md", renames: Path | None = ROUTING / "renames.json"):
    return owner_list.build(artifact(tmp, "routing"), draft, renames)


def statuses(result: dict) -> dict[str, str]:
    entries = result["splits"] + [e for group in result["settled"].values() for e in group]
    return {e["rule"]: e["status"] for e in entries}


# --- the routing fixture: each verdict, each status, each problem ---

def test_each_verdict_is_routed_and_checked_against_the_draft(tmp_path):
    result = routed(tmp_path)
    assert statuses(result) == {
        "replace-ok": "replaced", "replace-renamed": "replaced", "replace-kept": "kept-prior",
        "replace-uncited": "not-replaced", "replace-dropped": "dropped",
        "return-ok": "returned", "return-kept": "kept-unsupported",
        "slot-ok": "slotted", "slot-undeclared": "undeclared-slot", "slot-kept": "kept-prior",
        "slot-dropped": "dropped",
        "split-ok": "split", "split-must": "split-not-should", "split-one": "split-one-sided",
        "split-dropped": "dropped",
    }
    assert sorted(result["settled"]) == ["replaced", "returned", "slotted"]
    assert "kept-supported" not in statuses(result)


def test_every_problem_is_listed_with_its_verdict(tmp_path):
    problems = {(p["rule"], p["verdict"], p["status"]) for p in routed(tmp_path)["problems"]}
    assert problems == {
        ("replace-kept", "contradicted", "kept-prior"), ("replace-uncited", "contradicted", "not-replaced"),
        ("replace-dropped", "contradicted", "dropped"), ("return-kept", "unsupported", "kept-unsupported"),
        ("slot-undeclared", "slot", "undeclared-slot"), ("slot-kept", "slot", "kept-prior"),
        ("slot-dropped", "slot", "dropped"), ("split-must", "split", "split-not-should"),
        ("split-one", "split", "split-one-sided"), ("split-dropped", "split", "dropped"),
    }


def test_a_renamed_rule_resolves_through_renames(tmp_path):
    result = routed(tmp_path)
    [entry] = [e for e in result["settled"]["replaced"] if e["rule"] == "replace-renamed"]
    assert entry["status"] == "replaced" and entry["written_as"] == "logs-are-structured"


def test_without_renames_a_renamed_rule_is_dropped(tmp_path):
    assert statuses(routed(tmp_path, renames=None))["replace-renamed"] == "dropped"


def test_a_rule_renamed_by_cookr_resolves_through_the_artifacts_aliases(tmp_path):
    folder = artifact(tmp_path, "routing")
    (folder / "artifact.json").write_text(json.dumps(
        {"format": 2, "rule_aliases": {"replace-renamed": "logs-are-structured"}}), encoding="utf-8")
    result = owner_list.build(folder, ROUTING / "draft.md", None)
    [entry] = [e for e in result["settled"]["replaced"] if e["rule"] == "replace-renamed"]
    assert entry["status"] == "replaced" and entry["written_as"] == "logs-are-structured"


def test_resolve_takes_renames_first_then_aliases_then_renames_of_the_published_name():
    assert owner_list.resolve("a", {"a": "b"}, {"a": "c"}) == "b"
    assert owner_list.resolve("old", {}, {"old": "published"}) == "published"
    assert owner_list.resolve("old", {"published": "draft"}, {"old": "published"}) == "draft"
    assert owner_list.resolve("plain", {}) == "plain"


def test_a_malformed_rule_aliases_key_is_read_as_none(tmp_path):
    (tmp_path / "artifact.json").write_text(json.dumps({"rule_aliases": ["x"]}), encoding="utf-8")
    assert owner_list.recorded_aliases(tmp_path) == {}
    assert owner_list.recorded_aliases(tmp_path / "missing") == {}


def test_without_a_draft_every_status_is_not_written(tmp_path):
    result = routed(tmp_path, draft=None)
    assert set(statuses(result).values()) == {"not-written"}
    assert result["problems"] == []


def test_a_slot_entry_carries_its_slot_and_the_old_value(tmp_path):
    [entry] = [e for e in routed(tmp_path)["settled"]["slotted"] if e["rule"] == "slot-ok"]
    assert entry["slot"] == "review-cadence"
    assert entry["prior"] == "A reviewer MUST check in every 25 browser steps."
    assert [c["id"] for c in entry["claims"]] == ["src-e"]


def test_a_split_carries_its_question_and_both_sides(tmp_path):
    [split] = [s for s in routed(tmp_path)["splits"] if s["rule"] == "split-ok"]
    assert split["question"] == "Are decision records immutable once accepted, or edited in place?"
    assert [[c["id"] for c in side] for side in split["sides"]] == [["src-h"], ["src-i"]]
    assert split["sides"][0][0]["publisher"] == "Vendor H"


def test_a_splits_question_is_printed_once(tmp_path):
    result = routed(tmp_path)
    question = "Are decision records immutable once accepted, or edited in place?"
    assert question not in result["open_questions"]
    assert owner_list.render("routing", result).count(question) == 1


def test_a_legacy_question_naming_a_rule_is_deduped(tmp_path):
    result = routed(tmp_path)
    assert result["deduped"] == [{"question": "Whether to keep a 'return kept' rule as a house convention.",
                                  "rule": "return-kept"}]
    assert result["open_questions"] == ["Whether the area should add a topic on release notes."]


def test_the_owner_list_holds_only_real_splits_and_open_questions(tmp_path):
    text = owner_list.render("routing", routed(tmp_path))
    assert text.startswith("# Owner list: routing\n")
    heads = [line for line in text.splitlines() if line.startswith("## ")]
    assert heads == ["## Real splits", "## Open questions"]
    assert "**split-ok**" in text and "**return-ok**" not in text and "**replace-ok**" not in text
    assert "PROBLEM: split-not-should" in text


def test_an_empty_owner_list_says_none(tmp_path):
    art = _research(tmp_path, "contradicted")
    text = owner_list.render("topic", owner_list.build(art))
    assert "## Real splits\n\nnone\n" in text and "## Open questions\n\nnone\n" in text


def test_the_routing_file_has_its_five_parts(tmp_path):
    out = tmp_path / "routing.md"
    code = owner_list.main([str(artifact(tmp_path, "routing")), "--routing-out", str(out)])
    assert code == 0
    text = out.read_text(encoding="utf-8")
    heads = [line for line in text.splitlines() if line.startswith("## ")]
    assert heads == ["## Replace", "## Leave out", "## Slots", "## Merge", "## Deduped questions"]
    assert "**replace-ok** (contradicted)" in text and "claim `src-a`" in text
    assert "**return-ok** (unsupported)" in text
    assert "Decision records MUST live under `sites/<name>/decisions/`." in text
    assert "**slot-ok** (slot `review-cadence`)" in text
    assert owner_list.MERGE_RULE in text


def test_the_merge_rule_is_always_in_the_routing_file(tmp_path):
    art = _research(tmp_path, "supported")
    text = owner_list.render_routing("topic", owner_list.build(art))
    assert "## Replace\n\nnone" in text and owner_list.MERGE_RULE in text


def test_a_problem_exits_1_and_still_writes_both_files(tmp_path, capsys):
    art = artifact(tmp_path, "routing")
    out, routing = tmp_path / "owner-list.md", tmp_path / "routing.md"
    code = owner_list.main([str(art), "--draft", str(ROUTING / "draft.md"), "--renames",
                            str(ROUTING / "renames.json"), "--out", str(out), "--routing-out", str(routing)])
    assert code == 1
    result = json.loads(capsys.readouterr().out)
    assert set(result) == {"splits", "settled", "open_questions", "deduped", "problems"}
    assert out.exists() and routing.exists()


# --- legacy research (written before cookr 0.24.0) still reads ---

def test_feature_flags_k2_question_is_deduped_naming_its_rule(tmp_path):
    result = owner_list.build(artifact(tmp_path, "feature-flags"))
    assert {"question": next(q for q in json.loads((FIXTURES / "feature-flags" / "research.json").read_text())
                             ["open_questions"] if q.startswith("Whether to keep a 'spec lists flag keys'")),
            "rule": "spec-lists-flag-keys"} in result["deduped"]
    assert not any("spec lists flag keys" in q for q in result["open_questions"])
    assert result["splits"] == []


def test_feature_flags_legacy_rules_route_per_the_draft(tmp_path):
    result = owner_list.build(artifact(tmp_path, "feature-flags"), FIXTURES / "feature-flags" / "draft.md")
    got = statuses(result)
    # the legacy draft kept every prior rule word for word, citing its prior claim
    assert got["spec-lists-flag-keys"] == "kept-unsupported"
    for rule in ("gate-all-features", "fail-fast-on-missing-config", "kotlin-sharedpreferences-default"):
        assert got[rule] == "kept-prior", rule
    assert sorted(e["rule"] for e in result["settled"]["replaced"]) == [
        "fail-fast-on-missing-config", "gate-all-features", "kotlin-sharedpreferences-default"]


def test_an_unsupported_rule_left_out_of_the_draft_is_returned(tmp_path):
    draft = tmp_path / "draft.md"
    text = (FIXTURES / "feature-flags" / "draft.md").read_text(encoding="utf-8")
    draft.write_text("\n".join(l for l in text.splitlines() if "**spec-lists-flag-keys**" not in l),
                     encoding="utf-8")
    result = owner_list.build(artifact(tmp_path, "feature-flags"), draft)
    assert statuses(result)["spec-lists-flag-keys"] == "returned"


def test_debug_mode_legacy_research_reads(tmp_path):
    result = owner_list.build(artifact(tmp_path, "debug-mode"), FIXTURES / "debug-mode" / "draft.md")
    assert statuses(result) == {"typescript-debug-access": "kept-prior"}
    assert len(result["open_questions"]) + len(result["deduped"]) == 3


# --- small pieces ---

def _research(tmp: Path, verdict: str, claim_id: str = "old-rule-prior") -> Path:
    art = tmp / "topic"
    (art / "research").mkdir(parents=True)
    data = {"claims": [{"id": claim_id, "source_type": owner_list.PRIOR_SOURCE, "claim": "old",
                        "quote": "Old text MUST hold"},
                       {"id": "web", "source_type": "vendor documentation", "claim": "web says", "quote": "q"}],
            "verdicts": [{"rule": "old-rule", "verdict": verdict, "claims": [claim_id, "web"]}],
            "open_questions": []}
    (art / "research" / "research.json").write_text(json.dumps(data), encoding="utf-8")
    return art


def test_only_routed_verdicts_are_listed(tmp_path):
    for verdict, listed in (("supported", False), ("new", False), ("unsupported", True), ("contradicted", True)):
        art = _research(tmp_path / verdict, verdict)
        result = owner_list.build(art)
        assert bool(statuses(result)) is listed, verdict


def test_any_prior_source_claim_the_verdict_names_is_prior(tmp_path):
    # the prior claim is keyed on source_type, not on its id
    art = _research(tmp_path, "contradicted", claim_id="the-old-wording")
    draft = tmp_path / "draft.md"
    draft.write_text("## Rules\n\n- **old-rule**: Old text MUST hold. (claim: the-old-wording)\n", encoding="utf-8")
    [entry] = owner_list.build(art, draft)["settled"]["replaced"]
    assert entry["prior"] == "Old text MUST hold" and entry["status"] == "kept-prior"


def test_a_rule_name_is_matched_at_word_boundaries():
    assert owner_list._names_rule("Whether to keep a 'Spec Lists Flag Keys' rule", "spec-lists-flag-keys")
    assert owner_list._names_rule("Is `spec-lists-flag-keys` needed?", "spec-lists-flag-keys")
    assert not owner_list._names_rule("Whether spec-lists-flag-keys-v2 holds", "spec-lists-flag-keys")
    assert not owner_list._names_rule("Whether specs list flag keys", "spec-lists-flag-keys")


def test_citations_are_read_from_every_paragraph():
    body = "Do it. (claim: a) More text. (claims: b, c)"
    assert owner_list.cited(body) == {"a", "b", "c"}


def test_draft_slots_reads_the_slots_section():
    text = "## Rules\n\n- `not-a-slot`: x\n\n## Slots\n\n- `retry-budget`: how many.\n- `cap`: a cap.\n\n## Build bar\n"
    assert owner_list.draft_slots(text) == {"retry-budget", "cap"}


def test_a_rule_keeps_its_later_paragraphs_across_blank_lines():
    text = "\n".join([
        "## Rules",
        "",
        "- **multi**: It compiles to four skills:",
        "",
        "  | Skill | Roles |",
        "  |---|---|",
        "  | builder | `rules` |",
        "",
        "  ```markdown",
        "  - **x**: y. (claim: z)",
        "  ```",
        "",
        "  **Applies when:** always. (claim: multi-prior)",
        "- **next**: Another rule. (claim: n)",
        "",
        "Prose after the list ends the last rule.",
        "",
        "## Examples",
    ])
    rules = owner_list.draft_rules(text)
    assert rules["multi"] == owner_list._norm(
        "It compiles to four skills: | Skill | Roles | |---|---| | builder | `rules` | "
        "```markdown - **x**: y. (claim: z) ``` **Applies when:** always.")
    assert rules["next"] == "Another rule."


# --- f4: every rule of the draft is checked for old text ---

def _drafted(tmp: Path, old: str, new: str) -> Path:
    draft = tmp / "draft.md"
    text = (ROUTING / "draft.md").read_text(encoding="utf-8")
    assert text.count(old) == 1
    draft.write_text(text.replace(old, new), encoding="utf-8")
    return draft


def test_a_split_rule_citing_its_prior_claim_is_kept_prior(tmp_path):
    draft = _drafted(tmp_path, "(claims: src-h, src-i)", "(claims: src-h, src-i, split-ok-prior)")
    result = owner_list.build(artifact(tmp_path, "routing"), draft, ROUTING / "renames.json")
    assert statuses(result)["split-ok"] == "kept-prior"
    assert ("split-ok", "split", "kept-prior") in {(p["rule"], p["verdict"], p["status"]) for p in result["problems"]}


def test_a_supported_or_new_rule_citing_a_prior_claim_is_kept_prior(tmp_path):
    draft = _drafted(tmp_path, "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)",
                     "- **kept-supported**: A supported practice SHOULD hold. (claims: src-s, return-ok-prior)\n"
                     "- **brand-new**: A new practice SHOULD hold. (claim: replace-ok-prior)")
    result = owner_list.build(artifact(tmp_path, "routing"), draft, ROUTING / "renames.json")
    # a `dropped` problem has no written_as: its rule is not in the draft
    got = {(p["rule"], p["verdict"], p["status"], p.get("written_as")) for p in result["problems"]}
    assert ("kept-supported", "supported", "kept-prior", "kept-supported") in got
    assert ("replace-ok", "contradicted", "kept-prior", "brand-new") in got     # the prior claim's own verdict


def test_a_renamed_rule_citing_an_unsupported_prior_claim_is_kept_unsupported(tmp_path):
    draft = _drafted(tmp_path, "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)",
                     "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)\n"
                     "- **return-ok-v2**: Records SHOULD live in one place. (claim: return-ok-prior)")
    result = owner_list.build(artifact(tmp_path, "routing"), draft, ROUTING / "renames.json")
    assert statuses(result)["return-ok"] == "kept-unsupported"
    assert {"rule": "return-ok", "verdict": "unsupported", "status": "kept-unsupported",
            "written_as": "return-ok-v2"} in result["problems"]


def test_a_new_rule_citing_a_loose_prior_claim_names_itself(tmp_path):
    folder = artifact(tmp_path, "routing")
    data = json.loads((folder / "research" / "research.json").read_text(encoding="utf-8"))
    data["claims"].append({"id": "loose-old", "source_type": owner_list.PRIOR_SOURCE, "claim": "x", "quote": "x"})
    (folder / "research" / "research.json").write_text(json.dumps(data), encoding="utf-8")
    draft = _drafted(tmp_path, "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)",
                     "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)\n"
                     "- **brand-new**: A new practice SHOULD hold. (claim: loose-old)")
    result = owner_list.build(folder, draft, ROUTING / "renames.json")
    assert {"rule": "brand-new", "verdict": "none", "status": "kept-prior",
            "written_as": "brand-new"} in result["problems"]


def test_an_unsupported_rule_kept_under_a_new_name_is_kept_unsupported(tmp_path):
    folder = artifact(tmp_path, "routing")
    quote = next(c["quote"] for c in json.loads((folder / "research" / "research.json").read_text())["claims"]
                 if c["id"] == "return-ok-prior")
    draft = _drafted(tmp_path, "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)",
                     "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)\n"
                     f"- **return-ok-v2**: {quote} (claim: src-s)")
    result = owner_list.build(folder, draft, ROUTING / "renames.json")
    assert statuses(result)["return-ok"] == "kept-unsupported"
    assert {"rule": "return-ok", "verdict": "unsupported", "status": "kept-unsupported",
            "written_as": "return-ok-v2"} in result["problems"]


def test_the_routing_fixture_reports_each_kept_rule_once(tmp_path):
    names = [p["written_as"] for p in routed(tmp_path)["problems"] if "written_as" in p]
    assert len(names) == len(set(names))


# --- f5: a slotted rule names its slot ---

def test_a_slot_rule_that_does_not_name_its_slot_is_a_problem(tmp_path):
    draft = _drafted(tmp_path,
                     "- **slot-kept**: A run MUST stop at its `step-cap`, 40 steps. (claims: slot-kept-prior, src-g)",
                     "- **slot-kept**: A run MUST stop at 40 steps. (claim: src-g)")
    result = owner_list.build(artifact(tmp_path, "routing"), draft, ROUTING / "renames.json")
    assert statuses(result)["slot-kept"] == "slot-not-named"
    assert ("slot-kept", "slot", "slot-not-named") in {(p["rule"], p["verdict"], p["status"])
                                                       for p in result["problems"]}
    assert "PROBLEM: slot-not-named" in owner_list.render_routing("routing", result)


def test_a_slot_named_only_in_the_citation_is_not_named(tmp_path):
    draft = _drafted(tmp_path,
                     "- **slot-ok**: A reviewer MUST check in at the team's `review-cadence`. (claims: src-e)",
                     "- **slot-ok**: A reviewer MUST check in every 25 steps. (claims: src-e, `review-cadence`)")
    assert statuses(owner_list.build(artifact(tmp_path, "routing"), draft,
                                     ROUTING / "renames.json"))["slot-ok"] == "slot-not-named"


# --- f6: only a routed rule dedupes, and a deduped question is printed ---

def _with_supported_logging(tmp_path) -> Path:
    folder = artifact(tmp_path, "routing")
    data = json.loads((folder / "research" / "research.json").read_text(encoding="utf-8"))
    data["verdicts"].append({"rule": "logging", "verdict": "supported", "claims": ["src-s"]})
    data["open_questions"].append("Should logging include user IDs?")
    (folder / "research" / "research.json").write_text(json.dumps(data), encoding="utf-8")
    return folder


def test_a_question_naming_a_supported_rule_stays_open(tmp_path):
    result = owner_list.build(_with_supported_logging(tmp_path))
    assert "Should logging include user IDs?" in result["open_questions"]
    assert all(d["rule"] != "logging" for d in result["deduped"])
    assert "- Should logging include user IDs?" in owner_list.render("routing", result)


def test_routing_md_prints_each_deduped_question(tmp_path):
    result = owner_list.build(artifact(tmp_path, "routing"))
    text = owner_list.render_routing("routing", result)
    assert "## Deduped questions" in text
    assert ("- Whether to keep a 'return kept' rule as a house convention. (names `return-kept`, routed above)"
            in text)


# --- f8: a claim on two sides counts for neither ---

def _overlapping_split(tmp_path) -> Path:
    folder = artifact(tmp_path, "routing")
    data = json.loads((folder / "research" / "research.json").read_text(encoding="utf-8"))
    data["verdicts"].append({"rule": "overlap", "verdict": "split", "question": "Which practice?",
                             "claims": ["src-a", "src-b", "src-c"],
                             "sides": [["src-a", "src-b"], ["src-b", "src-c"]]})
    (folder / "research" / "research.json").write_text(json.dumps(data), encoding="utf-8")
    return folder


KEPT = "- **kept-supported**: A supported practice SHOULD hold. (claim: src-s)"


def test_a_split_citing_only_a_claim_on_both_sides_is_one_sided(tmp_path):
    folder = _overlapping_split(tmp_path)
    draft = _drafted(tmp_path, KEPT, KEPT + "\n- **overlap**: Teams SHOULD do x or y. (claim: src-b)")
    assert statuses(owner_list.build(folder, draft, ROUTING / "renames.json"))["overlap"] == "split-one-sided"


def test_a_split_citing_each_sides_own_claim_is_split(tmp_path):
    folder = _overlapping_split(tmp_path)
    draft = _drafted(tmp_path, KEPT, KEPT + "\n- **overlap**: Teams SHOULD do x or y. (claims: src-a, src-c)")
    assert statuses(owner_list.build(folder, draft, ROUTING / "renames.json"))["overlap"] == "split"


# --- f10: malformed input is a JSON problem, never a traceback ---

def test_a_renames_file_that_is_a_list_is_malformed_input(tmp_path):
    renames = tmp_path / "renames.json"
    renames.write_text('["old", "new"]', encoding="utf-8")
    result = owner_list.build(artifact(tmp_path, "routing"), ROUTING / "draft.md", renames)
    assert [p["status"] for p in result["problems"]] == ["malformed-input"]
    assert "renames.json" in result["problems"][0]["detail"]


def test_a_verdict_naming_no_rule_is_malformed_input(tmp_path):
    folder = artifact(tmp_path, "routing")
    data = json.loads((folder / "research" / "research.json").read_text(encoding="utf-8"))
    data["verdicts"].append({"verdict": "contradicted", "claims": ["src-a"]})
    (folder / "research" / "research.json").write_text(json.dumps(data), encoding="utf-8")
    result = owner_list.build(folder, ROUTING / "draft.md", ROUTING / "renames.json")
    assert [p["status"] for p in result["problems"]] == ["malformed-input"]
    assert "names no rule" in result["problems"][0]["detail"]


def test_malformed_input_prints_json_and_exits_1(tmp_path, capsys):
    folder = artifact(tmp_path, "routing")
    (folder / "research" / "research.json").write_text("{not json", encoding="utf-8")
    assert owner_list.main([str(folder)]) == 1
    assert json.loads(capsys.readouterr().out)["problems"][0]["status"] == "malformed-input"

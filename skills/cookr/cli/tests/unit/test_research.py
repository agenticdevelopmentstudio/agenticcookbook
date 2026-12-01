"""The research an artifact is written from (core/research.py): a `research/`
folder beside its parts, never compiled, and checked by `cookr validate` for
every artifact the research-first work has touched."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from cookr.cli import main
from cookr.core import research
from cookr.core.artifact import find_folders

from .cookbook_helpers import add_doc, new_repo

# Every tmp_path here is a git repo, as a real cookbook checkout is.
pytestmark = pytest.mark.usefixtures("git_tmp_path")

TOPIC = "guidelines/implementing/data/indexing"
NEW_TOPIC = "guidelines/implementing/data/keys"

#: The ceiling on the cookbook's own exemption list: the topics owed research when
#: research-first became the rule. It only falls: lower it as research lands, and
#: never raise it, since a topic written since brings its research.
OWED_CEILING = 380
RULE = "- **must-index-keys**: Every foreign key MUST have an index.{cite}\n"
BODY = """# Keys

Index every key.

## Rules

{rules}
## What a reviewer looks for

Unindexed foreign keys.

## A complete review must establish

Every foreign key was checked for an index.

## A build must establish

- `must-index-keys`: every foreign key is indexed.

## Change History

x
"""
ROLES = ["rules=rules", "what-a-reviewer-looks-for=review-focus",
         "a-complete-review-must-establish=review-bar", "a-build-must-establish=build-bar"]


def claim(cid="fk-index", **overrides):
    """A claim carrying everything the research-results document requires."""
    c = {
        "id": cid,
        "question": "best-practices",
        "claim": "An index on a foreign key column avoids a full scan on each parent delete.",
        "citations": [{"title": "SQLite Foreign Key Support", "author": "SQLite", "publisher": "sqlite.org",
                       "date": "2025-05-31", "url": "https://sqlite.org/foreignkeys.html",
                       "accessed": "2026-11-16"}],
        "source_type": "official docs",
        "quote": "Indices are not required for child key columns but they are almost always beneficial.",
        "generated_by": "researchteam",
        "query": "sqlite foreign key index",
        "trust": {"score": 80, "basis": "primary vendor documentation, current"},
        "independence": "single",
    }
    c.update(overrides)
    return c


def research_md(headings=research.HEADINGS):
    return "# Keys: research\n\n" + "".join(f"{h}\n\nFindings.\n\n" for h in headings)


def write_research(folder, claims=None, md=None, verdicts=None):
    """research/ for `folder`; unless `verdicts` is given, one `supported`
    verdict rules on every claim."""
    d = folder / research.RESEARCH_DIR
    d.mkdir(exist_ok=True)
    doc = {"topic": "keys", "claims": [claim()] if claims is None else claims}
    if verdicts is None:
        verdicts = [{"rule": "must-index-keys", "verdict": "supported",
                     "claims": [c["id"] for c in doc["claims"]
                                if isinstance(c, dict) and research._ID.match(c.get("id") or "")]}]
    doc["verdicts"] = verdicts
    (d / research.RESEARCH_JSON).write_text(json.dumps(doc, indent=2), encoding="utf-8")
    (d / research.RESEARCH_MD).write_text(research_md() if md is None else md, encoding="utf-8")
    return d


def roled(tmp_path, monkeypatch, cite=" (claim: fk-index)", rel=TOPIC):
    """A cookbook with one complete roled guideline at `rel`, its rule citing `cite`."""
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    folder = add_doc(tmp_path, rel, BODY.format(rules=RULE.format(cite=cite)), type="guideline")
    (folder.parent / f"{folder.name}.md").unlink()
    assert main(["roles", "set", str(folder), *[a for r in ROLES for a in ("--part", r)]]) == 0
    return tmp_path / "cookbook", folder


def validate(cb, capsys, monkeypatch):
    monkeypatch.setenv("COLUMNS", "300")
    capsys.readouterr()
    code = main(["validate", "-p", str(cb)])
    return code, capsys.readouterr().out


def kinds(cb, folder):
    return [(f.kind, f.detail) for f in research.census(cb, [folder])]


# --- the compile -------------------------------------------------------------------------

def test_compile_ignores_the_research_folder(tmp_path, monkeypatch, patch_refs, capsys):
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    cb = tmp_path / "cookbook"
    folder = add_doc(tmp_path, "recipes/alpha", "# Alpha\n\nAlpha MUST be.\n\n## Change History\n\nx\n")
    doc = cb / "recipes" / "alpha.md"
    before = doc.read_text(encoding="utf-8")
    d = write_research(folder)
    # The research keeps a snapshot of the artifact it checked, frontmatter and all.
    (d / "existing-artifact.md").write_text(before, encoding="utf-8")

    assert main(["compile", str(folder)]) == 0
    assert doc.read_text(encoding="utf-8") == before
    assert main(["compile", "--target", "skill", "--out", str(tmp_path / "skills"), str(cb)]) == 0
    compiled = [p for p in (tmp_path / "skills").rglob("*") if p.is_file()]
    assert compiled and not any("research" in p.read_text(encoding="utf-8").lower()
                                or "research" in p.name for p in compiled)
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 0, out
    assert "existing-artifact" not in out


def compiled_skills(tmp_path, cb):
    """{skill directory: its SKILL.md} of `cb` compiled to skills."""
    out = tmp_path / "skills"
    assert main(["compile", "--target", "skill", "--out", str(out), str(cb)]) == 0
    return {p.parent.name: p.read_text(encoding="utf-8") for p in out.rglob("SKILL.md")}


def test_compile_of_a_roled_artifact_ignores_its_research_folder(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch)
    d = write_research(folder, md=research_md().replace("Findings.", "Findings zzresearchtoken."))
    (d / "existing-artifact.md").write_text("---\ntitle: zzresearchtoken\n---\n\n# Keys\n", encoding="utf-8")
    skills = compiled_skills(tmp_path, cb)
    mine = {name: text for name, text in skills.items() if name.endswith("data-indexing")}
    assert len(mine) == 4, sorted(skills)
    assert not any("zzresearchtoken" in text for text in skills.values())
    assert not [p for p in (tmp_path / "skills").rglob("*") if "research" in p.name]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 0, out


def test_no_compiled_skill_carries_a_citation(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claims: fk-index, fk-scan)")
    write_research(folder, claims=[claim(), claim("fk-scan")])
    add_doc(tmp_path, "recipes/alpha", "# Alpha\n\n## Requirements\n\n"
                                       "- **be**: Alpha MUST be. (claim: fk-index)\n\n## Change History\n\nx\n")
    skills = compiled_skills(tmp_path, cb)
    mine = {name: text for name, text in skills.items() if name.endswith("data-indexing")}
    assert len(mine) == 4, sorted(skills)
    rules = [text for text in mine.values() if "Every foreign key MUST have an index." in text]
    assert len(rules) >= 2
    alpha = [text for name, text in skills.items() if "alpha" in name]
    assert alpha and all("- **be**: Alpha MUST be.\n" in text for text in alpha)
    assert not [name for name, text in skills.items() if "(claim" in text]
    assert all("MUST have an index.\n" in text for text in rules)


# --- validate ----------------------------------------------------------------------------

def test_validate_refuses_an_artifact_without_research(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch)
    assert kinds(cb, folder) == [("no-research", "a roled artifact with no research/ folder")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1
    assert "no-research" in out and research.FIX["no-research"] in out

    write_research(folder)
    assert kinds(cb, folder) == []
    assert validate(cb, capsys, monkeypatch)[0] == 0


def test_an_unroled_artifact_without_research_is_left_alone(tmp_path, monkeypatch, patch_refs):
    # A cookbook with no exemption list has not taken up research-first: only its roled artifacts need research.
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    folder = add_doc(tmp_path, "recipes/alpha", "# Alpha\n\n- **be**: Alpha MUST be.\n\n## Change History\n\nx\n")
    assert kinds(tmp_path / "cookbook", folder) == []


def test_a_research_first_cookbook_needs_research_on_every_artifact_it_does_not_list(
        tmp_path, monkeypatch, patch_refs, capsys):
    # An exemption list makes the cookbook research-first: an unroled artifact needs research too, unless listed.
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    cb = tmp_path / "cookbook"
    folder = add_doc(tmp_path, "recipes/alpha", "# Alpha\n\n- **be**: Alpha MUST be.\n\n## Change History\n\nx\n")
    (cb / research.EXEMPT_FILE).write_text(json.dumps({"why": "x", "topics": []}), encoding="utf-8")
    assert kinds(cb, folder) == [("no-research", f"no research/ folder, and not listed in {research.EXEMPT_FILE}")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and "no-research" in out
    (cb / research.EXEMPT_FILE).write_text(json.dumps({"why": "x", "topics": ["recipes/alpha"]}), encoding="utf-8")
    assert kinds(cb, folder) == []


def test_an_exempt_topic_passes_until_its_research_lands(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch)
    (cb / research.EXEMPT_FILE).write_text(json.dumps({"why": "researched later", "topics": [TOPIC]}),
                                           encoding="utf-8")
    assert kinds(cb, folder) == []
    assert validate(cb, capsys, monkeypatch)[0] == 0

    write_research(folder)
    assert kinds(cb, folder) == [("stale-exemption", f"{TOPIC} is listed in {research.EXEMPT_FILE} "
                                                     "but has its research/ folder")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and TOPIC in out


def test_any_topic_without_research_may_be_listed(tmp_path, monkeypatch, patch_refs):
    # 0.22.0: the 21-topic pin is gone; the list names every topic owed research.
    cb, folder = roled(tmp_path, monkeypatch, rel=NEW_TOPIC)
    (cb / research.EXEMPT_FILE).write_text(json.dumps({"why": "x", "topics": [NEW_TOPIC]}), encoding="utf-8")
    assert kinds(cb, folder) == []


def test_an_exemption_naming_no_artifact_or_twice_is_refused(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder)
    gone = "guidelines/implementing/data/sync-tooling"
    (cb / research.EXEMPT_FILE).write_text(json.dumps({"why": "x", "topics": [gone, gone]}), encoding="utf-8")
    assert kinds(cb, folder) == [
        ("duplicate-exemption", f"{gone} is listed 2 times in {research.EXEMPT_FILE}"),
        ("stale-exemption", f"{gone} is listed in {research.EXEMPT_FILE} but is no artifact")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and research.FIX["duplicate-exemption"] in out


def test_validate_refuses_a_rule_citing_no_research_claim(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claim: no-such-claim)")
    write_research(folder)
    assert kinds(cb, folder) == [("unknown-claim", "rule 'must-index-keys' cites 'no-such-claim', "
                                                   "which is no claim in research/research.json")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and "unknown-claim" in out and research.FIX["unknown-claim"] in out


def test_validate_refuses_a_rule_that_cites_nothing(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    write_research(folder)
    assert kinds(cb, folder) == [("rule-cites-nothing", "rule 'must-index-keys' cites no research claim")]


def test_a_rule_may_cite_several_claims(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claims: fk-index, fk-scan)")
    write_research(folder, claims=[claim(), claim("fk-scan")])
    assert kinds(cb, folder) == []


def test_a_citation_comes_at_the_end_of_its_rule(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claim: fk-index) Unless the table is tiny.")
    write_research(folder)
    assert kinds(cb, folder) == [("citation-not-at-end", "rule 'must-index-keys' has a citation "
                                                         "before its end")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and research.FIX["citation-not-at-end"] in out


def test_every_cited_claim_has_a_verdict(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claims: fk-index, fk-scan)")
    write_research(folder, claims=[claim(), claim("fk-scan"), claim("uncited")],
                   verdicts=[{"rule": "must-index-keys", "verdict": "supported", "claims": ["fk-index"]}])
    assert kinds(cb, folder) == [("unverdicted-claim", "rule 'must-index-keys' cites 'fk-scan', "
                                                       "which no verdict rules on")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and research.FIX["unverdicted-claim"] in out


def test_research_md_has_the_four_question_headings(tmp_path, monkeypatch, patch_refs, capsys):
    assert research.HEADINGS == (
        "## Best practices",
        "## Known solutions",
        "## Platform guidelines",
        "## The expert's view",
    )
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder, md=research_md(research.HEADINGS[:3]))
    assert kinds(cb, folder) == [("missing-question", "research/research.md has no "
                                                      "\"## The expert's view\" heading")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 1 and "missing-question" in out

    write_research(folder, md=research_md(research.HEADINGS[1:] + research.HEADINGS[:1]))
    assert kinds(cb, folder) == [("missing-question", "research/research.md puts its question headings "
                                                      "out of order")]


def test_research_needs_both_files(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    (folder / research.RESEARCH_DIR).mkdir()
    assert kinds(cb, folder) == [("missing-research-file", "research/ has no research.json"),
                                 ("missing-research-file", "research/ has no research.md")]


def test_validate_refuses_a_claim_missing_its_provenance(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    bad = claim(quote="", independence="lots", trust={"score": 120, "basis": "x"})
    del bad["query"]
    bad["citations"][0].pop("accessed")
    write_research(folder, claims=[bad])
    assert kinds(cb, folder) == [
        ("incomplete-claim", "claim 'fk-index': no 'quote'"),
        ("incomplete-claim", "claim 'fk-index': no 'query'"),
        ("incomplete-claim", "claim 'fk-index': citation 1 has no 'accessed'"),
        ("incomplete-claim", "claim 'fk-index': trust score 120 is not 0-100"),
        ("incomplete-claim", "claim 'fk-index': independence 'lots' is not one of "
                             "multi-independent, single, uncorroborated"),
    ]


def test_claim_ids_are_kebab_case_and_unique(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder, claims=[claim(), claim(), claim("Not Kebab")])
    assert kinds(cb, folder) == [
        ("incomplete-claim", "claim 3: id 'Not Kebab' is not kebab-case"),
        ("duplicate-claim", "claim 'fk-index' appears 2 times"),
    ]


def test_a_verdict_is_one_of_six_and_cites_known_claims(tmp_path, monkeypatch, patch_refs):
    # A verdict may name a rule the write then drops or renames (a contradicted
    # one, say): the research records the rules as they stood when checked.
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder, verdicts=[
        {"rule": "must-index-keys", "verdict": "supported", "claims": ["fk-index"]},
        {"rule": "gone-rule", "verdict": "contradicted", "claims": ["nope"]},
        {"rule": "must-index-keys", "verdict": "maybe"},
        {"verdict": "new", "claims": ["fk-index"]},
    ])
    assert kinds(cb, folder) == [
        ("bad-verdict", "verdict 2 cites 'nope', which is no claim"),
        ("bad-verdict", "verdict 3 is not one of supported, contradicted, unsupported, new, slot, split"),
    ]


def test_unreadable_research_json(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    d = write_research(folder)
    (d / research.RESEARCH_JSON).write_text("{not json", encoding="utf-8")
    assert [k for k, _ in kinds(cb, folder)] == ["unreadable-research"]


def test_an_unroled_artifact_with_research_cites_each_named_rule(tmp_path, monkeypatch, patch_refs):
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    folder = add_doc(tmp_path, "recipes/alpha", "# Alpha\n\n## Requirements\n\n"
                                                "- **be**: Alpha MUST be. (claim: fk-index)\n"
                                                "- **stay**: Alpha SHOULD stay.\n\n## Change History\n\nx\n")
    write_research(folder)
    assert kinds(tmp_path / "cookbook", folder) == [("rule-cites-nothing", "rule 'stay' cites no research claim")]


def test_the_cookbooks_exemption_list_names_only_artifacts_without_research():
    """The cookbook's own list: each topic owed research, once, each an
    artifact with no research yet, no more of them than OWED_CEILING, and
    every artifact the list leaves out researched."""
    cb = Path(__file__).resolve().parents[5] / "cookbook"
    exempt = cb / research.EXEMPT_FILE
    if not exempt.is_file():
        pytest.skip("not run from the cookbook's own checkout")
    doc = json.loads(exempt.read_text(encoding="utf-8"))
    topics = doc["topics"]
    assert len(topics) == len(set(topics))
    assert OWED_CEILING is not None and len(topics) <= OWED_CEILING, (len(topics), OWED_CEILING)
    folders = find_folders([cb])      # as validate reads it: versions/ snapshots are no topics
    assert [(f.kind, f.detail) for f in research.census(cb, folders) if f.kind in (
        "no-research", "stale-exemption", "duplicate-exemption", "unreadable-exemption")] == []
    assert "teamtesting" not in doc["why"] and "../" not in doc["why"], doc["why"]


# --- rules the research could not support: kept, cited, and left to the owner -------------

def prior(cid="must-index-keys-prior"):
    """A rule the research could not support, recorded as a claim whose source
    is the cookbook's own text at the topic's base commit."""
    return claim(cid, claim="Every foreign key MUST have an index (the cookbook's rule before research).",
                 citations=[{"title": "indexing (rules part)", "author": "Agentic Developer Cookbook",
                             "publisher": "agenticcookbook", "date": "n.d.",
                             "url": f"git:abc1234:cookbook/{TOPIC}/rules.md", "accessed": "2026-11-16"}],
                 source_type="prior cookbook text",
                 quote="Every foreign key MUST have an index.",
                 trust={"score": 0, "basis": "no research source supports it"},
                 independence="uncorroborated")


@pytest.mark.parametrize("verdict", ["unsupported", "contradicted", "supported"])
def test_a_rule_still_citing_its_old_text_is_to_re_run_not_the_owners(
        verdict, tmp_path, monkeypatch, patch_refs, capsys):
    # Old text is never evidence (rule 3), whatever the verdict: the rule is
    # re-run under the rules, and it is no question for the owner.
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claim: must-index-keys-prior)")
    write_research(folder, claims=[prior()],
                   verdicts=[{"rule": "must-index-keys", "verdict": verdict,
                              "claims": ["must-index-keys-prior"]}])
    assert kinds(cb, folder) == []
    assert [(f.kind, f.detail) for f in research.owner_rules(cb, [folder])] == [
        ("prior-rule-kept", "rule 'must-index-keys' cites 'must-index-keys-prior', the cookbook's text "
                            "before research")]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 0 and "prior-rule-kept" in out and "owner-decides" not in out
    assert "to re-run under the rules" in out and "for the owner" not in out
    assert "Validation passed." in out


def test_a_supported_rule_is_left_to_no_one(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder)
    assert research.owner_rules(cb, [folder]) == []


FEATURE_FLAGS = Path(__file__).resolve().parent.parent / "fixtures" / "research" / "feature-flags"


def test_only_rules_citing_old_text_are_to_re_run_and_none_is_the_owners(
        tmp_path, monkeypatch, patch_refs):
    """The /grow-cookbook trial's feature-flags draft 1 against its research:
    nine rules cite a claim inside an unsupported or contradicted verdict (twelve
    pairs), but only four of them cite the prior cookbook text that verdict
    records. Those four, and only those, are to re-run under the rules; the
    research holds no split, so none is the owner's."""
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    rules = (FEATURE_FLAGS / "rules.md").read_text(encoding="utf-8")
    folder = add_doc(tmp_path, NEW_TOPIC, BODY.format(rules=rules), type="guideline")
    (folder.parent / f"{folder.name}.md").unlink()
    assert main(["roles", "set", str(folder), *[a for r in ROLES for a in ("--part", r)]]) == 0
    (folder / research.RESEARCH_DIR).mkdir()
    (folder / research.RESEARCH_DIR / research.RESEARCH_JSON).write_bytes(
        (FEATURE_FLAGS / "research.json").read_bytes())
    found = research.owner_rules(tmp_path / "cookbook", [folder])
    assert {f.kind for f in found} == {"prior-rule-kept"} and len(found) == 4
    assert sorted(f.detail.split("'")[1] for f in found) == [
        "fail-fast-on-missing-config", "gate-all-features", "kotlin-sharedpreferences-default",
        "spec-lists-flag-keys"]
    assert all(f.detail.split("'")[3].endswith("-prior") for f in found)


def test_a_new_rule_citing_research_in_an_unsupported_verdict_is_not_the_owners(
        tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder, claims=[claim(), prior()],
                   verdicts=[{"rule": "must-index-keys", "verdict": "unsupported",
                              "claims": ["must-index-keys-prior", "fk-index"]}])
    assert research.owner_rules(cb, [folder]) == []


def test_every_verdict_names_a_claim(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    write_research(folder, verdicts=[
        {"rule": "must-index-keys", "verdict": "supported", "claims": ["fk-index"]},
        {"rule": "old-rule", "verdict": "unsupported", "claims": []},
    ])
    assert kinds(cb, folder) == [("bad-verdict", "verdict 2 names no claim")]


# --- the slot and split verdicts (rules decide) ----------------------------------------------

def side(cid):
    return claim(cid, claim=f"{cid} holds.", quote=f"{cid} holds.")


SPLIT_Q = "Are keys indexed always, or only where a parent is deleted?"


def split(**overrides):
    v = {"rule": "must-index-keys", "verdict": "split", "question": SPLIT_Q,
         "sides": [["side-a"], ["side-b"]], "claims": ["side-a", "side-b"]}
    v.update(overrides)
    return v


def write_split(folder, verdict=None, questions=(SPLIT_Q,), claims=None):
    d = write_research(folder, claims=claims or [claim(), side("side-a"), side("side-b"), prior()],
                       verdicts=[{"rule": "must-index-keys", "verdict": "supported", "claims": ["fk-index"]},
                                 verdict or split()])
    doc = json.loads((d / research.RESEARCH_JSON).read_text(encoding="utf-8"))
    doc["open_questions"] = list(questions)
    (d / research.RESEARCH_JSON).write_text(json.dumps(doc, indent=2), encoding="utf-8")


def test_a_well_formed_split_verdict_passes(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    write_split(folder)
    assert kinds(cb, folder) == []
    assert [f.kind for f in research.research_only(cb, folder)] == []


@pytest.mark.parametrize("overrides, detail", [
    ({"question": " "}, "verdict 2 is a split verdict with no 'question'"),
    ({"sides": [["side-a", "side-b"]]}, "verdict 2 is a split verdict without two or more 'sides', each a "
                                        "list of claim ids"),
    ({"sides": [["side-a", "side-b"], []]}, "verdict 2: side 2 names no claim"),
    ({"sides": [["side-a", "side-b"], ["side-b"]]}, "verdict 2: claim 'side-b' is on two sides"),
    ({"sides": [["side-a"], ["side-b", "must-index-keys-prior"]],
      "claims": ["side-a", "side-b", "must-index-keys-prior"]},
     "verdict 2: side 2 names 'must-index-keys-prior', a prior cookbook text claim, which is no evidence for a "
     "side"),
    ({"claims": ["side-a", "side-b", "fk-index"]}, "verdict 2: its 'claims' are not exactly the union of its "
                                                   "sides"),
    ({"claims": ["side-a"]}, "verdict 2: its 'claims' are not exactly the union of its sides"),
])
def test_a_malformed_split_verdict_is_a_bad_verdict(overrides, detail, tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch)
    write_split(folder, split(**overrides))
    assert ("bad-verdict", detail) in kinds(cb, folder)


def test_a_slot_verdict_names_a_kebab_slot(tmp_path, monkeypatch, patch_refs):
    cb, folder = slotted_topic(tmp_path, monkeypatch)
    for slot, ok in (("retry-budget", True), ("Retry Budget", False), (None, False)):
        verdict = {"rule": "set-a-retry-budget", "verdict": "slot", "claims": ["fk-index"]}
        if slot is not None:
            verdict["slot"] = slot
        write_research(folder, verdicts=[verdict])
        found = [k for k, _ in kinds(cb, folder) if k == "bad-verdict"]
        assert (found == []) is ok, slot


SLOT_RULES = (RULE.format(cite=" (claim: fk-index)")
              + "- **set-a-retry-budget**: A team MUST set its `retry-budget`. (claim: fk-index)\n")
SLOTS_PART = "## Slots\n\n- `retry-budget`: the most retries of one step; a whole number of 0 or more.\n\n"


def slotted_topic(tmp_path, monkeypatch, slots=SLOTS_PART):
    """A cookbook with one roled guideline that declares `slots` (its `slots` part)."""
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    body = BODY.format(rules=SLOT_RULES).replace("## What a reviewer looks for", slots + "## What a reviewer "
                                                 "looks for")
    folder = add_doc(tmp_path, TOPIC, body, type="guideline")
    (folder.parent / f"{folder.name}.md").unlink()
    roles = ROLES + (["slots=slots"] if slots else [])
    assert main(["roles", "set", str(folder), *[a for r in roles for a in ("--part", r)]]) == 0
    return tmp_path / "cookbook", folder


def test_a_slot_the_artifact_does_not_declare_is_undeclared(tmp_path, monkeypatch, patch_refs):
    cb, folder = slotted_topic(tmp_path, monkeypatch)
    verdicts = [{"rule": "must-index-keys", "verdict": "supported", "claims": ["fk-index"]},
                {"rule": "set-a-retry-budget", "verdict": "slot", "slot": "retry-budget", "claims": ["fk-index"]}]
    write_research(folder, verdicts=verdicts)
    assert kinds(cb, folder) == []
    write_research(folder, verdicts=[*verdicts, {"rule": "cap-steps", "verdict": "slot", "slot": "step-cap",
                                                 "claims": ["fk-index"]}])
    assert kinds(cb, folder) == [("undeclared-slot", "the slot verdict on rule 'cap-steps' names slot "
                                                     "'step-cap', which the artifact's slots part does not "
                                                     "declare")]
    # a rule-citation kind: the research-only check, before any rule is written, skips it
    assert "undeclared-slot" in research.RULE_KINDS
    assert [f.kind for f in research.research_only(cb, folder)] == []


def test_the_routing_kinds_fire_under_the_research_only_check_and_never_in_the_census(
        tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch)
    write_split(folder, questions=("Whether to keep the old rule.",))
    only = sorted((f.kind, f.detail) for f in research.research_only(cb, folder))
    assert only == [
        ("open-question-not-split", "open question 'Whether to keep the old rule.' is no split verdict's "
                                    "question"),
        ("split-not-asked", f"the split on rule 'must-index-keys' asks {SPLIT_Q!r}, which open_questions "
                            "does not hold"),
    ]
    assert research.ROUTING_KINDS == ("open-question-not-split", "split-not-asked")
    assert kinds(cb, folder) == []
    code, out = research_only(cb, folder, capsys, monkeypatch)
    assert code == 1 and "open-question-not-split" in out and "split-not-asked" in out
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 0 and "open-question-not-split" not in out


def test_owner_decides_only_for_a_rule_on_a_split(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claims: side-a, side-b)")
    write_split(folder)
    assert [(f.kind, f.detail) for f in research.owner_rules(cb, [folder])] == [
        ("owner-decides", "rule 'must-index-keys' cites 'side-a', a side of a real split")]
    assert research.FIX["owner-decides"] == ("The owner decides between the two sides the split names; until "
                                             "then the rule stands at SHOULD naming both.")
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 0 and "1 rule(s) on a real split, for the owner" in out and "prior-rule-kept" not in out


def test_a_rule_citing_an_unsupported_prior_claim_is_no_owner_question(tmp_path, monkeypatch, patch_refs):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claim: must-index-keys-prior)")
    write_split(folder, verdict={"rule": "must-index-keys", "verdict": "unsupported",
                                 "claims": ["must-index-keys-prior"]}, questions=())
    assert [f.kind for f in research.owner_rules(cb, [folder])] == ["prior-rule-kept"]
    assert research.FIX["prior-rule-kept"].startswith("Old text is never evidence (rule 3): re-run the topic "
                                                      "under `/grow-cookbook` 1.5.0")


def test_validate_prints_the_owners_list_apart_from_the_re_run_list(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite=" (claims: side-a, must-index-keys-prior)")
    write_split(folder)
    assert sorted(f.kind for f in research.owner_rules(cb, [folder])) == ["owner-decides", "prior-rule-kept"]
    code, out = validate(cb, capsys, monkeypatch)
    assert code == 0 and "Validation passed." in out
    owner = out.index("1 rule(s) on a real split, for the owner")
    rerun = out.index("1 rule(s) still citing the cookbook's old text, to re-run under the rules")
    assert owner < out.index("owner-decides", owner) < rerun < out.index("prior-rule-kept", rerun)


def ruling(cid="owner-ruling-must-index-keys"):
    return claim(cid, claim="The owner ruled the rule stands at MUST.", source_type=research.OWNER_RULING,
                 quote="Accepted as written.", trust={"score": 0, "basis": "An owner ruling, not evidence."},
                 independence="uncorroborated")


@pytest.mark.parametrize("label, warned", [
    ("Ungraded (owner ruling, 2026-12-01): ", []),
    ("", ["unlabelled-owner-ruling"]),
])
def test_a_rule_on_an_owner_ruling_is_neither_the_owners_nor_to_re_run(
        label, warned, tmp_path, monkeypatch, patch_refs):
    # It may cite a split's side or a prior claim beside the ruling: the owner already decided.
    monkeypatch.chdir(tmp_path)
    new_repo(tmp_path)
    rule = (f"- **must-index-keys**: {label}Every foreign key MUST have an index. "
            "(claims: owner-ruling-must-index-keys, side-a, must-index-keys-prior)\n")
    folder = add_doc(tmp_path, TOPIC, BODY.format(rules=rule), type="guideline")
    (folder.parent / f"{folder.name}.md").unlink()
    assert main(["roles", "set", str(folder), *[a for r in ROLES for a in ("--part", r)]]) == 0
    write_split(folder, claims=[claim(), side("side-a"), side("side-b"), prior(), ruling()])
    d = folder / research.RESEARCH_DIR / research.RESEARCH_JSON
    doc = json.loads(d.read_text(encoding="utf-8"))
    doc["verdicts"].append({"rule": "must-index-keys", "verdict": "supported",
                            "claims": ["owner-ruling-must-index-keys", "must-index-keys-prior"]})
    d.write_text(json.dumps(doc), encoding="utf-8")
    cb = tmp_path / "cookbook"
    assert kinds(cb, folder) == []
    assert [f.kind for f in research.owner_rules(cb, [folder])] == warned


LIVE = Path(__file__).resolve().parents[5] / "cookbook" / "guidelines" / "cookbook" / "authoring"


def test_the_live_owner_ruled_rules_raise_nothing():
    """rule-ownership-and-strength 1.0.2: its three rules resting on the
    2026-12-01 owner ruling are labelled, so they raise no warning."""
    folder = LIVE / "rule-ownership-and-strength"
    if not folder.is_dir():
        pytest.skip("not run from a cookbook checkout")
    found = research.owner_rules(LIVE.parents[2], [folder])
    ruled = {"unsupported-rule-returns-to-team", "overlapping-rules-merge-at-lower-strength",
             "team-never-breaks-a-must"}
    assert not [f for f in found if f.detail.split("'")[1] in ruled]
    assert not [f for f in found if f.kind in ("owner-decides", "unlabelled-owner-ruling")]


# --- the research-only check (end of stage 2) ---------------------------------------------

def research_only(cb, folder, capsys, monkeypatch):
    monkeypatch.setenv("COLUMNS", "300")
    capsys.readouterr()
    code = main(["validate", "-p", str(cb), "--research", str(folder)])
    return code, capsys.readouterr().out


def test_the_research_only_check_ignores_the_rules(tmp_path, monkeypatch, patch_refs, capsys):
    # At the end of stage 2 the rules do not cite the research yet.
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    write_research(folder)
    code, out = research_only(cb, folder, capsys, monkeypatch)
    assert code == 0 and "rule-cites-nothing" not in out and "Research passed" in out


def test_the_research_only_check_refuses_bad_research(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    write_research(folder, claims=[claim(independence="lots")])
    code, out = research_only(cb, folder, capsys, monkeypatch)
    assert code == 1 and "incomplete-claim" in out and "rule-cites-nothing" not in out


def test_the_research_only_check_needs_the_research(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite="", rel=NEW_TOPIC)
    code, out = research_only(cb, folder, capsys, monkeypatch)
    assert code == 1 and "no-research" in out


def test_the_research_only_check_names_a_path_that_is_no_artifact(tmp_path, monkeypatch, patch_refs, capsys):
    # A typo is the path's fault, not the research's: exit 2 naming it, never no-research.
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    write_research(folder)
    capsys.readouterr()
    code = main(["validate", "-p", str(cb), "--research", str(folder.parent / "indexng")])
    cap = capsys.readouterr()
    assert code == 2 and "indexng" in cap.out + cap.err and "no-research" not in cap.out + cap.err


def test_the_research_only_check_takes_a_new_topic_holding_only_its_research(tmp_path, monkeypatch, patch_refs,
                                                                              capsys):
    # A new topic's folder holds only research/ until stage 3 writes its text.
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    new = folder.parent / "keys-new"
    new.mkdir()
    write_research(new)
    code, out = research_only(cb, new, capsys, monkeypatch)
    assert code == 0 and "Research passed" in out


def test_the_research_only_check_refuses_a_folder_that_lost_its_manifest(tmp_path, monkeypatch, patch_refs,
                                                                          capsys):
    # Parts beside research/ and no artifact.json: a broken source folder, refused by name.
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    new = folder.parent / "keys-new"
    new.mkdir()
    write_research(new)
    (new / "rules.md").write_text("- **a-rule**: It MUST hold.\n")
    capsys.readouterr()
    code = main(["validate", "-p", str(cb), "--research", str(new)])
    cap = capsys.readouterr()
    assert code == 2 and "rules.md" in cap.out + cap.err and "Research passed" not in cap.out


def test_the_research_only_check_refuses_bad_research_of_a_new_topic(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    new = folder.parent / "keys-new"
    new.mkdir()
    write_research(new, claims=[claim(independence="lots")])
    code, out = research_only(cb, new, capsys, monkeypatch)
    assert code == 1 and "incomplete-claim" in out


def test_the_research_only_check_reports_a_topic_still_exempt(tmp_path, monkeypatch, patch_refs, capsys):
    cb, folder = roled(tmp_path, monkeypatch, cite="")
    write_research(folder)
    (cb / research.EXEMPT_FILE).write_text(json.dumps({"why": "x", "topics": [TOPIC]}), encoding="utf-8")
    code, out = research_only(cb, folder, capsys, monkeypatch)
    assert code == 1 and "stale-exemption" in out


def test_a_citation_written_in_code_is_not_cited():
    from cookr.core.research import cited_at_end, citations
    text = ("Each rule MUST end with `(claim: <id>)` or `(claims: <id>, <id>)`.\n\n"
            "  ```markdown\n  - **x**: y. (claims: fk-a, fk-b)\n  ```\n\n"
            "  **Applies when:** always. (claim: real-one)")
    assert citations(text) == ["real-one"]
    assert cited_at_end(text)


def test_a_code_span_inside_a_citation_comes_back_readable():
    from cookr.core.research import citations
    ids = citations("A rule MUST hold. (claims: a, x `y`)")
    assert ids == ["a", "x `y`"] and not any("\0" in i for i in ids)


def test_code_after_the_citation_still_counts_as_following_it():
    from cookr.core.research import cited_at_end
    assert not cited_at_end("A rule MUST hold. (claim: a) see `x`")

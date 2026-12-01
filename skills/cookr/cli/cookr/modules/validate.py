"""`cookr validate` — read-only Phase A checks + index drift detection."""

from __future__ import annotations

from pathlib import Path

from ..core import hosts, neutrality, payload, refs, research, roles, tuning, twins
from ..core.artifact import ArtifactError, find_folders, load_folder
from ..core.artifact_build import compile_doc, unconverted_results
from ..core.checks import phase_a, show
from ..core.errors import NoCookbookRootError
from ..core.roots import cookbook_of
from ..core.skill import templates_root
from ..indexing import engine

NAME = "validate"
HELP = "Read-only validation: frontmatter + link checks + index drift."

_DRIFT_FIX = "Run `cookr update` to regenerate this index."
_MISSING_FIX = "Run `cookr update` to create this index."
_COMPILE_FIX = ("Edited the folder: run `cookr compile`. "
                "Edited the .md: run `cookr convert --update <doc>` to fold it into the folder.")


def register(parser) -> None:
    parser.add_argument("--research", metavar="FOLDER", default=None,
                        help="Check only this artifact folder's research/ (research.json and "
                             "research.md), not its rules' citations: the check at the end of research.")


def _drift(root: Path, configs_dir: Path, ui) -> int:
    if not configs_dir.is_dir():
        ui.warn(f"No index configs found at {configs_dir}; skipping drift checks.")
        return 0
    configs = engine.load_configs(configs_dir)
    if not configs:
        return 0

    drift_found = 0
    rows = []
    for c in configs:
        ok, reason = engine._applies(c.get("applies_when"), root)
        if not ok:
            rows.append([c.get("name", "?"), c["strategy"], "n/a", reason])
            continue
        text, _ = engine.render(c, root)
        out = root / c["output"]
        if not out.exists():
            rows.append([c.get("name", "?"), c["strategy"], "missing", str(out.relative_to(root))])
            drift_found += 1
            continue
        existing = out.read_text(encoding="utf-8")
        if existing.strip() != text.strip():
            rows.append([c.get("name", "?"), c["strategy"], "drift", str(out.relative_to(root))])
            drift_found += 1
        else:
            rows.append([c.get("name", "?"), c["strategy"], "ok", str(out.relative_to(root))])

    ui.table(["config", "strategy", "result", "output"], rows)
    if drift_found:
        ui.info(f"Fix: {_DRIFT_FIX}")
    return 1 if drift_found else 0


def run(args, ctx) -> int:
    if getattr(args, "research", None):
        # The artifact's own cookbook, found from the artifact, not the cwd.
        folder = ctx.artifact(Path(args.research)).absolute()
        root = cookbook_of(folder) or ctx.cookbook_root
        if root is None:
            raise NoCookbookRootError(f"{folder}: not inside a cookbook. Name the artifact's "
                                      "folder, or pass -p.")
        return _research_only(root, folder, ctx.ui)
    if ctx.cookbook_root is None:
        raise NoCookbookRootError(
            "Could not find a cookbook root. Run from inside a cookbook dir, or pass -p."
        )
    root = ctx.cookbook_root
    ctx.ui.title(f"cookr validate · {root}")

    ctx.ui.section("Frontmatter & links")
    a_exit = show(phase_a(root, ctx.config), ctx.ui)

    ctx.ui.section("Index drift")
    b_exit = _drift(root, refs.embedded(ctx.references_dir, "index-configs"), ctx.ui)

    ctx.ui.section("Compiled docs")
    c_exit = _compiled(root, ctx.ui)

    folders = find_folders([root])
    ctx.ui.section("Neutrality")
    d_exit = _neutral(root, folders, ctx.ui)

    ctx.ui.section("Host additions")
    e_exit = _additions(root, folders, ctx.ui)

    ctx.ui.section("Guideline twins")
    f_exit = _twins(root, folders, ctx.ui)

    ctx.ui.section("Guideline rules")
    g_exit = _rules(root, folders, ctx.ui)

    ctx.ui.section("Roles")
    h_exit = _roles(root, folders, ctx.ui)

    ctx.ui.section("Research")
    i_exit = _research(root, folders, ctx.ui)

    ctx.ui.blank()
    failed = a_exit or b_exit or c_exit or d_exit or e_exit or f_exit or g_exit or h_exit or i_exit
    if failed:
        ctx.ui.error("Validation failed.")
    else:
        ctx.ui.ok("Validation passed.")
    return failed


def _compiled(root: Path, ui) -> int:
    """Every source folder compiles, and any compiled doc present matches it.
    The folder is the only committed form, so a folder without its doc is
    normal; a doc edited by hand, not through its folder, shows as stale."""
    folders = find_folders([root])
    stray = unconverted_results([root])
    if not folders and not stray:
        ui.info("No artifact source folders.")
        return 0
    results = compile_doc(folders, base=root, write=False)
    bad = ([[str(r.source.relative_to(root)), r.status, r.detail] for r in stray]
           + [[str(r.dest.relative_to(root)), r.status, r.detail]
              for r in results if r.failed and r.status != "missing"])
    if not bad:
        present = sum(1 for r in results if r.status != "missing")
        ui.ok(f"All {len(results)} source folders compile; "
              f"{present} compiled docs present match their folders.")
        return 0
    ui.table(["doc", "result", "detail"], bad)
    ui.info(f"Fix: {_COMPILE_FIX}")
    return 1


def _neutral(root: Path, folders: list[Path], ui) -> int:
    """Shared text names no host or model unless the artifact says why."""
    findings = neutrality.census(folders)
    if not findings:
        listed = sum(1 for f in folders if _reason(f) is not None)
        ui.ok(f"No artifact names a host without saying why ({listed} say why).")
        return 0
    ui.table(["artifact", "finding", "names", "fix"],
             [[str(f.folder.relative_to(root)), f.kind, ", ".join(f.words), neutrality.FIX[f.kind]]
              for f in findings])
    return 1


def _twins(root: Path, folders: list[Path], ui) -> int:
    """A guideline under several use cases says the same thing under each,
    unless a twin records why it does not."""
    findings = twins.twin_census(folders)
    if not findings:
        ui.ok("Every guideline matches its twins under other use cases, or says why not.")
        return 0
    ui.table(["guideline", "finding", "twins", "fix"],
             [[f.key, f.kind, ", ".join(str(p.relative_to(root)) for p in f.folders), twins.TWIN_FIX[f.kind]]
              for f in findings])
    return 1


def _rules(root: Path, folders: list[Path], ui) -> int:
    """A guideline states at least one MUST/SHOULD/MAY rule, unless it records
    that it is informational."""
    findings = twins.rule_census(folders)
    if not findings:
        ui.ok("Every guideline states a rule, or says it is informational.")
        return 0
    ui.table(["guideline", "finding", "fix"],
             [[str(f.folder.relative_to(root)), f.kind, twins.RULE_FIX[f.kind]] for f in findings])
    return 1


def _roles(root: Path, folders: list[Path], ui) -> int:
    """An artifact whose parts carry roles has every part it needs, with text,
    named rules its build bar cites, no unknown role and no part without one."""
    findings = roles.census(folders)
    if not findings:
        roled = sum(1 for f in folders if _roled(f))
        ui.ok(f"No roled artifact has a missing, empty, unknown or unnamed part, and every build bar "
              f"cites exactly its rules ({roled} roled).")
        return 0
    ui.table(["artifact", "finding", "detail", "fix"],
             [[str(f.folder.relative_to(root)), f.kind, f.detail, roles.FIX[f.kind]] for f in findings])
    return 1


def _where(root: Path, folder: Path) -> str:
    return str(folder.relative_to(root)) if folder.is_relative_to(root) else str(folder)


#: research.owner_rules' warnings, each kind with its own audience, printed apart in this order.
OWNER_GROUPS = (
    ("owner-decides", "rule(s) on a real split, for the owner"),
    ("prior-rule-kept", "rule(s) still citing the cookbook's old text, to re-run under the rules"),
    ("unlabelled-owner-ruling", "rule(s) resting on an owner ruling without its label"),
)


def _owner(root: Path, folders: list[Path], ui) -> None:
    """research.owner_rules' warnings, never a failure, one group per audience:
    real splits for the owner apart from the old rules to re-run."""
    warned = research.owner_rules(root, folders)
    for kind, heading in OWNER_GROUPS:
        group = [f for f in warned if f.kind == kind]
        if group:
            ui.warn(f"{len(group)} {heading}:")
            ui.table(["artifact", "finding", "detail", "fix"],
                     [[_where(root, f.folder), f.kind, f.detail, research.FIX[f.kind]] for f in group])


def _research_only(root: Path, folder: Path, ui) -> int:
    ui.title(f"cookr validate --research · {_where(root, folder)}")
    findings = research.research_only(root, folder)
    if findings:
        ui.table(["artifact", "finding", "detail", "fix"],
                 [[_where(root, f.folder), f.kind, f.detail, research.FIX[f.kind]] for f in findings])
        ui.error("Research failed.")
        return 1
    _owner(root, [folder], ui)
    ui.ok("Research passed.")
    return 0


def _research(root: Path, folders: list[Path], ui) -> int:
    """In a research-first cookbook (one with research.EXEMPT_FILE) every
    artifact not listed there, and otherwise every roled artifact, has research
    whose claims are complete, each of its rules citing a claim of it."""
    findings = research.census(root, folders)
    _owner(root, folders, ui)
    if not findings:
        topics, _ = research.exemptions(root)
        checked = sum(1 for f in folders if (f / research.RESEARCH_DIR).is_dir())
        owed = (f"{len(topics)} topic(s) listed as owed research" if topics is not None
                else f"no {research.EXEMPT_FILE}, so only roled artifacts need research")
        ui.ok(f"Every researched artifact's rules cite its research ({checked} researched; {owed}).")
        return 0
    ui.table(["artifact", "finding", "detail", "fix"],
             [[_where(root, f.folder), f.kind, f.detail, research.FIX[f.kind]] for f in findings])
    return 1


def _roled(folder: Path) -> bool:
    try:
        return load_folder(folder).roled
    except ArtifactError:
        return False


def _reason(folder: Path):
    try:
        return load_folder(folder).names_hosts
    except ArtifactError:
        return None


def _additions(root: Path, folders: list[Path], ui) -> int:
    """The templates' and each artifact's hosts/ additions apply cleanly;
    stamped ones written against an older source are reported, not fatal."""
    declared = hosts.manifest()
    problems, stale, count = [], [], 0

    def where(path: Path) -> str:
        return str(path.relative_to(root)) if path.is_relative_to(root) else str(path)

    t = templates_root(root)
    levels = payload.template_levels(t / "skill", t / "always") + [payload.artifact_level(f) for f in folders]
    for lv in levels:
        name = where(lv.source_path) if lv.kind == payload.ARTIFACT else lv.name
        try:
            adds = lv.additions()
            current = tuning.source_hash(lv.source())
        except (tuning.TuningError, ArtifactError) as e:
            problems.append([name, str(e)])
            continue
        count += len(adds)
        problems += [[name, p] for p in tuning.addition_problems(adds, declared)]
        stale += [[where(a.path) if lv.kind == payload.ARTIFACT else f"{lv.name}/{a.path.name}", a.stamp[:12]]
                  for a in tuning.stale(adds, current)]
    if stale:
        ui.table(["addition", "written against"], stale)
        ui.warn(f"{len(stale)} addition(s) were written against an older source; re-tune them.")
    if problems:
        ui.table(["artifact", "problem"], problems)
        return 1
    if not stale:
        ui.ok(f"{count} host addition(s), all current.")
    return 0

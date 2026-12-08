#!/usr/bin/env python3
"""The cookr every grow-cookbook script runs: the installed `cookr` command.

cookr is not part of this repo. It lives in adtoolkit, in the cookbook group
`tools/development/cookbook/`: the command is the tool `cookr/`, and its code
is the engine (the group's `shared/cookbook_engine/`) and the three tools
whose subcommands it runs (`cookbook-recipes`, `cookbook-upkeep`,
`cookbook-skills`). adtoolkit's `./install`
puts the `cookr` command in `~/.local/bin`. The skill runs that command under
`$COOKR_PY`:

    $COOKR_PY -P <cookr> -p <repo> <command>

`<cookr>` is the command's path: `--cookr`, which every script that runs or
names cookr takes (run_gaps.py, stage_status.py, write_brief.py), else
`$COOKR_CMD`, else `cookr` on PATH (`command -v cookr`).

    $COOKR_PY cookr_command.py [--cookr PATH]

prints JSON `{"cookr", "version", "package"}`: the command's path, what
`--version` answers, and the folder holding the `cookbook_engine` package it
runs (null when the command is not laid out as adtoolkit lays it out, and
`$COOKR_PY` must import the engine from its own environment). Exits 2,
with one line on stderr, when there is no cookr command. Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ENV = "COOKR_CMD"
ENGINE = "cookbook_engine"      # the package of the cookbook group's shared/ that holds cookr's engine
TOOL = "cookr"                  # the tool's directory name in adtoolkit's tools/
KIT = "adscriptingkit"          # the package whose folder marks adtoolkit's kit root
# adtoolkit's tool layout (adscriptingkit/services/paths/tool_paths.py): at most
# MAX_GROUPING grouping folders lie between tools/ and a tool (tools/<cat>/<group>/
# <tool>, so cookr's own folder is one level deeper), and the walk for one never
# enters these folders
MAX_GROUPING = 2
PRUNED = frozenset({
    "bin", "lib", "skill", "hooks", "completions", "tests", "test", "fixtures",
    "shared", "external", "node_modules", "__pycache__", "build", "dist", "venv",
})
MISSING = ("no `cookr` command: adtoolkit's ./install puts it in ~/.local/bin (cookr lives in adtoolkit, "
           f"the command in tools/development/cookbook/cookr/); or name it with ${ENV}")


def find(given: str | os.PathLike | None = None) -> Path | None:
    """The cookr command: `given`, else $COOKR_CMD, else `cookr` on PATH; None
    when there is none. A path named by `given` or $COOKR_CMD is taken as
    written and made absolute (never resolved, so the line a brief carries
    names the path the owner named); one that does not exist fails where it
    is run, naming itself."""
    named = given or os.environ.get(ENV)
    if named:
        return Path(os.path.abspath(os.path.expanduser(named)))
    on_path = shutil.which("cookr")
    return Path(os.path.abspath(on_path)) if on_path else None


def use(given: str | os.PathLike | None) -> None:
    """Make a script's `--cookr` the command every later find() returns, in
    this process and the ones it starts: it becomes $COOKR_CMD, written
    absolute. Nothing changes when `given` is empty."""
    if given:
        os.environ[ENV] = str(find(given))


def _kit_root(command: Path) -> Path | None:
    """The adtoolkit kit root the command at `command` (resolved) runs from,
    by the command's own bootstrap (adscriptingkit/services/paths/bootstrap.py),
    in its order: the checkout or installed tree the command sits in (under its
    tools/, hooks/ or skills/), `<prefix>/lib/adtoolkit` for a command in
    `<prefix>/bin`, `<home>/.local/lib/adtoolkit` for a copy in a dot folder's
    `skills/`, then `~/.local/lib/adtoolkit`. The first that holds the kit's
    package is the one; None when none does."""
    candidates = []
    for above in command.parents:
        if (above / KIT / "__init__.py").is_file():
            if command.relative_to(above).parts[0] in ("tools", "hooks", "skills"):
                candidates.append(above)
            break
    if command.parent.name == "bin":
        candidates.append(command.parent.parent / "lib" / "adtoolkit")
    for above in command.parents:
        parts = command.relative_to(above).parts
        if len(parts) > 2 and parts[0].startswith(".") and parts[1] == "skills":
            candidates.append(above / ".local" / "lib" / "adtoolkit")
            break
    candidates.append(Path.home() / ".local" / "lib" / "adtoolkit")
    return next((root for root in candidates if (root / KIT / "__init__.py").is_file()), None)


class AmbiguousTool(LookupError):
    """More than one cookr tool under a kit's tools/ holds a VERSION: the
    command's own lookup (tool_paths.find_in_tools) raises AmbiguousToolPath
    there, so this one refuses too, naming every match."""


def _tool_under(root: Path) -> Path:
    """cookr's tool folder under the kit `root`: the one tool (a folder holding
    `tool.json`, below at most MAX_GROUPING grouping folders under `tools/`) named cookr that
    holds a VERSION, else `<root>/tools/cookr` when there is none
    (tool_paths._under_root). More than one raises AmbiguousTool, as the
    command's own lookup does."""
    tools = root / "tools"
    found, seen = [], set()
    for here, dirs, files in os.walk(tools, followlinks=True):
        real = os.path.realpath(here)
        if real in seen:
            dirs[:] = []
            continue
        seen.add(real)
        depth = len(Path(here).relative_to(tools).parts)
        if depth and "tool.json" in files:
            if Path(here).name == TOOL and (Path(here) / "VERSION").is_file():
                found.append(Path(here))
            dirs[:] = []
            continue
        if depth > MAX_GROUPING:
            dirs[:] = []
            continue
        dirs[:] = [d for d in dirs if d not in PRUNED and not d.startswith(".")]
    if len(found) > 1:
        listed = "\n  ".join(str(f) for f in sorted(found))
        raise AmbiguousTool(f"{TOOL}/VERSION is in more than one tool under {tools}; "
                            f"keep one and remove the others:\n  {listed}")
    return found[0] if found else tools / TOOL


def package_dir(command: str | os.PathLike) -> Path | None:
    """The folder holding the `cookbook_engine` package the command at
    `command` runs, as adtoolkit lays its kit out: the `shared/` of the
    cookbook group, beside the cookr tool folder (`<kit>/tools/development/
    cookbook/shared` for `<kit>/tools/development/cookbook/cookr/bin/cookr`,
    in a checkout and in the tree `./install` copies alike). The tool folder
    is the one above the command that is named cookr and holds a VERSION,
    else, for a command copied out of its tool (`~/.local/bin/cookr`), the
    cookr tool under the kit root the command's bootstrap picks
    (`<prefix>/lib/adtoolkit` for `<prefix>/bin`, else
    `~/.local/lib/adtoolkit`). It is the lookup the command's own
    `tool_paths.add_lib` makes (`group_shared`), so the engine found is the
    one the command runs. None when that folder holds no engine: the
    caller's python must then import it from its own environment. Raises
    AmbiguousTool when the kit holds more than one cookr tool, where the
    command itself fails."""
    here = Path(command).resolve()
    candidates = [above.parent / "shared" for above in here.parents
                  if above.name == TOOL and (above / "VERSION").is_file()][:1]
    root = _kit_root(here)
    if root is not None:
        candidates.append(_tool_under(root).parent / "shared")
    for shared in candidates:
        if shared.is_dir():
            return shared if (shared / ENGINE / "__init__.py").is_file() else None
    return None


def version(command: str | os.PathLike | None, python: str = sys.executable) -> str | None:
    """What `<command> --version` answers ("cookr 0.23.9" gives "0.23.9"),
    run under `python`; None when there is no command or it gives none."""
    if command is None:
        return None
    try:
        r = subprocess.run([python, str(command), "--version"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.search(r"\b(\d+(?:\.\d+)+)\b", r.stdout) if r.returncode == 0 else None
    return m.group(1) if m else None


def line(repo: str | os.PathLike, cookr_py: str, command: str | os.PathLike) -> str:
    """The exact cookr line a prompt or a brief carries."""
    return f"{cookr_py} -P {command} -p {repo}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cookr", help=f"the cookr command (default: ${ENV}, else `cookr` on PATH)")
    a = ap.parse_args(argv)
    command = find(a.cookr)
    if command is None:
        print(f"cookr_command.py: {MISSING}", file=sys.stderr)
        return 2
    try:
        lib = package_dir(command)
    except AmbiguousTool as e:
        print(f"cookr_command.py: {e}", file=sys.stderr)
        return 2
    print(json.dumps({"cookr": str(command), "version": version(command),
                      "package": str(lib) if lib else None}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

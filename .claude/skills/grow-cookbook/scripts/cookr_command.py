#!/usr/bin/env python3
"""The cookr every grow-cookbook script runs: the installed `cookr` command.

cookr is not part of this repo. It lives in adtoolkit: the command is
`tools/cookr/`, and its code is the engine (`lib/cookbook_engine/`) and the
three tools whose subcommands it runs (`tools/cookbook-recipes`,
`tools/cookbook-upkeep`, `tools/cookbook-skills`). adtoolkit's `./install`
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
ENGINE = "cookbook_engine"      # the package of adtoolkit's shared lib/ that holds cookr's engine
MISSING = ("no `cookr` command: adtoolkit's ./install puts it in ~/.local/bin (cookr lives in adtoolkit, "
           f"the command in tools/cookr/); or name it with ${ENV}")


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


def package_dir(command: str | os.PathLike) -> Path | None:
    """The folder holding the `cookbook_engine` package the command at
    `command` runs, as adtoolkit lays its kit out: the kit's shared `lib/`,
    three levels above the command in a checkout (`<checkout>/lib` for
    `<checkout>/tools/cookr/bin/cookr`; the tree `./install` copies has the
    same shape), or `<prefix>/lib/adtoolkit/lib` for the command installed to
    `<prefix>/bin` (`~/.local/lib/adtoolkit/lib`), or `~/.local/lib/adtoolkit/lib`
    for a copy of the command anywhere else. They are the places the command's
    own `_kit_root` tries, in its order, so the engine found is the one the
    command runs. None when none holds the engine: the caller's python must
    then import it from its own environment."""
    here = Path(command).resolve().parent
    candidates = []
    if here.parent.parent.name == "tools":
        candidates.append(here.parent.parent.parent / "lib")
    candidates.append(here.parent / "lib" / "adtoolkit" / "lib")
    candidates.append(Path.home() / ".local" / "lib" / "adtoolkit" / "lib")
    for lib in candidates:
        if (lib / ENGINE / "__init__.py").is_file():
            return lib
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
    lib = package_dir(command)
    print(json.dumps({"cookr": str(command), "version": version(command),
                      "package": str(lib) if lib else None}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

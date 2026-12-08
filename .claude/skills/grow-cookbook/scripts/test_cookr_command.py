"""cookr_command.package_dir: the folder holding `cookbook_engine`, the engine
the cookr command runs, in each layout adtoolkit gives its kit: the cookbook
group's `shared/`, beside the cookr tool (`tools/development/cookbook/`).

    python3 -m pytest .claude/skills/grow-cookbook/scripts -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import cookr_command  # noqa: E402

GROUP = ("tools", "development", "cookbook")      # where adtoolkit keeps the cookbook tools


def _command(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("")
    return path


def _engine(shared: Path) -> Path:
    (shared / "cookbook_engine").mkdir(parents=True)
    (shared / "cookbook_engine" / "__init__.py").write_text("")
    return shared


def _kit(root: Path, engine: bool = True) -> Path:
    """An adtoolkit kit at `root` (a checkout, or the tree ./install copies):
    the kit's package, the cookr tool in the cookbook group with its command,
    and, unless `engine` is false, the group's shared/ holding the engine.
    Returns the tool's command."""
    (root / "adscriptingkit").mkdir(parents=True)
    (root / "adscriptingkit" / "__init__.py").write_text("")
    tool = root.joinpath(*GROUP, "cookr")
    tool.mkdir(parents=True)
    (tool / "tool.json").write_text("{}")
    (tool / "VERSION").write_text("0.24.12\n")
    if engine:
        _engine(root.joinpath(*GROUP, "shared"))
    return _command(tool / "bin" / "cookr")


def test_a_checkout_holds_the_engine_in_the_groups_shared(tmp_path):
    kit = tmp_path / "adtoolkit"
    command = _kit(kit)
    assert cookr_command.package_dir(command) == kit.joinpath(*GROUP, "shared").resolve()


def test_an_installed_command_holds_the_engine_in_the_installed_kit(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))      # no kit installed at home
    prefix = tmp_path / ".local"
    kit = prefix / "lib" / "adtoolkit"
    inside = _kit(kit)
    shared = kit.joinpath(*GROUP, "shared").resolve()
    command = _command(prefix / "bin" / "cookr")      # ./install copies the command to <prefix>/bin
    assert cookr_command.package_dir(command) == shared
    # the copy of the command inside the installed tree has a checkout's shape
    assert cookr_command.package_dir(inside) == shared


def test_a_symlinked_command_is_followed_to_its_kit(tmp_path):
    kit = tmp_path / "adtoolkit"
    command = _kit(kit)
    (tmp_path / "bin").mkdir()
    link = tmp_path / "bin" / "cookr"
    link.symlink_to(command)
    assert cookr_command.package_dir(link) == kit.joinpath(*GROUP, "shared").resolve()


def test_a_copy_of_the_command_elsewhere_runs_the_engine_installed_at_home(tmp_path, monkeypatch):
    # the command's own bootstrap falls back to ~/.local/lib/adtoolkit, so a
    # copy outside ~/.local/bin runs, and the engine it runs is that one
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    home_kit = home / ".local" / "lib" / "adtoolkit"
    _kit(home_kit)
    command = _command(tmp_path / "opt" / "bin" / "cookr")
    assert cookr_command.package_dir(command) == home_kit.joinpath(*GROUP, "shared")
    # the kit beside the command comes first, as it does for the command
    beside = tmp_path / "opt" / "lib" / "adtoolkit"
    _kit(beside)
    assert cookr_command.package_dir(command) == beside.joinpath(*GROUP, "shared").resolve()


def test_two_cookr_tools_in_one_kit_are_refused_as_the_command_refuses(tmp_path, monkeypatch):
    # tool_paths.find_in_tools raises AmbiguousToolPath for two matches, so
    # the command fails there; the lookup names both instead of guessing
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    prefix = tmp_path / ".local"
    kit = prefix / "lib" / "adtoolkit"
    _kit(kit)
    stale = kit / "tools" / "other" / "cookr"
    stale.mkdir(parents=True)
    (stale / "tool.json").write_text("{}")
    (stale / "VERSION").write_text("0.1.0\n")
    command = _command(prefix / "bin" / "cookr")
    with pytest.raises(cookr_command.AmbiguousTool, match="more than one tool"):
        cookr_command.package_dir(command)
    assert cookr_command.main(["--cookr", str(command)]) == 2


def test_no_engine_in_any_place_is_none(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))      # no kit installed at home
    # a command alone
    alone = _command(tmp_path / "alone" / "bin" / "cookr")
    assert cookr_command.package_dir(alone) is None
    # a kit whose cookbook group has no shared engine: the tool's own lib/
    # (the `cookr` package, which is only the front) does not count
    kit = tmp_path / "adtoolkit"
    front = _kit(kit, engine=False)
    (front.parent.parent / "lib" / "cookr").mkdir(parents=True)
    assert cookr_command.package_dir(front) is None
    # nor the layouts that used to answer: the kit's own lib/ (before the
    # engine moved into the cookbook group's shared/), and `_cookr_pkg/`,
    # where the installer this repo once had put the package
    _engine(kit / "lib")
    assert cookr_command.package_dir(front) is None
    old = _command(tmp_path / "old" / "bin" / "cookr")
    (tmp_path / "old" / "bin" / "_cookr_pkg" / "cookr").mkdir(parents=True)
    assert cookr_command.package_dir(old) is None
    # a folder named cookbook_engine that is no package does not count
    shared = kit.joinpath(*GROUP, "shared")
    (shared / "cookbook_engine").mkdir(parents=True)
    assert cookr_command.package_dir(front) is None


def test_an_installed_kit_whose_engine_is_no_package_is_none(tmp_path, monkeypatch):
    # the bin fallback (<prefix>/lib/adtoolkit, found by _kit_root and
    # _tool_under) is held to the same rule as a checkout: a cookbook_engine
    # folder with no __init__.py is no engine
    monkeypatch.setenv("HOME", str(tmp_path / "home"))      # no kit installed at home
    prefix = tmp_path / ".local"
    kit = prefix / "lib" / "adtoolkit"
    _kit(kit, engine=False)
    (kit.joinpath(*GROUP, "shared") / "cookbook_engine").mkdir(parents=True)
    command = _command(prefix / "bin" / "cookr")      # a copy out of its tool
    assert cookr_command.package_dir(command) is None

"""cookr_command.package_dir: the folder holding `cookbook_engine`, the engine
the cookr command runs, in each layout adtoolkit gives its kit.

    python3 -m pytest .claude/skills/grow-cookbook/scripts -q
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import cookr_command  # noqa: E402


def _command(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("")
    return path


def _engine(lib: Path) -> Path:
    (lib / "cookbook_engine").mkdir(parents=True)
    (lib / "cookbook_engine" / "__init__.py").write_text("")
    return lib


def test_a_checkout_holds_the_engine_in_the_kits_lib(tmp_path):
    kit = tmp_path / "adtoolkit"
    lib = _engine(kit / "lib")
    command = _command(kit / "tools" / "cookr" / "bin" / "cookr")
    assert cookr_command.package_dir(command) == lib.resolve()


def test_an_installed_command_holds_the_engine_in_the_installed_kit(tmp_path):
    prefix = tmp_path / ".local"
    lib = _engine(prefix / "lib" / "adtoolkit" / "lib")
    command = _command(prefix / "bin" / "cookr")
    assert cookr_command.package_dir(command) == lib.resolve()
    # the copy of the command inside the installed tree has a checkout's shape
    inside = _command(prefix / "lib" / "adtoolkit" / "tools" / "cookr" / "bin" / "cookr")
    assert cookr_command.package_dir(inside) == lib.resolve()


def test_a_symlinked_command_is_followed_to_its_kit(tmp_path):
    kit = tmp_path / "adtoolkit"
    lib = _engine(kit / "lib")
    command = _command(kit / "tools" / "cookr" / "bin" / "cookr")
    (tmp_path / "bin").mkdir()
    link = tmp_path / "bin" / "cookr"
    link.symlink_to(command)
    assert cookr_command.package_dir(link) == lib.resolve()


def test_a_copy_of_the_command_elsewhere_runs_the_engine_installed_at_home(tmp_path, monkeypatch):
    # the command's own _kit_root falls back to ~/.local/lib/adtoolkit, so a
    # copy outside ~/.local/bin runs, and the engine it runs is that one
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    lib = _engine(home / ".local" / "lib" / "adtoolkit" / "lib")
    command = _command(tmp_path / "opt" / "bin" / "cookr")
    assert cookr_command.package_dir(command) == lib
    # the kit beside the command comes first, as it does for the command
    beside = _engine(tmp_path / "opt" / "lib" / "adtoolkit" / "lib")
    assert cookr_command.package_dir(command) == beside.resolve()


def test_no_engine_in_any_place_is_none(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))      # no kit installed at home
    # a command alone, and one beside the layouts that used to answer: the
    # tool's own lib/ (the `cookr` package, which is only the front now) and
    # `_cookr_pkg/`, where the installer this repo once had put the package
    alone = _command(tmp_path / "alone" / "bin" / "cookr")
    assert cookr_command.package_dir(alone) is None
    kit = tmp_path / "adtoolkit"
    front = _command(kit / "tools" / "cookr" / "bin" / "cookr")
    (kit / "tools" / "cookr" / "lib" / "cookr").mkdir(parents=True)
    assert cookr_command.package_dir(front) is None
    old = _command(tmp_path / "old" / "bin" / "cookr")
    (tmp_path / "old" / "bin" / "_cookr_pkg" / "cookr").mkdir(parents=True)
    assert cookr_command.package_dir(old) is None
    # a folder named cookbook_engine that is no package does not count
    (tmp_path / "alone" / "lib" / "adtoolkit" / "lib" / "cookbook_engine").mkdir(parents=True)
    assert cookr_command.package_dir(alone) is None

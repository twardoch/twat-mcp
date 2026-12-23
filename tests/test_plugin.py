# this_file: tests/test_plugin.py
"""The contract the twat host relies on: a module entry point with ``main``."""

from importlib.metadata import entry_points
from types import ModuleType

import pytest

import twat_mcp


def test_entry_point_when_loaded_then_module_with_callable_main() -> None:
    (entry_point,) = entry_points(group="twat.plugins", name="mcp")
    plugin = entry_point.load()
    assert isinstance(plugin, ModuleType), "the twat host ignores non-modules"
    assert plugin is twat_mcp
    assert callable(plugin.main)


@pytest.mark.parametrize("verb", ["version", "info"])
def test_main_when_verb_given_then_prints_version(
    verb: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.argv", ["twat-mcp", verb])
    twat_mcp.main()
    assert twat_mcp.__version__ in capsys.readouterr().out

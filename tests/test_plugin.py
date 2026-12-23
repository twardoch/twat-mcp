# this_file: tests/test_plugin.py
"""The contract the twat host relies on: a module entry point with ``main``."""

from importlib.metadata import entry_points

import pytest

import twat_mcp


@pytest.mark.parametrize("verb", ["version", "info"])
def test_plugin_when_loaded_then_main_prints_version(
    verb: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    (entry_point,) = entry_points(group="twat.plugins", name="mcp")
    plugin = entry_point.load()
    assert plugin is twat_mcp
    monkeypatch.setattr("sys.argv", ["twat-mcp", verb, "--verbose=false"])
    plugin.main()
    assert twat_mcp.__version__ in capsys.readouterr().out


def test_main_validates_before_dispatch(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[tuple[str, bool]] = []

    def probe(path: str, *, flag: bool = True) -> None:
        calls.append((path, flag))

    monkeypatch.setitem(twat_mcp._commands, "probe", probe)
    command = ["twat-mcp", "probe", "2024_01", "--flag=false"]
    monkeypatch.setattr("sys.argv", [*command, "--unknown"])
    with pytest.raises(SystemExit) as error:
        twat_mcp.main()
    assert error.value.code == 2
    monkeypatch.setattr("sys.argv", [*command, "--help"])
    twat_mcp.main()
    assert not calls
    monkeypatch.setattr("sys.argv", command)
    twat_mcp.main()
    assert len(calls) == 1
    path, flag = calls[0]
    assert path == "2024_01" and flag is False

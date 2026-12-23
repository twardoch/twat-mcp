# this_file: tests/test_package.py
"""Package level checks."""

from importlib.metadata import version

from twat_mcp import __version__


def test_version_when_installed_then_known() -> None:
    assert __version__ and __version__ == version("twat-mcp")

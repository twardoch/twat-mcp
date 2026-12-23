# this_file: tests/test_package.py
"""Package level checks."""

import twat_mcp


def test_version_when_installed_then_known() -> None:
    assert twat_mcp.__version__ != "0.0.0+unknown", "version file was not built"

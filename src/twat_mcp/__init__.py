# this_file: src/twat_mcp/__init__.py
"""Placeholder Model Context Protocol (MCP) plugin for twat."""

from functools import partial

from twat.common.cli import run_cli

try:
    from twat_mcp.__version__ import __version__
except ImportError:  # source tree without a generated version file
    __version__ = "0.0.0+unknown"

__all__ = ["__version__", "main"]


def _version() -> str:
    """Print the installed twat-mcp version."""
    return __version__


def _info() -> dict[str, str]:
    """Show the package name, version and status."""
    return {
        "package": "twat-mcp",
        "version": __version__,
        "status": "placeholder: no MCP server or client is implemented yet",
    }


_commands = {"version": _version, "info": _info}
main = partial(run_cli, _commands, name="twat-mcp")
cmd_version = partial(run_cli, _version, name="twat-mcp-version")
cmd_info = partial(run_cli, _info, name="twat-mcp-info")

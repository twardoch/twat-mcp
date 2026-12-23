# this_file: src/twat_mcp/__init__.py
"""Placeholder Model Context Protocol (MCP) plugin for twat.

The package reserves the ``twat mcp`` plugin name. It does not yet provide an
MCP server or client.
"""

try:
    from twat_mcp.__version__ import __version__
except ImportError:  # source tree without a generated version file
    __version__ = "0.0.0+unknown"

__all__ = ["__version__", "main"]


def main() -> None:
    """Run the command line interface. Called by ``twat mcp``."""
    from twat_mcp.__main__ import main as cli_main  # noqa: PLC0415

    cli_main()

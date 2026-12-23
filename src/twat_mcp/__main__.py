# this_file: src/twat_mcp/__main__.py
"""Fire command line interface for twat-mcp."""

import fire

from twat_mcp import __version__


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


def cmd_version() -> None:
    """Entry point: twat-mcp-version."""
    fire.Fire(_version, name="twat-mcp-version")


def cmd_info() -> None:
    """Entry point: twat-mcp-info."""
    fire.Fire(_info, name="twat-mcp-info")


def main() -> None:
    """Fire dispatcher for twat-mcp."""
    fire.Fire({"version": _version, "info": _info}, name="twat-mcp")


if __name__ == "__main__":
    main()

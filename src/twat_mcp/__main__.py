# this_file: src/twat_mcp/__main__.py
"""Entry points for python -m twat_mcp and the console scripts."""

from twat_mcp import cmd_info, cmd_version, main

__all__ = ["cmd_info", "cmd_version", "main"]

if __name__ == "__main__":
    main()

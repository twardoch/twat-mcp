# Changelog

## [3.0.0]

### Changed

- Require Python 3.12 or later.
- Require `twat>=3.0.0`. All commands now reject unknown, repeated and abbreviated options before dispatch. Use `--verbose` or `--verbose=false`. Help never runs the command.
- The `twat.plugins` entry point now names the `twat_mcp` module, which the twat host can load.
- Release through PyPI trusted publishing.

### Added

- `twat-mcp` command with `version` and `info` verbs, and the `all` extra.

### Removed

- `TwatMcpPlugin` placeholder class, the empty `mcp_search` module and the unused `mcp` and `mcp-openapi-proxy` dependencies.

### Fixed

- Importing the package raised `NameError`.
- Releases require both the wheel and source archive filenames to match the tag.

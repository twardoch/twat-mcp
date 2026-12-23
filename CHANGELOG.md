# Changelog

## [3.0.0]

### Changed

- Require Python 3.12 or later.
- The `twat.plugins` entry point now names the `twat_mcp` module, which the twat host can load.
- Release through PyPI trusted publishing.

### Added

- `twat-mcp` command with `version` and `info` verbs, and the `all` extra.

### Removed

- `TwatMcpPlugin` placeholder class, the empty `mcp_search` module and the unused `mcp` and `mcp-openapi-proxy` dependencies.

### Fixed

- Importing the package raised `NameError`.

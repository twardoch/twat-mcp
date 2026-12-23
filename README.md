# twat-mcp

This plugin reserves `twat mcp` and reports its version and status. It has no [Model Context Protocol](https://modelcontextprotocol.io/) server or client yet.

## Installation

Requires Python 3.12+ and [twat](https://pypi.org/project/twat/) 3.0.0+.

```bash
uv pip install twat-mcp
```

## Usage

```bash
twat-mcp version    # installed version
twat-mcp info       # name, version and status
twat mcp info       # the same, through the twat dispatcher
python -m twat_mcp info --help  # show help without running info
```

`twat-mcp-version` and `twat-mcp-info` also work directly. Use full option names such as `--verbose` for tracebacks.

```python
import twat

print(twat.mcp.__version__)
```

## Development

```bash
uvx hatch test
uvx ruff check --no-fix src tests
uvx ruff format --check src tests
uv build
```

Releases are cut from `vMAJOR.MINOR.PATCH` git tags, see `publish.sh`.

## License

MIT

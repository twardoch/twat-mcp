# twat-mcp

Placeholder plugin that reserves the `mcp` name in the [twat](https://pypi.org/project/twat/) collection.

**It does not implement a [Model Context Protocol](https://modelcontextprotocol.io/) server or client yet.** Installing it gives you the plugin registration and two informational commands.

## Installation

Requires Python 3.12 or later.

```bash
uv pip install twat-mcp
```

## Usage

```bash
twat-mcp version    # installed version
twat-mcp info       # name, version and status
twat mcp info       # the same, through the twat dispatcher
```

`twat-mcp-version` and `twat-mcp-info` are shortcuts for the two verbs.

From Python:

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

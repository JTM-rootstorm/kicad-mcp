# MCP Client Configuration Examples

## Generic stdio MCP config

Adjust paths for your machine.

```json
{
  "mcpServers": {
    "kicad10": {
      "command": "/path/to/kicad10-mcp/.venv/bin/kicad10-mcp",
      "args": [
        "--mode", "attach",
        "--workspace-root", "/path/to/kicad-project"
      ],
      "env": {
        "PYTHONUNBUFFERED": "1"
      }
    }
  }
}
```

## Explicit socket

```json
{
  "mcpServers": {
    "kicad10": {
      "command": "/path/to/kicad10-mcp/.venv/bin/kicad10-mcp",
      "args": [
        "--mode", "attach",
        "--socket", "/tmp/kicad/api.sock",
        "--workspace-root", "/path/to/kicad-project"
      ]
    }
  }
}
```

## CLI-only mode

```json
{
  "mcpServers": {
    "kicad10-cli": {
      "command": "/path/to/kicad10-mcp/.venv/bin/kicad10-mcp",
      "args": [
        "--mode", "cli-only",
        "--workspace-root", "/path/to/kicad-project"
      ]
    }
  }
}
```

## Mutation-enabled dev profile

Use only on a temp branch or disposable copy.

```json
{
  "mcpServers": {
    "kicad10-mutate": {
      "command": "/path/to/kicad10-mcp/.venv/bin/kicad10-mcp",
      "args": [
        "--mode", "attach",
        "--workspace-root", "/path/to/kicad-project",
        "--allow-mutations"
      ]
    }
  }
}
```

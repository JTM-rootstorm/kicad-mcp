# Architecture

## Overview

The harness is a local MCP server that mediates between an LLM/Codex client and KiCad 10.

```text
MCP client / Codex
        |
        | stdio MCP
        v
kicad10-mcp Python server
        |                         \
        | KiCad IPC via kipy       \ no-shell subprocess
        v                          v
Running KiCad 10 GUI          kicad-cli
        |                          |
        v                          v
Open PCB/project            DRC/ERC/exports/reports
```

## Main modules

```text
src/kicad_mcp/server.py
```

Creates the FastMCP server, parses runtime config, registers tools, and runs stdio transport.

```text
src/kicad_mcp/session.py
```

Owns the active KiCad client, handle registry, retry policy, and attachment lifecycle.

```text
src/kicad_mcp/kicad_attach.py
```

Finds sockets/tokens and connects to the running KiCad GUI.

```text
src/kicad_mcp/cli.py
```

Wraps `kicad-cli` safely: no shell, allowlisted subcommands, workspace-bound paths, structured results.

```text
src/kicad_mcp/discovery/
```

Reflects installed `kipy` modules and `kicad-cli --help` to generate coverage manifests.

```text
src/kicad_mcp/tools/
```

Curated MCP tool groups.

```text
src/kicad_mcp/serializers/
```

Handle and JSON serialization helpers.

```text
src/kicad_mcp/safety/
```

Path allowlists, mutation gates, backups, and optional git diff snapshots.

## Runtime modes

### attach

Default full mode. Requires a running KiCad GUI instance.

```bash
kicad10-mcp --mode attach --workspace-root /path/to/project
```

### cli-only

Does not require KiCad GUI. Only exposes safe CLI tools and API discovery that does not require an active IPC connection.

```bash
kicad10-mcp --mode cli-only --workspace-root /path/to/project
```

### gui-launch, optional

May launch KiCad GUI and wait for socket discovery. This is optional because GUI lifecycle behavior differs by desktop environment.

## Handle model

MCP JSON cannot pass live Python objects. The server must maintain a handle registry:

```text
session:default
kicad:client
board:active
project:active
document:<id>
item:<kiid-or-generated-id>
commit:<uuid>
selection:current
```

Tools return handles plus summaries:

```json
{
  "ok": true,
  "handle": "board:active",
  "type": "Board",
  "summary": {
    "title": "carrier-board",
    "item_count": 418,
    "footprint_count": 83
  }
}
```

## Pagination

Large board listings must be paginated:

```json
{
  "limit": 100,
  "cursor": null
}
```

Return:

```json
{
  "items": [],
  "next_cursor": "...",
  "count": 100,
  "has_more": true
}
```

## Structured result envelope

Every tool should return a predictable envelope:

```json
{
  "ok": true,
  "data": {}
}
```

or:

```json
{
  "ok": false,
  "error_code": "KICAD_BUSY_TIMEOUT",
  "message": "KiCad did not respond before timeout; the GUI may be busy or modal.",
  "retryable": true,
  "details": {}
}
```

## Retry policy

Default:

- timeout per IPC call: 2000 ms
- retry count: 2
- backoff: 250 ms, 750 ms

Never retry mutating operations unless the operation is explicitly known to be idempotent.

## Version compatibility

At attach time:

1. Call `check_version()` if available.
2. Call `get_api_version()` if available.
3. Report mismatch, but allow `--allow-version-mismatch` for development.

## Future KiCad 11 seam

Keep the design clean enough to add:

```bash
kicad10-mcp --mode headless --project file.kicad_pro
```

later, but do not implement KiCad 11 headless in this sprint.

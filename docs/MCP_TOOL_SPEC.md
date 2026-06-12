# MCP Tool Specification

Tool names should use the `kicad.*` namespace.

## Standard envelope

All tools return:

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
  "error_code": "...",
  "message": "...",
  "retryable": false,
  "details": {}
}
```

## Session tools

### `kicad.session_status`

Returns server mode, workspace root, mutation mode, KiCad connection status, socket path, version status, and active handles.

Input:

```json
{}
```

### `kicad.attach`

Attach to running KiCad GUI.

Input:

```json
{
  "socket_path": null,
  "token": null,
  "timeout_ms": 2000,
  "allow_version_mismatch": false
}
```

### `kicad.detach`

Close the current IPC client connection. Does not close KiCad GUI.

### `kicad.check_version`

Calls `KiCad.check_version()` if available.

### `kicad.get_api_version`

Calls `KiCad.get_api_version()` if available.

### `kicad.get_open_documents`

Calls `KiCad.get_open_documents(doc_type)` if available. Must handle unsupported doc types cleanly.

Input:

```json
{
  "doc_type": 0
}
```

### `kicad.get_binary_path`

Calls `KiCad.get_kicad_binary_path(binary_name)` if available.

Input:

```json
{
  "binary_name": "kicad-cli"
}
```

### `kicad.discover_api`

Runs the runtime `kipy` reflection pass and returns manifest summary.

### `kicad.api_coverage_report`

Returns the current API coverage table and uncovered symbols.

## Board tools

### `kicad.board_summary`

Returns summary of active board.

Input:

```json
{}
```

Expected output fields:

```json
{
  "board_handle": "board:active",
  "title": "...",
  "footprint_count": 0,
  "track_count": 0,
  "via_count": 0,
  "zone_count": 0,
  "net_count": 0,
  "layers": []
}
```

### `kicad.board_get_as_string`

Returns board string representation if exposed by installed API. Should support truncation.

Input:

```json
{
  "max_chars": 12000
}
```

### `kicad.board_list_items`

List board items with pagination and optional type filters.

Input:

```json
{
  "item_type": null,
  "limit": 100,
  "cursor": null
}
```

### `kicad.board_list_footprints`

Input:

```json
{
  "limit": 100,
  "cursor": null,
  "include_pads": false
}
```

### `kicad.board_list_tracks`

Input:

```json
{
  "limit": 100,
  "cursor": null,
  "net": null,
  "layer": null
}
```

### `kicad.board_list_vias`

Input:

```json
{
  "limit": 100,
  "cursor": null,
  "net": null
}
```

### `kicad.board_list_zones`

Input:

```json
{
  "limit": 100,
  "cursor": null,
  "net": null,
  "layer": null
}
```

### `kicad.board_list_nets`

Input:

```json
{}
```

### `kicad.board_get_stackup`

Return stackup/layers if exposed by installed API.

### `kicad.board_get_design_rules`

Return design rules if exposed by installed API.

### `kicad.board_get_custom_design_rules`

Return custom design rules text/string if exposed by installed API.

## Board mutation tools

All mutation tools require:

```json
{
  "confirm_mutation": true
}
```

Dangerous tools additionally require:

```json
{
  "confirm_dangerous": true
}
```

### `kicad.board_create_items`

Create board items from serialized IPC-compatible payloads.

### `kicad.board_update_items`

Update board items from serialized IPC-compatible payloads.

### `kicad.board_remove_items`

Dangerous. Remove board items by handle/KIID.

### `kicad.board_refill_zones`

Refill zones if exposed by API.

### `kicad.board_save`

Save active board after creating backup.

Input:

```json
{
  "confirm_mutation": true,
  "create_backup": true
}
```

## CLI tools

### `kicad.cli_discover`

Recursively discovers `kicad-cli` commands and writes manifest.

### `kicad.cli_run_safe`

Low-level allowlisted `kicad-cli` runner.

Input:

```json
{
  "args": ["pcb", "drc", "board.kicad_pcb"],
  "timeout_sec": 120,
  "output_expected": false
}
```

Rules:

- No shell.
- First executable is always resolved `kicad-cli`.
- Args cannot contain shell control operators.
- Input/output paths must resolve inside workspace unless allowed by config.
- Unknown commands are denied unless `--unsafe-allow-unknown-cli` was set.

### `kicad.pcb_drc`

Run PCB DRC via CLI.

Input:

```json
{
  "board_file": "path/to/board.kicad_pcb",
  "output_file": "outputs/drc.json",
  "format": "json"
}
```

### `kicad.sch_erc`

Run schematic ERC via CLI.

### Export tools

Required:

- `kicad.export_gerbers`
- `kicad.export_drill`
- `kicad.export_pdf`
- `kicad.export_svg`
- `kicad.export_step`
- `kicad.export_position`
- `kicad.export_bom`
- `kicad.export_netlist`

Each export tool should be a curated wrapper over `kicad-cli` with safe defaults and explicit output paths.

## Generic/reflection tools

### `kicad.describe_handle`

Input:

```json
{
  "handle": "board:active"
}
```

### `kicad.call_method`

Input:

```json
{
  "handle": "board:active",
  "method": "get_tracks",
  "args": [],
  "kwargs": {},
  "confirm_mutation": false,
  "confirm_dangerous": false
}
```

Read-only method calls are allowed when the symbol is known/read-only. Unknown or mutating methods require explicit gates.

### `kicad.get_property`

Input:

```json
{
  "handle": "item:...",
  "property": "layer"
}
```

### `kicad.set_property`

Mutation-gated.

### `kicad.enum_values`

Return enum/class constants discovered in `kipy` modules.

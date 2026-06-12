# API Coverage Strategy

The user asked for **every possible function covered if it is exposed in the API**.

Because KiCad 10 IPC and `kicad-python` are still evolving, the correct strategy is not a static list. The server must perform runtime reflection against the installed package.

## Public symbol discovery

Inspect these modules when present:

```python
import kipy
import kipy.board
import kipy.board_types
import kipy.common_types
import kipy.geometry
import kipy.kicad
import kipy.project
import kipy.errors
```

Also detect optional/renamed modules:

```python
kipy.util
kipy.utilities
kipy.schematic
kipy.schematic_types
```

## Symbol classification

For each public symbol:

```json
{
  "module": "kipy.board",
  "qualname": "Board.get_tracks",
  "kind": "method",
  "status": "curated",
  "mutation_risk": "read_only",
  "tool": "kicad.board_list_tracks",
  "reason": null
}
```

Statuses:

- `curated`: covered by a hand-written high-quality MCP tool
- `generated`: covered by generic wrapper and manifest
- `property`: covered by `get_property` / `set_property` if safe
- `enum`: covered by `enum_values`
- `dataclass_or_type`: serialized and constructible where practical
- `blocked_mutation`: mutating call blocked unless safety gates are enabled
- `blocked_kicad10_limitation`: not available in KiCad 10 IPC, use CLI or skip
- `skipped_private_or_unsupported`: intentionally skipped with explanation

## Required generated files

```text
docs/generated/API_COVERAGE.md
docs/generated/CLI_COVERAGE.md
src/kicad_mcp/generated/kipy_manifest.json
src/kicad_mcp/generated/cli_manifest.json
```

## Coverage command

Implement:

```bash
python -m kicad_mcp.discovery.coverage --fail-on-uncovered-public-api
```

The command should:

1. import available `kipy` modules
2. enumerate public symbols
3. compare against curated mapping
4. determine generic coverage
5. write reports
6. exit non-zero if uncovered public symbols remain

## Curated mapping

Maintain a mapping file:

```text
src/kicad_mcp/discovery/curated_map.py
```

Example:

```python
CURATED_SYMBOLS = {
    "kipy.KiCad.check_version": "kicad.check_version",
    "kipy.KiCad.get_api_version": "kicad.get_api_version",
    "kipy.KiCad.get_board": "kicad.board_summary",
    "kipy.board.Board.get_tracks": "kicad.board_list_tracks",
}
```

## Generic wrapper generation

For public methods not curated:

- expose through `kicad.call_method`
- include method signature when inspectable
- include docstring summary when available
- mark mutation risk by name heuristics plus manual override

Mutation-risk heuristic:

```text
Names starting with or containing:
set, create, add, update, remove, delete, save, import, refill, revert, close
```

These are mutation-risk by default.

## Constructor support

Some `kipy` types may be data wrappers needed to create board items. Do not attempt full constructor coverage first. Instead:

1. serialize objects returned by KiCad
2. allow raw dict payloads for curated create/update tools
3. generate constructor docs where signatures are inspectable
4. add manual constructors only for common board item types after tests exist

## KiCad 10 limitations

When a feature is absent from KiCad 10 IPC but available through CLI, mark:

```text
blocked_kicad10_limitation -> covered_by_cli:<tool-name>
```

For example:

```text
plot/export -> blocked_kicad10_limitation -> kicad.export_pdf/kicad.export_gerbers/etc.
```

## No silent failure

The coverage report is the contract. If Codex cannot implement a symbol, it must leave a reason trail in the report. Invisible API surface is a bug.

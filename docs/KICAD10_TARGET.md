# KiCad 10 Target Notes

## Target version

This sprint targets **KiCad 10.x on Gentoo**, specifically the user's already-installed local KiCad package.

Do not require:

- KiCad 11
- a custom Gentoo overlay
- `kicad-cli api-server`
- headless KiCad IPC

## IPC mode

KiCad 9/10 IPC communicates with a **running KiCad GUI instance**. The MCP server should attach to the live GUI instance using the socket exposed by KiCad.

Socket resolution order:

1. CLI option `--socket`
2. Environment variable `KICAD_API_SOCKET`
3. Auto-discovery in the system temp directory

Token resolution order:

1. CLI option `--token`
2. Environment variable `KICAD_API_TOKEN`
3. None, if the installed `kipy` client allows it

## Single instance recommendation

During development, run one KiCad instance at a time. Multiple KiCad instances can produce multiple sockets. If multiple candidate sockets exist and no explicit socket was given, the MCP server must refuse to guess.

## Export/plotting limitation

KiCad 9/10 IPC does not expose plotting/export through IPC. For KiCad 10, all output generation must use `kicad-cli`.

Examples of CLI-backed functionality:

- PCB DRC
- schematic ERC
- Gerber export
- drill export
- PDF export
- SVG export
- STEP/3D export
- position file export
- BOM export if supported by local KiCad CLI
- netlist export

## API breadth

KiCad 10's IPC API is still developing. The harness must not assume a fixed list of capabilities. It must introspect the installed `kipy` package and generate a coverage report.

## Synchronous behavior

KiCad is a GUI application and IPC calls are handled synchronously with the GUI event system. The harness needs:

- timeouts
- retries for retryable busy cases
- structured error returns
- clear messages when KiCad is blocked by a modal dialog or long operation

## Out of scope for this sprint

- KiCad 11 headless mode
- replacing KiCad's own file parser
- directly editing `.kicad_pcb` text files as the primary method
- external autorouting
- full schematic editing through IPC unless exposed by the installed API
- SWIG `pcbnew` as the primary implementation path

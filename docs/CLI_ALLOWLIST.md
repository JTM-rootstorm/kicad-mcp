# KiCad CLI Allowlist

The implementation should discover commands from local `kicad-cli --help`, but this list defines the initial known-safe intent.

## Top-level groups

- `version`
- `pcb`
- `sch`
- `fp`
- `sym`
- `gerber`
- `jobset`, if present in local KiCad 10 build

## PCB commands

Expected useful commands:

- `pcb drc`
- `pcb export gerbers`
- `pcb export drill`
- `pcb export pdf`
- `pcb export svg`
- `pcb export step`
- `pcb export pos`
- `pcb export dxf`
- `pcb export ipc2581`
- `pcb export ipcd356`
- `pcb export odb`

## Schematic commands

Expected useful commands:

- `sch erc`
- `sch export pdf`
- `sch export svg`
- `sch export netlist`
- `sch export bom`, if present in local KiCad 10 build

## Known non-functional in KiCad 10

- `pcb export hpgl`
- `sch export hpgl`

Mark these as discovered but blocked/non-functional if they appear.

## Safety policy

Discovery may find additional local commands. They are not automatically safe. Each discovered command should get a manifest entry:

```json
{
  "command": ["pcb", "export", "pdf"],
  "status": "allowed",
  "reason": "read-only export to workspace output path"
}
```

or:

```json
{
  "command": ["pcb", "export", "hpgl"],
  "status": "blocked",
  "reason": "documented non-functional in KiCad 10"
}
```

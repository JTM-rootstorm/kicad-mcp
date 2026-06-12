# Security and Mutation Model

This MCP server gives an LLM access to PCB design tooling. Treat that like handing a raccoon a hot-air rework station: useful, but never unsupervised. 🦝🔥

## Filesystem safety

All filesystem operations require a configured workspace root:

```bash
kicad10-mcp --workspace-root /path/to/project
```

Path rules:

1. Resolve all user-provided paths using `Path.resolve()`.
2. Reject paths outside the workspace root.
3. Reject symlink escapes.
4. Do not overwrite files unless the tool explicitly allows overwrite and the call confirms it.
5. Place generated outputs under `outputs/` by default.

## CLI safety

`kicad-cli` execution rules:

- Use `subprocess.run([...], shell=False)`.
- Resolve the `kicad-cli` binary once.
- Do not pass user strings through a shell.
- Reject shell control characters in args as belt-and-suspenders defense.
- Allowlist top-level command groups and subcommands discovered from local `kicad-cli --help`.
- Deny unknown commands unless server was started with `--unsafe-allow-unknown-cli`.

## Mutation safety

Default:

```text
allow_mutations = false
```

Server startup can enable mutations:

```bash
kicad10-mcp --allow-mutations --workspace-root /path/to/project
```

Each mutating MCP call must also include:

```json
{
  "confirm_mutation": true
}
```

Dangerous operations require:

```json
{
  "confirm_dangerous": true
}
```

## Dangerous operations

Dangerous:

- remove/delete board items
- save/revert
- overwrite output files
- change enabled layers
- set design rules
- import netlists
- any generated/reflection call classified as mutating

## Backups

Before `board_save`:

1. Determine active board path if exposed.
2. Verify it is inside workspace root.
3. Copy to:

```text
.backups/kicad10-mcp/<timestamp>/<filename>.bak
```

4. Then save.

If the board path cannot be determined, require `confirm_dangerous=true` and return a warning.

## Git diff snapshots

If `.git/` exists:

- before mutation: `git diff --stat`
- after mutation: `git diff --stat`
- optionally `git diff -- path`

Never fail a KiCad operation just because git is unavailable.

## Generic reflection safety

`kicad.call_method` must consult the generated manifest.

Read-only calls:

- allowed when known read-only

Mutation-risk calls:

- require server `--allow-mutations`
- require `confirm_mutation=true`

Unknown calls:

- default deny
- allow only with explicit `--allow-unknown-reflection-calls`

## Network safety

This server should default to stdio only. Do not open HTTP/SSE/streamable transports unless explicitly configured.

## Logging

Log:

- attach/detach
- socket used
- KiCad API version
- CLI commands and exit codes
- mutation attempts
- backups created
- denied operations

Never log large board dumps by default.

# Gentoo + KiCad 10 Setup

This sprint assumes KiCad 10 is already installed.

## Verify KiCad

```bash
kicad --version
kicad-cli version
```

## Verify Python

Use Python 3.11+.

```bash
python --version
```

## Create dev environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip wheel setuptools
pip install -e '.[dev]'
```

If the `kicad-python` wheel has issues on Gentoo, try installing its lower-level dependencies first:

```bash
pip install protobuf pynng
pip install kicad-python
```

## KiCad GUI preparation

1. Launch KiCad 10.
2. Open the target project.
3. Open PCB Editor for the board you want the MCP harness to inspect/edit.
4. Ensure the IPC API / plugin API is enabled in KiCad preferences if your build requires it.
5. During development, run only one KiCad instance unless passing an explicit socket path.

## Socket discovery

If KiCad launches the MCP server as a plugin, it should provide:

```bash
echo "$KICAD_API_SOCKET"
echo "$KICAD_API_TOKEN"
```

For standalone development, the server will search the system temp directory for `api.sock` style candidates.

Manual override:

```bash
kicad10-mcp --mode attach --socket /path/to/api.sock --workspace-root /path/to/project
```

## MCP development run

```bash
kicad10-mcp --mode attach --workspace-root /path/to/project
```

For CLI-only testing:

```bash
kicad10-mcp --mode cli-only --workspace-root /path/to/project
```

## Troubleshooting

### `KICAD_SOCKET_NOT_FOUND`

- Confirm KiCad GUI is running.
- Confirm a project/PCB editor is open.
- Confirm the IPC API/plugin system is enabled.
- Try launching the MCP from within a KiCad plugin context, or pass `--socket` manually.

### `KICAD_SOCKET_AMBIGUOUS`

- Close extra KiCad instances.
- Pass `--socket` explicitly.

### `KICAD_BUSY_TIMEOUT`

- Close modal dialogs in KiCad.
- Wait for KiCad to finish long operations.
- Increase timeout with `--timeout-ms`.

### `kicad-python` mismatch

- Ensure `kicad-python` version matches or supports your installed KiCad.
- Run `kicad.check_version` and inspect returned details.
- For development only, use `--allow-version-mismatch`.

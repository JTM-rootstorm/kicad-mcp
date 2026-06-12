# Acceptance Gates

Codex should not consider the sprint complete until these pass.

## Static checks

```bash
ruff check .
mypy src
```

## Unit tests

```bash
pytest tests/unit
```

## CLI smoke

```bash
python scripts/smoke_cli.py --workspace-root .
```

## Coverage generation

```bash
python -m kicad_mcp.discovery.coverage --fail-on-uncovered-public-api
```

Pass criteria:

- `docs/generated/API_COVERAGE.md` exists
- `docs/generated/CLI_COVERAGE.md` exists
- `src/kicad_mcp/generated/kipy_manifest.json` exists
- `src/kicad_mcp/generated/cli_manifest.json` exists
- no public `kipy` symbol is uncovered without reason

## MCP server starts

```bash
kicad10-mcp --mode cli-only --workspace-root .
```

It should start an MCP stdio server without import errors.

## KiCad attach smoke

With KiCad 10 GUI running and a board open:

```bash
python scripts/smoke_attach.py --workspace-root /path/to/project
```

Pass criteria:

- socket found or explicit socket works
- attach succeeds
- version/api info returned
- active board found
- board summary returned
- detach succeeds

## Mutation safety

Default mutation calls must fail with:

```text
MUTATION_DISABLED
```

When server started with `--allow-mutations`, mutation calls without per-call confirmation must fail with:

```text
MUTATION_CONFIRMATION_REQUIRED
```

Dangerous calls without dangerous confirmation must fail with:

```text
DANGEROUS_CONFIRMATION_REQUIRED
```

## CLI safety

- `shell=True` must not appear in implementation.
- unsafe commands must be denied.
- paths outside workspace root must be denied.
- unknown CLI commands must be denied unless unsafe override is set.

## Documentation

README must include:

- Gentoo setup
- KiCad GUI preparation
- MCP client config
- attach mode examples
- CLI-only examples
- troubleshooting
- mutation warnings

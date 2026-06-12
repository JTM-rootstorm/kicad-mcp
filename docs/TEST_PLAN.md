# Test Plan

## Test categories

```text
unit          no KiCad required
cli           requires kicad-cli only
integration   requires running KiCad GUI + IPC socket
mutation      requires explicit mutation test fixture and backups
```

Pytest markers:

```python
@pytest.mark.cli
@pytest.mark.integration
@pytest.mark.mutation
@pytest.mark.requires_kicad
```

## Unit tests

Required:

```text
tests/unit/test_paths.py
tests/unit/test_cli_safety.py
tests/unit/test_handle_registry.py
tests/unit/test_serializer.py
tests/unit/test_mutation_guards.py
tests/unit/test_socket_discovery.py
tests/unit/test_coverage_classifier.py
tests/unit/test_result_envelope.py
```

Unit tests must pass even if KiCad and `kipy` are unavailable.

## CLI tests

Required:

```text
tests/integration/test_cli_discovery.py
tests/integration/test_cli_safe_run.py
```

Skip if `kicad-cli` is not found.

## Attach integration tests

Required:

```text
tests/integration/test_attach_session.py
tests/integration/test_board_queries.py
tests/integration/test_api_coverage_live.py
```

Skip unless:

- `KICAD_API_SOCKET` is set, or
- exactly one API socket is discoverable

Test flow:

1. Attach to KiCad.
2. Run `check_version()` if available.
3. Get API version if available.
4. Get active board.
5. Return board summary.
6. List footprints/tracks/vias/zones/nets where supported.
7. Generate coverage report.
8. Detach cleanly.

## Mutation tests

Mutation tests must never run against an arbitrary user board. Require:

```bash
export KICAD_MCP_MUTATION_TEST_BOARD=/path/to/temp/copy.kicad_pcb
```

Test flow:

1. Verify board path is inside temp workspace.
2. Confirm mutation disabled blocks save/create/update/remove.
3. Enable mutation in test config.
4. Create a harmless text/graphic item if API supports it.
5. Save to temp copy only.
6. Verify backup exists.
7. Verify git diff/stat or changed file exists.

## Coverage test

```bash
python -m kicad_mcp.discovery.coverage --fail-on-uncovered-public-api
```

Pass criteria:

- no uncovered public symbols
- missing optional modules are recorded as missing, not failures
- generated docs written to `docs/generated/`

## Smoke scripts

### CLI-only smoke

```bash
python scripts/smoke_cli.py --workspace-root .
```

Checks:

- finds `kicad-cli`
- prints version
- discovers command tree
- writes CLI coverage report

### Attach smoke

```bash
python scripts/smoke_attach.py --workspace-root /path/to/project
```

Checks:

- attaches to KiCad GUI
- prints API version
- prints board summary
- detaches cleanly

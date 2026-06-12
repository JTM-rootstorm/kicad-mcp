# KiCad 10 MCP Harness Sprint Package

This package is a Codex-ready sprint handoff for building a **KiCad 10-targeted MCP server on Gentoo**.

Primary target:

- KiCad 10.x already installed locally.
- KiCad GUI is running with the IPC API enabled.
- The MCP server attaches to that running KiCad process through the KiCad IPC API using `kicad-python` / `kipy`.
- `kicad-cli` is used for exports, DRC/ERC, plotting, and other CLI-supported automation because KiCad 9/10 IPC does not expose plotting/export.

Secondary/future target:

- KiCad 11 headless `kicad-cli api-server` support may be added later, but this sprint must not depend on it.

## How to use this package with Codex

1. Unzip this package into a fresh repo.
2. Open the repo with Codex.
3. Give Codex the contents of `.codex/CODEX_SPRINT_PROMPT.md`.
4. Ask Codex to implement until all acceptance gates pass.

Suggested initial command:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
```

Most tests are written as implementation contracts and may fail until Codex fills in the harness.

## Package map

```text
.codex/CODEX_SPRINT_PROMPT.md    Main prompt to paste into Codex
.codex/WORK_ORDER.md             Sprint backlog in execution order
docs/KICAD10_TARGET.md           KiCad 10-specific constraints and assumptions
docs/ARCHITECTURE.md             Runtime and package architecture
docs/MCP_TOOL_SPEC.md            Required MCP tool groups and schemas
docs/API_COVERAGE_STRATEGY.md    Reflection/generation plan for maximum API coverage
docs/SECURITY_MODEL.md           Mutations, path allowlists, and CLI safety
docs/GENTOO_SETUP.md             Gentoo + KiCad 10 setup notes
docs/TEST_PLAN.md                Unit/integration test plan
docs/ACCEPTANCE_GATES.md         Completion criteria
docs/CLIENT_CONFIG.md            MCP client configuration examples
src/kicad_mcp/                   Scaffold package for Codex to complete
tests/                           Contract tests/spec tests for implementation
scripts/                         Helper scripts for discovery and smoke testing
```

## Non-negotiables

- Do not use legacy SWIG `pcbnew` as the primary API path.
- Use KiCad IPC through `kicad-python` / `kipy` for live KiCad interaction.
- Use `kicad-cli` for exports, plotting, DRC/ERC, and other CLI-safe operations.
- Target KiCad 10 attach mode first.
- Expose every public function/property available in the installed `kipy` package either as a curated MCP tool, generated MCP wrapper, or explicit coverage entry with a skip/block reason.
- All mutations must be gated.
- All filesystem access must be workspace-allowlisted.
- `kicad-cli` must be invoked without a shell.

Happy board-wrangling. 🦎

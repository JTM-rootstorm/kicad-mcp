from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer
from mcp.server.fastmcp import FastMCP

from kicad_mcp.cli import KicadCliRunner
from kicad_mcp.safety.paths import resolve_workspace_root
from kicad_mcp.session import KiCadSession
from kicad_mcp.tools.board_tools import register_board_tools
from kicad_mcp.tools.cli_tools import register_cli_tools
from kicad_mcp.tools.generic_tools import register_generic_tools
from kicad_mcp.tools.session_tools import register_session_tools
from kicad_mcp.types import ServerConfig

app = typer.Typer(add_completion=False)


def build_mcp(config: ServerConfig) -> FastMCP:
    mcp = FastMCP("KiCad 10 MCP", json_response=True)
    session = KiCadSession(config=config)
    runner = None
    if config.workspace_root is not None:
        runner = KicadCliRunner(
            workspace_root=config.workspace_root,
            unsafe_allow_unknown_cli=config.unsafe_allow_unknown_cli,
        )

    register_session_tools(mcp, session)
    register_board_tools(mcp, session)
    register_cli_tools(mcp, runner)
    register_generic_tools(mcp, session)

    # Attach at startup for attach mode. Return errors through tool calls if this fails; do not crash stdio.
    if config.mode == "attach":
        session.attach(socket_path=config.socket_path, token=config.token)
    return mcp


@app.command()
def run_server(
    mode: str = typer.Option("attach", help="attach | cli-only | gui-launch"),
    workspace_root: Optional[Path] = typer.Option(None, help="Workspace root for path allowlisting"),
    socket: Optional[Path] = typer.Option(None, help="Explicit KiCad IPC socket path"),
    token: Optional[str] = typer.Option(None, help="Explicit KiCad API token"),
    timeout_ms: int = typer.Option(2000, help="KiCad IPC timeout in milliseconds"),
    allow_mutations: bool = typer.Option(False, help="Allow mutation-gated tools"),
    allow_version_mismatch: bool = typer.Option(False, help="Allow kipy/KiCad version mismatch"),
    unsafe_allow_unknown_cli: bool = typer.Option(False, help="Allow unknown kicad-cli commands"),
) -> None:
    root = resolve_workspace_root(workspace_root) if workspace_root else None
    config = ServerConfig(
        mode=mode,  # type: ignore[arg-type]
        workspace_root=root,
        socket_path=socket,
        token=token,
        timeout_ms=timeout_ms,
        allow_mutations=allow_mutations,
        allow_version_mismatch=allow_version_mismatch,
        unsafe_allow_unknown_cli=unsafe_allow_unknown_cli,
    )
    mcp = build_mcp(config)
    mcp.run()


def main() -> None:
    app()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from kicad_mcp.session import KiCadSession
from kicad_mcp.types import ServerConfig


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace-root", required=True)
    parser.add_argument("--socket")
    args = parser.parse_args()

    session = KiCadSession(
        ServerConfig(
            mode="attach",
            workspace_root=Path(args.workspace_root).resolve(),
            socket_path=Path(args.socket).resolve() if args.socket else None,
        )
    )
    attach = session.attach()
    print(json.dumps({"attach": attach}, indent=2))
    if not attach.get("ok"):
        return 1
    print(json.dumps({"status": session.status()}, indent=2))
    board, board_err = session.get_board()
    if board_err:
        print(json.dumps({"board_error": board_err}, indent=2))
        return 1
    print(json.dumps({"board": {"type": type(board).__name__, "repr": repr(board)[:500]}}, indent=2))
    session.detach()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

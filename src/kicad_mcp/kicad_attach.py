from __future__ import annotations

import os
import tempfile
from dataclasses import dataclass
from pathlib import Path

from kicad_mcp.types import err


@dataclass
class SocketDiscoveryResult:
    socket_path: Path | None
    candidates: list[Path]
    error: dict | None = None


def discover_api_sockets(temp_root: Path | None = None) -> list[Path]:
    root = temp_root or Path(tempfile.gettempdir())
    patterns = ["**/api.sock", "**/api*.sock", "api.sock", "api*.sock"]
    found: set[Path] = set()
    for pattern in patterns:
        try:
            for path in root.glob(pattern):
                if path.is_socket() or path.exists():
                    found.add(path.resolve())
        except OSError:
            continue
    return sorted(found)


def resolve_socket(explicit_socket: str | Path | None = None) -> SocketDiscoveryResult:
    if explicit_socket:
        return SocketDiscoveryResult(Path(explicit_socket).expanduser().resolve(), [])

    env_socket = os.environ.get("KICAD_API_SOCKET")
    if env_socket:
        return SocketDiscoveryResult(Path(env_socket).expanduser().resolve(), [])

    candidates = discover_api_sockets()
    if not candidates:
        return SocketDiscoveryResult(
            None,
            [],
            err("KICAD_SOCKET_NOT_FOUND", "No KiCad IPC API socket found. Is KiCad GUI running?"),
        )
    if len(candidates) > 1:
        return SocketDiscoveryResult(
            None,
            candidates,
            err(
                "KICAD_SOCKET_AMBIGUOUS",
                "Multiple KiCad IPC sockets found. Pass --socket explicitly.",
                candidates=[str(p) for p in candidates],
            ),
        )
    return SocketDiscoveryResult(candidates[0], candidates)


def resolve_token(explicit_token: str | None = None) -> str | None:
    return explicit_token or os.environ.get("KICAD_API_TOKEN")

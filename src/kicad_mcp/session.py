from __future__ import annotations

import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from kicad_mcp.kicad_attach import resolve_socket, resolve_token
from kicad_mcp.serializers.handles import HandleRegistry
from kicad_mcp.serializers.kipy_json import to_jsonable
from kicad_mcp.types import ServerConfig, err, ok


@dataclass
class KiCadSession:
    config: ServerConfig
    client: Any | None = None
    socket_path: Path | None = None
    handles: HandleRegistry = field(default_factory=HandleRegistry)

    def is_attached(self) -> bool:
        return self.client is not None

    def attach(self, socket_path: str | Path | None = None, token: str | None = None) -> dict:
        socket_result = resolve_socket(socket_path or self.config.socket_path)
        if socket_result.error:
            return socket_result.error

        resolved_token = resolve_token(token or self.config.token)
        try:
            from kipy import KiCad  # type: ignore
        except Exception as exc:
            return err(
                "KIPY_IMPORT_FAILED",
                "Could not import kicad-python/kipy. Install kicad-python in this environment.",
                exception=repr(exc),
            )

        try:
            self.client = KiCad(
                socket_path=str(socket_result.socket_path),
                kicad_token=resolved_token,
                timeout_ms=self.config.timeout_ms,
            )
            self.socket_path = socket_result.socket_path
            self.handles.put_named("kicad:client", self.client)
        except Exception as exc:
            self.client = None
            return err("KICAD_ATTACH_FAILED", "Failed to attach to KiCad IPC API.", exception=repr(exc))

        return ok({"socket_path": str(self.socket_path), "attached": True})

    def detach(self) -> dict:
        if self.client is None:
            return ok({"attached": False})
        close = getattr(self.client, "close", None)
        if callable(close):
            try:
                close()
            except Exception:
                pass
        self.client = None
        self.socket_path = None
        return ok({"attached": False})

    def status(self) -> dict:
        return ok(
            {
                "attached": self.is_attached(),
                "socket_path": str(self.socket_path) if self.socket_path else None,
                "handles": self.handles.list_handles(),
                "mode": self.config.mode,
                "workspace_root": str(self.config.workspace_root) if self.config.workspace_root else None,
                "allow_mutations": self.config.allow_mutations,
            }
        )

    def require_client(self) -> Any:
        if self.client is None:
            raise RuntimeError("Not attached to KiCad")
        return self.client

    def call_ipc(self, func: Callable[[], Any], *, retry: bool = True, mutation: bool = False) -> dict:
        attempts = 1 if mutation or not retry else 3
        delays = [0.0, 0.25, 0.75]
        last_exc: Exception | None = None
        for i in range(attempts):
            if delays[i]:
                time.sleep(delays[i])
            try:
                return ok(to_jsonable(func()))
            except Exception as exc:
                last_exc = exc
        return err(
            "KICAD_BUSY_TIMEOUT",
            "KiCad IPC call failed or timed out. The GUI may be busy or blocked by a modal dialog.",
            retryable=not mutation,
            exception=repr(last_exc),
        )

    def get_board(self) -> tuple[Any | None, dict | None]:
        try:
            client = self.require_client()
        except RuntimeError:
            return None, err("KICAD_NOT_ATTACHED", "Not attached to KiCad.")
        get_board = getattr(client, "get_board", None)
        if not callable(get_board):
            return None, err("KICAD_API_UNSUPPORTED", "Installed kipy does not expose KiCad.get_board().")
        try:
            board = get_board()
            self.handles.put_named("board:active", board)
            return board, None
        except Exception as exc:
            return None, err("KICAD_BOARD_UNAVAILABLE", "No active board was returned by KiCad.", exception=repr(exc))

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

ServerMode = Literal["attach", "cli-only", "gui-launch"]


@dataclass
class ServerConfig:
    mode: ServerMode = "attach"
    workspace_root: Path | None = None
    socket_path: Path | None = None
    token: str | None = None
    timeout_ms: int = 2000
    allow_mutations: bool = False
    allow_version_mismatch: bool = False
    unsafe_allow_unknown_cli: bool = False
    allow_unknown_reflection_calls: bool = False


@dataclass
class ToolError:
    error_code: str
    message: str
    retryable: bool = False
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "ok": False,
            "error_code": self.error_code,
            "message": self.message,
            "retryable": self.retryable,
            "details": self.details,
        }


def ok(data: Any | None = None) -> dict[str, Any]:
    return {"ok": True, "data": {} if data is None else data}


def err(code: str, message: str, *, retryable: bool = False, **details: Any) -> dict[str, Any]:
    return ToolError(code, message, retryable=retryable, details=details).to_dict()

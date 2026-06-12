from __future__ import annotations

from pathlib import Path

from kicad_mcp.types import err


def resolve_workspace_root(path: str | Path | None) -> Path:
    if path is None:
        raise ValueError("workspace root is required")
    return Path(path).expanduser().resolve()


def resolve_inside_workspace(workspace_root: Path, user_path: str | Path) -> Path:
    root = workspace_root.expanduser().resolve()
    candidate = Path(user_path).expanduser()
    if not candidate.is_absolute():
        candidate = root / candidate
    candidate = candidate.resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise PermissionError(f"path is outside workspace root: {candidate}") from exc
    return candidate


def path_error_dict(workspace_root: Path, user_path: str | Path) -> dict:
    return err(
        "WORKSPACE_PATH_DENIED",
        "Path is outside the configured workspace root.",
        workspace_root=str(workspace_root),
        path=str(user_path),
    )

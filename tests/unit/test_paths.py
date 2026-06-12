from pathlib import Path

import pytest

from kicad_mcp.safety.paths import resolve_inside_workspace


def test_resolve_inside_workspace_allows_child(tmp_path: Path):
    child = resolve_inside_workspace(tmp_path, "sub/file.txt")
    assert str(child).startswith(str(tmp_path.resolve()))


def test_resolve_inside_workspace_denies_parent(tmp_path: Path):
    with pytest.raises(PermissionError):
        resolve_inside_workspace(tmp_path, "../escape.txt")

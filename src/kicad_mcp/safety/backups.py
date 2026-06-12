from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path


def create_backup(workspace_root: Path, file_path: Path) -> Path:
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_dir = workspace_root / ".backups" / "kicad10-mcp" / ts
    backup_dir.mkdir(parents=True, exist_ok=True)
    dest = backup_dir / f"{file_path.name}.bak"
    shutil.copy2(file_path, dest)
    return dest

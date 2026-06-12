#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from kicad_mcp.cli import KicadCliRunner


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace-root", required=True)
    args = parser.parse_args()
    runner = KicadCliRunner(workspace_root=Path(args.workspace_root).resolve())
    result = runner.run(["version"], timeout_sec=30)
    print(json.dumps(result, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())

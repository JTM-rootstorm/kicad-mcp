from pathlib import Path

import pytest

from kicad_mcp.cli import KicadCliRunner


@pytest.mark.cli
def test_kicad_cli_version_if_available(tmp_path: Path):
    runner = KicadCliRunner(workspace_root=tmp_path)
    result = runner.run(["version"], timeout_sec=30)
    if result.get("error_code") == "KICAD_CLI_NOT_FOUND":
        pytest.skip("kicad-cli not available")
    assert result["ok"] is True

from pathlib import Path

from kicad_mcp.cli import KicadCliRunner


def test_cli_denies_shell_characters(tmp_path: Path):
    runner = KicadCliRunner(workspace_root=tmp_path)
    result = runner.validate_args(["version; rm -rf /"])
    assert result is not None
    assert result["error_code"] == "CLI_COMMAND_DENIED"


def test_cli_allows_version(tmp_path: Path):
    runner = KicadCliRunner(workspace_root=tmp_path)
    assert runner.validate_args(["version"]) is None


def test_cli_blocks_hpgl(tmp_path: Path):
    runner = KicadCliRunner(workspace_root=tmp_path)
    result = runner.validate_args(["pcb", "export", "hpgl", "board.kicad_pcb"])
    assert result is not None
    assert result["error_code"] == "CLI_COMMAND_DENIED"


def test_cli_denies_path_escape(tmp_path: Path):
    runner = KicadCliRunner(workspace_root=tmp_path)
    result = runner.validate_args(["pcb", "drc", "../board.kicad_pcb"])
    assert result is not None
    assert result["error_code"] == "WORKSPACE_PATH_DENIED"


def test_cli_allows_workspace_output_path(tmp_path: Path):
    runner = KicadCliRunner(workspace_root=tmp_path)
    result = runner.validate_args(["pcb", "drc", "--output", "outputs/drc.json", "board.kicad_pcb"])
    assert result is None

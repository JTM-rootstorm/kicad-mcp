from __future__ import annotations

from kicad_mcp.cli import KicadCliRunner
from kicad_mcp.types import err


def register_cli_tools(mcp, runner: KicadCliRunner | None) -> None:
    def require_runner() -> KicadCliRunner | None:
        return runner

    @mcp.tool(name="kicad.cli_run_safe")
    def cli_run_safe(args: list[str], timeout_sec: int = 120) -> dict:
        r = require_runner()
        if r is None:
            return err("CLI_UNAVAILABLE", "CLI runner is not configured.")
        return r.run(args, timeout_sec=timeout_sec)

    @mcp.tool(name="kicad.cli_discover")
    def cli_discover() -> dict:
        r = require_runner()
        if r is None:
            return err("CLI_UNAVAILABLE", "CLI runner is not configured.")
        return r.run(["version"], timeout_sec=30)

    @mcp.tool(name="kicad.pcb_drc")
    def pcb_drc(board_file: str, output_file: str | None = None, format: str = "json") -> dict:
        args = ["pcb", "drc"]
        if output_file:
            args += ["--output", output_file]
        if format:
            args += ["--format", format]
        args.append(board_file)
        return cli_run_safe(args, timeout_sec=180)

    @mcp.tool(name="kicad.sch_erc")
    def sch_erc(schematic_file: str, output_file: str | None = None, format: str = "json") -> dict:
        args = ["sch", "erc"]
        if output_file:
            args += ["--output", output_file]
        if format:
            args += ["--format", format]
        args.append(schematic_file)
        return cli_run_safe(args, timeout_sec=180)

    @mcp.tool(name="kicad.export_gerbers")
    def export_gerbers(board_file: str, output_dir: str = "outputs/gerbers") -> dict:
        return cli_run_safe(["pcb", "export", "gerbers", "--output", output_dir, board_file], timeout_sec=180)

    @mcp.tool(name="kicad.export_drill")
    def export_drill(board_file: str, output_dir: str = "outputs/drill") -> dict:
        return cli_run_safe(["pcb", "export", "drill", "--output", output_dir, board_file], timeout_sec=180)

    @mcp.tool(name="kicad.export_pdf")
    def export_pdf(input_file: str, output_file: str = "outputs/export.pdf", kind: str = "pcb") -> dict:
        return cli_run_safe([kind, "export", "pdf", "--output", output_file, input_file], timeout_sec=180)

    @mcp.tool(name="kicad.export_svg")
    def export_svg(input_file: str, output_dir_or_file: str = "outputs/svg", kind: str = "pcb") -> dict:
        return cli_run_safe([kind, "export", "svg", "--output", output_dir_or_file, input_file], timeout_sec=180)

    @mcp.tool(name="kicad.export_step")
    def export_step(board_file: str, output_file: str = "outputs/board.step") -> dict:
        return cli_run_safe(["pcb", "export", "step", "--output", output_file, board_file], timeout_sec=240)

    @mcp.tool(name="kicad.export_position")
    def export_position(board_file: str, output_file: str = "outputs/positions.pos") -> dict:
        return cli_run_safe(["pcb", "export", "pos", "--output", output_file, board_file], timeout_sec=180)

    @mcp.tool(name="kicad.export_bom")
    def export_bom(schematic_file: str, output_file: str = "outputs/bom.csv") -> dict:
        return cli_run_safe(["sch", "export", "bom", "--output", output_file, schematic_file], timeout_sec=180)

    @mcp.tool(name="kicad.export_netlist")
    def export_netlist(schematic_file: str, output_file: str = "outputs/netlist.net") -> dict:
        return cli_run_safe(["sch", "export", "netlist", "--output", output_file, schematic_file], timeout_sec=180)

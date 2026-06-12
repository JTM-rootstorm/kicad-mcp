from __future__ import annotations

from pathlib import Path

from kicad_mcp.discovery.coverage import write_reports
from kicad_mcp.discovery.kipy_reflect import discover_kipy_symbols
from kicad_mcp.session import KiCadSession
from kicad_mcp.types import err, ok


def register_session_tools(mcp, session: KiCadSession) -> None:
    @mcp.tool(name="kicad.session_status")
    def session_status() -> dict:
        return session.status()

    @mcp.tool(name="kicad.attach")
    def attach(socket_path: str | None = None, token: str | None = None) -> dict:
        return session.attach(socket_path=socket_path, token=token)

    @mcp.tool(name="kicad.detach")
    def detach() -> dict:
        return session.detach()

    @mcp.tool(name="kicad.check_version")
    def check_version() -> dict:
        if not session.is_attached():
            return err("KICAD_NOT_ATTACHED", "Not attached to KiCad.")
        client = session.require_client()
        func = getattr(client, "check_version", None)
        if not callable(func):
            return err("KICAD_API_UNSUPPORTED", "check_version is not exposed by installed kipy.")
        return session.call_ipc(func)

    @mcp.tool(name="kicad.get_api_version")
    def get_api_version() -> dict:
        if not session.is_attached():
            return err("KICAD_NOT_ATTACHED", "Not attached to KiCad.")
        client = session.require_client()
        func = getattr(client, "get_api_version", None)
        if not callable(func):
            return err("KICAD_API_UNSUPPORTED", "get_api_version is not exposed by installed kipy.")
        return session.call_ipc(func)

    @mcp.tool(name="kicad.get_binary_path")
    def get_binary_path(binary_name: str = "kicad-cli") -> dict:
        if not session.is_attached():
            return err("KICAD_NOT_ATTACHED", "Not attached to KiCad.")
        client = session.require_client()
        func = getattr(client, "get_kicad_binary_path", None)
        if not callable(func):
            return err("KICAD_API_UNSUPPORTED", "get_kicad_binary_path is not exposed by installed kipy.")
        return session.call_ipc(lambda: func(binary_name))

    @mcp.tool(name="kicad.get_open_documents")
    def get_open_documents(doc_type: int = 0) -> dict:
        if not session.is_attached():
            return err("KICAD_NOT_ATTACHED", "Not attached to KiCad.")
        client = session.require_client()
        func = getattr(client, "get_open_documents", None)
        if not callable(func):
            return err("KICAD_API_UNSUPPORTED", "get_open_documents is not exposed by installed kipy.")
        return session.call_ipc(lambda: func(doc_type))

    @mcp.tool(name="kicad.discover_api")
    def discover_api() -> dict:
        records = [record.to_dict() for record in discover_kipy_symbols()]
        root = session.config.workspace_root or Path.cwd()
        write_reports(root, records)
        statuses: dict[str, int] = {}
        for record in records:
            status = str(record.get("status"))
            statuses[status] = statuses.get(status, 0) + 1
        return ok({"records": len(records), "statuses": statuses})

    @mcp.tool(name="kicad.api_coverage_report")
    def api_coverage_report() -> dict:
        root = session.config.workspace_root or Path.cwd()
        report_path = root / "docs" / "generated" / "API_COVERAGE.md"
        if not report_path.exists():
            records = [record.to_dict() for record in discover_kipy_symbols()]
            write_reports(root, records)
        try:
            text = report_path.read_text(encoding="utf-8")
        except OSError as exc:
            return err("API_COVERAGE_UNAVAILABLE", "Could not read API coverage report.", exception=repr(exc))
        return ok({"path": str(report_path), "text": text})

    @mcp.tool(name="kicad.describe_handle")
    def describe_handle(handle: str) -> dict:
        try:
            return ok(session.handles.describe(handle))
        except KeyError:
            return err("HANDLE_NOT_FOUND", "No object exists for that handle.", handle=handle)

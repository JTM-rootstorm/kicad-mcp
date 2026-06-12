from pathlib import Path

from kicad_mcp.kicad_attach import resolve_socket


def test_explicit_socket_wins(tmp_path: Path):
    sock = tmp_path / "api.sock"
    result = resolve_socket(sock)
    assert result.socket_path == sock.resolve()
    assert result.error is None

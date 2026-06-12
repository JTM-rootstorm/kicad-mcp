import os
from pathlib import Path

import pytest

from kicad_mcp.session import KiCadSession
from kicad_mcp.types import ServerConfig


@pytest.mark.integration
@pytest.mark.requires_kicad
def test_attach_if_socket_available(tmp_path: Path):
    if not os.environ.get("KICAD_API_SOCKET"):
        pytest.skip("KICAD_API_SOCKET not set; start KiCad GUI or pass socket for manual smoke test")
    session = KiCadSession(ServerConfig(mode="attach", workspace_root=tmp_path))
    result = session.attach()
    assert result["ok"] is True
    session.detach()

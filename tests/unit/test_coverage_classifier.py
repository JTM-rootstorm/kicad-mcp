from kicad_mcp.discovery.kipy_reflect import discover_kipy_symbols


def test_discovery_returns_records_even_without_kipy():
    records = discover_kipy_symbols()
    assert records
    assert all(r.qualname for r in records)

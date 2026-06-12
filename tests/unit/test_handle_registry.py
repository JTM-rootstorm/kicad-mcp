from kicad_mcp.serializers.handles import HandleRegistry


def test_handle_registry_roundtrip():
    reg = HandleRegistry()
    obj = {"a": 1}
    handle = reg.put("obj", obj)
    assert reg.get(handle) is obj
    assert handle in reg.list_handles()


def test_named_handle():
    reg = HandleRegistry()
    reg.put_named("board:active", object())
    assert "board:active" in reg.list_handles()

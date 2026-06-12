from dataclasses import dataclass

from kicad_mcp.serializers.kipy_json import to_jsonable


@dataclass
class Thing:
    x: int
    y: str


def test_dataclass_serializer():
    assert to_jsonable(Thing(1, "a")) == {"x": 1, "y": "a"}


def test_unknown_serializer():
    class Weird:
        pass

    result = to_jsonable(Weird())
    assert "_unserialized" in result or "_type" in result

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4


@dataclass
class HandleRegistry:
    _objects: dict[str, Any] = field(default_factory=dict)

    def put(self, prefix: str, obj: Any, key: str | None = None) -> str:
        handle = f"{prefix}:{key or uuid4()}"
        self._objects[handle] = obj
        return handle

    def put_named(self, handle: str, obj: Any) -> str:
        self._objects[handle] = obj
        return handle

    def get(self, handle: str) -> Any:
        if handle not in self._objects:
            raise KeyError(handle)
        return self._objects[handle]

    def remove(self, handle: str) -> None:
        self._objects.pop(handle, None)

    def list_handles(self) -> list[str]:
        return sorted(self._objects)

    def describe(self, handle: str) -> dict[str, Any]:
        obj = self.get(handle)
        return {
            "handle": handle,
            "type": type(obj).__name__,
            "module": type(obj).__module__,
            "repr": repr(obj)[:500],
        }

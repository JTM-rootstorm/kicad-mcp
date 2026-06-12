from __future__ import annotations

from dataclasses import asdict, is_dataclass
from enum import Enum
from pathlib import Path
from typing import Any


def to_jsonable(value: Any, *, max_depth: int = 4) -> Any:
    if max_depth < 0:
        return {"_unserialized": repr(value), "type": type(value).__name__}
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, Enum):
        return {"name": value.name, "value": value.value}
    if is_dataclass(value) and not isinstance(value, type):
        data = asdict(value)  # type: ignore[arg-type]
        return {k: to_jsonable(v, max_depth=max_depth - 1) for k, v in data.items()}
    if isinstance(value, dict):
        return {str(k): to_jsonable(v, max_depth=max_depth - 1) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(v, max_depth=max_depth - 1) for v in value]

    # Protobuf-ish support
    to_dict = getattr(value, "to_dict", None)
    if callable(to_dict):
        try:
            return to_jsonable(to_dict(), max_depth=max_depth - 1)
        except Exception:
            pass

    public = {}
    for name in dir(value):
        if name.startswith("_"):
            continue
        try:
            attr = getattr(value, name)
        except Exception:
            continue
        if callable(attr):
            continue
        if isinstance(attr, (str, int, float, bool, type(None), list, tuple, dict)):
            public[name] = to_jsonable(attr, max_depth=max_depth - 1)

    if public:
        public["_type"] = f"{type(value).__module__}.{type(value).__name__}"
        return public

    return {"_unserialized": repr(value), "type": f"{type(value).__module__}.{type(value).__name__}"}

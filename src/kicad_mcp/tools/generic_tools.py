from __future__ import annotations

import importlib
from enum import Enum

from kicad_mcp.safety.mutations import MutationPolicy
from kicad_mcp.safety.mutations import classify_method_mutation_risk
from kicad_mcp.serializers.kipy_json import to_jsonable
from kicad_mcp.session import KiCadSession
from kicad_mcp.types import err, ok


def register_generic_tools(mcp, session: KiCadSession) -> None:
    @mcp.tool(name="kicad.call_method")
    def call_method(
        handle: str,
        method: str,
        args: list | None = None,
        kwargs: dict | None = None,
        confirm_mutation: bool = False,
        confirm_dangerous: bool = False,
    ) -> dict:
        args = args or []
        kwargs = kwargs or {}
        try:
            obj = session.handles.get(handle)
        except KeyError:
            return err("HANDLE_NOT_FOUND", "No object exists for that handle.", handle=handle)
        func = getattr(obj, method, None)
        if not callable(func):
            return err("METHOD_NOT_FOUND", "Handle object does not expose that method.", handle=handle, method=method)

        risk = classify_method_mutation_risk(method)
        if risk == "mutation_risk":
            gate = MutationPolicy(session.config.allow_mutations).require(
                confirm_mutation=confirm_mutation,
                dangerous=_dangerous_method(method),
                confirm_dangerous=confirm_dangerous,
            )
            if gate:
                return gate
        return session.call_ipc(lambda: func(*args, **kwargs), mutation=risk == "mutation_risk")

    @mcp.tool(name="kicad.get_property")
    def get_property(handle: str, property: str) -> dict:
        try:
            obj = session.handles.get(handle)
        except KeyError:
            return err("HANDLE_NOT_FOUND", "No object exists for that handle.", handle=handle)
        try:
            return ok(to_jsonable(getattr(obj, property)))
        except Exception as exc:
            return err("PROPERTY_GET_FAILED", "Could not read property.", exception=repr(exc))

    @mcp.tool(name="kicad.set_property")
    def set_property(
        handle: str,
        property: str,
        value,
        confirm_mutation: bool = False,
        confirm_dangerous: bool = False,
    ) -> dict:
        gate = MutationPolicy(session.config.allow_mutations).require(
            confirm_mutation=confirm_mutation,
            dangerous=True,
            confirm_dangerous=confirm_dangerous,
        )
        if gate:
            return gate
        try:
            obj = session.handles.get(handle)
        except KeyError:
            return err("HANDLE_NOT_FOUND", "No object exists for that handle.", handle=handle)
        try:
            setattr(obj, property, value)
        except Exception as exc:
            return err("PROPERTY_SET_FAILED", "Could not set property.", exception=repr(exc))
        return ok({"handle": handle, "property": property, "value": to_jsonable(getattr(obj, property, None))})

    @mcp.tool(name="kicad.enum_values")
    def enum_values(module_name: str, enum_name: str) -> dict:
        try:
            module = importlib.import_module(module_name)
        except Exception as exc:
            return err("MODULE_IMPORT_FAILED", "Could not import module.", module=module_name, exception=repr(exc))
        enum_obj = getattr(module, enum_name, None)
        if enum_obj is None:
            return err("ENUM_NOT_FOUND", "Module does not expose that enum.", module=module_name, enum=enum_name)
        if isinstance(enum_obj, type) and issubclass(enum_obj, Enum):
            return ok(
                {
                    "module": module_name,
                    "enum": enum_name,
                    "values": [{"name": item.name, "value": item.value} for item in enum_obj],
                }
            )
        members = {
            name: value
            for name, value in vars(enum_obj).items()
            if not name.startswith("_") and isinstance(value, (str, int, float, bool))
        }
        if members:
            return ok({"module": module_name, "enum": enum_name, "values": members})
        return err("ENUM_UNSUPPORTED", "Object is not a supported enum-like type.", enum=enum_name)


def _dangerous_method(method: str) -> bool:
    lower = method.lower()
    return any(word in lower for word in ("remove", "delete", "save", "revert", "import", "close"))

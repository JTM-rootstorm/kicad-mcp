from __future__ import annotations

import importlib
import inspect
from dataclasses import dataclass, asdict
from typing import Any

from kicad_mcp.discovery.curated_map import CURATED_SYMBOLS
from kicad_mcp.safety.mutations import classify_method_mutation_risk

MODULE_CANDIDATES = [
    "kipy",
    "kipy.kicad",
    "kipy.board",
    "kipy.board_types",
    "kipy.common_types",
    "kipy.geometry",
    "kipy.project",
    "kipy.errors",
    "kipy.util",
    "kipy.utilities",
    "kipy.schematic",
    "kipy.schematic_types",
]


@dataclass
class SymbolRecord:
    module: str
    qualname: str
    kind: str
    status: str
    mutation_risk: str
    tool: str | None = None
    reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _public(name: str) -> bool:
    return not name.startswith("_")


def discover_kipy_symbols() -> list[SymbolRecord]:
    records: list[SymbolRecord] = []
    for module_name in MODULE_CANDIDATES:
        try:
            module = importlib.import_module(module_name)
        except Exception:
            records.append(
                SymbolRecord(
                    module=module_name,
                    qualname=module_name,
                    kind="module",
                    status="missing_optional" if module_name != "kipy" else "missing_required",
                    mutation_risk="none",
                    reason="module import failed",
                )
            )
            continue

        for name, obj in inspect.getmembers(module):
            if not _public(name):
                continue
            full = f"{module_name}.{name}"
            if inspect.isclass(obj):
                records.append(_class_record(module_name, name, obj, full))
                for meth_name, meth in inspect.getmembers(obj):
                    if not _public(meth_name):
                        continue
                    if inspect.isfunction(meth) or inspect.ismethoddescriptor(meth) or isinstance(meth, property):
                        qual = f"{full}.{meth_name}"
                        records.append(_member_record(module_name, qual, meth_name, meth))
            elif inspect.isfunction(obj):
                records.append(_member_record(module_name, full, name, obj))
            else:
                kind = "constant_or_value"
                if inspect.ismodule(obj):
                    kind = "module_ref"
                records.append(
                    SymbolRecord(
                        module=module_name,
                        qualname=full,
                        kind=kind,
                        status="generated",
                        mutation_risk="none",
                    )
                )
    return records


def _class_record(module_name: str, name: str, obj: type, full: str) -> SymbolRecord:
    return SymbolRecord(
        module=module_name,
        qualname=full,
        kind="class",
        status="dataclass_or_type",
        mutation_risk="none",
        reason="class/type is discoverable; constructors documented when inspectable",
    )


def _member_record(module_name: str, qual: str, name: str, obj: Any) -> SymbolRecord:
    if qual in CURATED_SYMBOLS:
        return SymbolRecord(
            module=module_name,
            qualname=qual,
            kind="property" if isinstance(obj, property) else "method_or_function",
            status="curated",
            mutation_risk=classify_method_mutation_risk(name),
            tool=CURATED_SYMBOLS[qual],
        )
    risk = classify_method_mutation_risk(name)
    status = "blocked_mutation" if risk == "mutation_risk" else "generated"
    return SymbolRecord(
        module=module_name,
        qualname=qual,
        kind="property" if isinstance(obj, property) else "method_or_function",
        status=status,
        mutation_risk=risk,
        tool="kicad.call_method" if status == "generated" else None,
        reason="mutation-risk method requires explicit gates" if status == "blocked_mutation" else None,
    )

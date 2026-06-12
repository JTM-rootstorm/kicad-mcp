from __future__ import annotations

from dataclasses import dataclass

from kicad_mcp.types import err


@dataclass
class MutationPolicy:
    allow_mutations: bool = False

    def require(self, *, confirm_mutation: bool, dangerous: bool = False, confirm_dangerous: bool = False) -> dict | None:
        if not self.allow_mutations:
            return err("MUTATION_DISABLED", "Server was not started with --allow-mutations.")
        if not confirm_mutation:
            return err(
                "MUTATION_CONFIRMATION_REQUIRED",
                "This tool mutates KiCad state and requires confirm_mutation=true.",
            )
        if dangerous and not confirm_dangerous:
            return err(
                "DANGEROUS_CONFIRMATION_REQUIRED",
                "This operation is dangerous and requires confirm_dangerous=true.",
            )
        return None


MUTATION_NAME_HINTS = (
    "set",
    "create",
    "add",
    "update",
    "remove",
    "delete",
    "save",
    "import",
    "refill",
    "revert",
    "close",
)


def classify_method_mutation_risk(name: str) -> str:
    lower = name.lower()
    if lower.startswith(MUTATION_NAME_HINTS) or any(f"_{hint}" in lower for hint in MUTATION_NAME_HINTS):
        return "mutation_risk"
    return "read_only_or_unknown"

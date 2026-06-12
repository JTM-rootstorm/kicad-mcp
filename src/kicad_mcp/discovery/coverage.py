from __future__ import annotations

import argparse
import json
from pathlib import Path

from kicad_mcp.discovery.cli_reflect import write_cli_report
from kicad_mcp.discovery.kipy_reflect import discover_kipy_symbols

ACCEPTED_STATUSES = {
    "curated",
    "generated",
    "property",
    "enum",
    "dataclass_or_type",
    "blocked_mutation",
    "blocked_kicad10_limitation",
    "skipped_private_or_unsupported",
    "constant_or_value",
    "missing_optional",
    "missing_required",
}


def write_reports(root: Path, records: list[dict]) -> list[dict]:
    generated_docs = root / "docs" / "generated"
    generated_pkg = root / "src" / "kicad_mcp" / "generated"
    generated_docs.mkdir(parents=True, exist_ok=True)
    generated_pkg.mkdir(parents=True, exist_ok=True)

    manifest_path = generated_pkg / "kipy_manifest.json"
    manifest_path.write_text(json.dumps(records, indent=2, sort_keys=True), encoding="utf-8")

    lines = ["# KiPy API Coverage", "", "| Status | Symbol | Kind | Tool | Reason |", "|---|---|---|---|---|"]
    for rec in records:
        lines.append(
            f"| {rec.get('status')} | `{rec.get('qualname')}` | {rec.get('kind')} | {rec.get('tool') or ''} | {rec.get('reason') or ''} |"
        )
    (generated_docs / "API_COVERAGE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return records


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--fail-on-uncovered-public-api", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    records = [r.to_dict() for r in discover_kipy_symbols()]
    write_reports(root, records)
    write_cli_report(root, root)

    uncovered = [r for r in records if r.get("status") not in ACCEPTED_STATUSES]
    if args.fail_on_uncovered_public_api and uncovered:
        print(json.dumps({"uncovered": uncovered}, indent=2))
        return 1
    print(json.dumps({"records": len(records), "uncovered": len(uncovered)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

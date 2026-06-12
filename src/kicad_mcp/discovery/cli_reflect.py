from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from kicad_mcp.cli import BLOCKED_PREFIXES, DEFAULT_ALLOWED_PREFIXES, KicadCliRunner
from kicad_mcp.types import err, ok

COMMAND_RE = re.compile(r"^\s{2,}([a-zA-Z0-9_-]+)\s+(.+)$")


def _is_allowed(command: list[str]) -> bool:
    command_tuple = tuple(command)
    if any(command_tuple[: len(blocked)] == blocked for blocked in BLOCKED_PREFIXES):
        return False
    return any(command_tuple[: len(prefix)] == prefix for prefix in DEFAULT_ALLOWED_PREFIXES)


def _help_args(command: list[str]) -> list[str]:
    return [*command, "--help"] if command else ["--help"]


def _parse_subcommands(help_text: str) -> list[dict[str, str]]:
    subcommands = []
    in_subcommands = False
    for line in help_text.splitlines():
        if line.strip() == "Subcommands:":
            in_subcommands = True
            continue
        if in_subcommands and not line.strip():
            break
        if not in_subcommands:
            continue
        match = COMMAND_RE.match(line)
        if match:
            subcommands.append({"name": match.group(1), "description": match.group(2).strip()})
    return subcommands


def _probe_help(runner: KicadCliRunner, command: list[str]) -> dict:
    try:
        binary = runner.binary()
    except FileNotFoundError as exc:
        return err("KICAD_CLI_NOT_FOUND", str(exc))
    args = _help_args(command)
    try:
        proc = subprocess.run(
            [binary, *args],
            cwd=str(runner.workspace_root),
            text=True,
            capture_output=True,
            timeout=30,
            check=False,
            shell=False,
        )
    except subprocess.TimeoutExpired as exc:
        return err("CLI_TIMEOUT", "kicad-cli help timed out.", retryable=True, command=command, exception=repr(exc))
    except Exception as exc:
        return err("CLI_FAILED", "Failed to probe kicad-cli help.", command=command, exception=repr(exc))
    data = {
        "command": command,
        "args": [binary, *args],
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "subcommands": _parse_subcommands(proc.stdout),
        "allowed": _is_allowed(command) if command else True,
        "blocked": any(tuple(command)[: len(blocked)] == blocked for blocked in BLOCKED_PREFIXES),
    }
    if proc.returncode != 0:
        data["probe_error"] = "non-zero help exit"
    return ok(data)


def discover_cli(workspace_root: Path, *, max_depth: int = 3) -> dict:
    runner = KicadCliRunner(workspace_root=workspace_root)
    version_result = runner.run(["version"], timeout_sec=30)
    root_probe = _probe_help(runner, [])
    commands: list[dict] = []
    if not root_probe.get("ok"):
        return {"version_result": version_result, "help_result": root_probe, "commands": commands}

    queue: list[tuple[list[str], int]] = [
        ([subcommand["name"]], 1) for subcommand in root_probe["data"].get("subcommands", [])
    ]
    seen: set[tuple[str, ...]] = set()
    while queue:
        command, depth = queue.pop(0)
        key = tuple(command)
        if key in seen:
            continue
        seen.add(key)
        probe = _probe_help(runner, command)
        if probe.get("ok"):
            entry = probe["data"]
            commands.append(
                {
                    "command": command,
                    "usage": _first_usage(entry.get("stdout", "")),
                    "description": _first_description(entry.get("stdout", "")),
                    "subcommands": entry.get("subcommands", []),
                    "allowed": entry.get("allowed", False),
                    "blocked": entry.get("blocked", False),
                    "returncode": entry.get("returncode"),
                }
            )
            if depth < max_depth:
                for subcommand in entry.get("subcommands", []):
                    queue.append(([*command, subcommand["name"]], depth + 1))
        else:
            commands.append({"command": command, "error": probe})

    return {
        "version_result": version_result,
        "help_result": root_probe,
        "commands": commands,
    }


def _first_usage(help_text: str) -> str | None:
    for line in help_text.splitlines():
        if line.startswith("Usage:"):
            return line.strip()
    return None


def _first_description(help_text: str) -> str | None:
    lines = [line.strip() for line in help_text.splitlines()]
    for idx, line in enumerate(lines):
        if line == "Optional arguments:" and idx > 0:
            candidate = lines[idx - 1]
            return candidate if candidate and not candidate.startswith("Usage:") else None
    return None


def write_cli_report(workspace_root: Path, repo_root: Path) -> dict:
    data = discover_cli(workspace_root)
    docs = repo_root / "docs" / "generated"
    pkg = repo_root / "src" / "kicad_mcp" / "generated"
    docs.mkdir(parents=True, exist_ok=True)
    pkg.mkdir(parents=True, exist_ok=True)
    (pkg / "cli_manifest.json").write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        "# KiCad CLI Coverage",
        "",
        "| Command | Allowed | Blocked | Subcommands | Usage |",
        "|---|---:|---:|---:|---|",
    ]
    for command in data.get("commands", []):
        command_name = " ".join(command.get("command", []))
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{command_name}`",
                    str(command.get("allowed", False)),
                    str(command.get("blocked", False)),
                    str(len(command.get("subcommands", []))),
                    command.get("usage") or "",
                ]
            )
            + " |"
        )
    (docs / "CLI_COVERAGE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return data

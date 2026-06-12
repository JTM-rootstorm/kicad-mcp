from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from kicad_mcp.safety.paths import resolve_inside_workspace
from kicad_mcp.types import err, ok

SHELL_FORBIDDEN_CHARS = set(";&|`$<>(){}\\\n\r")

DEFAULT_ALLOWED_PREFIXES: tuple[tuple[str, ...], ...] = (
    ("version",),
    ("pcb", "drc"),
    ("pcb", "export"),
    ("sch", "erc"),
    ("sch", "export"),
    ("fp",),
    ("sym",),
    ("gerber",),
    ("jobset",),
)

BLOCKED_PREFIXES: tuple[tuple[str, ...], ...] = (
    ("pcb", "export", "hpgl"),
    ("sch", "export", "hpgl"),
)

PATH_SUFFIXES = (
    ".kicad_pcb",
    ".kicad_pro",
    ".kicad_sch",
    ".kicad_mod",
    ".pretty",
    ".step",
    ".stp",
    ".svg",
    ".pdf",
    ".csv",
    ".json",
    ".xml",
    ".net",
    ".pos",
    ".drl",
    ".gbr",
    ".zip",
    ".png",
    ".jpg",
    ".jpeg",
)

PATH_VALUE_FLAGS = {
    "-o",
    "--output",
    "--output-dir",
    "--out",
    "--define-var",
}


@dataclass
class KicadCliRunner:
    workspace_root: Path
    kicad_cli_path: str | None = None
    unsafe_allow_unknown_cli: bool = False

    def binary(self) -> str:
        if self.kicad_cli_path:
            return self.kicad_cli_path
        found = shutil.which("kicad-cli")
        if not found:
            raise FileNotFoundError("kicad-cli not found in PATH")
        return found

    def validate_args(self, args: Sequence[str]) -> dict | None:
        if not args:
            return err("CLI_COMMAND_DENIED", "No kicad-cli arguments provided.")
        for arg in args:
            if any(ch in arg for ch in SHELL_FORBIDDEN_CHARS):
                return err("CLI_COMMAND_DENIED", "CLI argument contains forbidden shell characters.", arg=arg)

        parts = tuple(args[:3])
        for blocked in BLOCKED_PREFIXES:
            if tuple(args[: len(blocked)]) == blocked:
                return err("CLI_COMMAND_DENIED", "This KiCad 10 command is blocked/non-functional.", command=list(blocked))

        if self.unsafe_allow_unknown_cli:
            return None
        if not any(tuple(args[: len(prefix)]) == prefix for prefix in DEFAULT_ALLOWED_PREFIXES):
            return err("CLI_COMMAND_DENIED", "Command is not allowlisted.", args=list(args), prefix=list(parts))
        path_error = self._validate_path_args(args)
        if path_error:
            return path_error
        return None

    def _validate_path_args(self, args: Sequence[str]) -> dict | None:
        expect_path = False
        for arg in args:
            if expect_path:
                expect_path = False
                denied = self._validate_path_arg(arg)
                if denied:
                    return denied
                continue
            if arg in PATH_VALUE_FLAGS:
                expect_path = True
                continue
            if arg.startswith("-"):
                continue
            if self._looks_path_like(arg):
                denied = self._validate_path_arg(arg)
                if denied:
                    return denied
        return None

    def _looks_path_like(self, arg: str) -> bool:
        if "/" in arg or "\\" in arg:
            return True
        lower = arg.lower()
        return lower.endswith(PATH_SUFFIXES)

    def _validate_path_arg(self, arg: str) -> dict | None:
        if "=" in arg and not Path(arg).suffix:
            return None
        try:
            resolve_inside_workspace(self.workspace_root, arg)
        except PermissionError as exc:
            return err("WORKSPACE_PATH_DENIED", str(exc), path=arg)
        return None

    def run(self, args: Sequence[str], *, timeout_sec: int = 120, cwd: str | Path | None = None) -> dict:
        validation = self.validate_args(args)
        if validation:
            return validation
        try:
            binary = self.binary()
        except FileNotFoundError as exc:
            return err("KICAD_CLI_NOT_FOUND", str(exc))

        run_cwd = self.workspace_root
        if cwd is not None:
            try:
                run_cwd = resolve_inside_workspace(self.workspace_root, cwd)
            except PermissionError as exc:
                return err("WORKSPACE_PATH_DENIED", str(exc))

        try:
            proc = subprocess.run(
                [binary, *args],
                cwd=str(run_cwd),
                text=True,
                capture_output=True,
                timeout=timeout_sec,
                check=False,
                shell=False,
            )
        except subprocess.TimeoutExpired as exc:
            return err("CLI_TIMEOUT", "kicad-cli timed out.", retryable=True, timeout_sec=timeout_sec, exception=repr(exc))
        except Exception as exc:
            return err("CLI_FAILED", "Failed to run kicad-cli.", exception=repr(exc))

        data = {
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "args": [binary, *args],
        }
        if proc.returncode != 0:
            return err("CLI_FAILED", "kicad-cli exited with a non-zero status.", result=data)
        return ok(data)

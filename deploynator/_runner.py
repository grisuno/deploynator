from __future__ import annotations

import os
import shlex
import subprocess

from deploynator._config import Config
from deploynator._toml import TomlConfig


class TestRunner:
    def __init__(self, config: Config) -> None:
        self._config = config

    def run(self, project_path: str, toml: TomlConfig) -> tuple[bool, str]:
        commands = toml.test_commands or []
        if not commands:
            if toml.allow_no_tests or not os.path.isdir(os.path.join(project_path, "tests")):
                if toml.allow_no_tests:
                    return True, "No tests configured (allowed)"
                return False, "No tests configured: [tests] commands empty and tests/ missing"
            return False, "No tests configured: [tests] commands empty"
        outputs: list[str] = []
        for cmd_str in commands:
            if not cmd_str or not cmd_str.strip():
                return False, "Invalid test command: empty string"
            try:
                argv = shlex.split(cmd_str)
            except ValueError as exc:
                return False, f"Invalid test command {cmd_str!r}: {exc}"
            if not argv:
                return False, f"Invalid test command: {cmd_str!r}"
            try:
                result = subprocess.run(
                    argv,
                    cwd=project_path,
                    capture_output=True,
                    text=True,
                    check=False,
                    shell=False,
                    timeout=toml.test_timeout_s,
                )
            except FileNotFoundError as exc:
                return False, f"Test command not found {argv[0]!r}: {exc}"
            except subprocess.TimeoutExpired:
                return False, f"Test command timed out after {toml.test_timeout_s}s: {cmd_str}"
            combined = (result.stdout or "") + (result.stderr or "")
            outputs.append(f"$ {cmd_str}\n{combined}")
            if result.returncode != 0:
                return False, f"Tests failed: {cmd_str}\n{combined}".strip()
        return True, "\n".join(outputs)


DEFAULT_FORMAL_COMMAND = "canything formal ."


class FormalRunner:
    """Runs the project's formal verification when [formal] enabled = true.

    Off by default: formal proofs are opt-in per project. The command is
    whatever the project's proof tool takes (`canything formal .`, a testme
    script, a Lean build); its failure blocks the release, like a test.
    """

    def __init__(self, config: Config) -> None:
        self._config = config

    def run(self, project_path: str, toml: TomlConfig) -> tuple[bool, str]:
        if not toml.formal_enabled:
            return True, "Formal verification not enabled ([formal] enabled = false)"
        command = (toml.formal_command or DEFAULT_FORMAL_COMMAND).strip()
        if not command:
            return False, "Invalid formal command: empty string"
        try:
            argv = shlex.split(command)
        except ValueError as exc:
            return False, f"Invalid formal command {command!r}: {exc}"
        if not argv:
            return False, f"Invalid formal command: {command!r}"
        try:
            result = subprocess.run(
                argv,
                cwd=project_path,
                capture_output=True,
                text=True,
                check=False,
                shell=False,
                timeout=toml.formal_timeout_s,
            )
        except FileNotFoundError as exc:
            return False, f"Formal command not found {argv[0]!r}: {exc}"
        except subprocess.TimeoutExpired:
            return False, f"Formal check timed out after {toml.formal_timeout_s}s: {command}"
        combined = (result.stdout or "") + (result.stderr or "")
        if result.returncode != 0:
            return False, f"Formal verification failed: {command}\n{combined}".strip()
        return True, f"$ {command}\n{combined}"

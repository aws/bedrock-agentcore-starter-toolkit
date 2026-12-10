"""Exercise the first import in a fresh interpreter, as in a script or a notebook kernel."""

import os
import subprocess
import sys
import sysconfig
from pathlib import Path

import pytest

WARNING = "FutureWarning: The Bedrock AgentCore Starter Toolkit is deprecated."


@pytest.mark.parametrize(
    ("script_name", "first_import"),
    [
        ("example.py", "from bedrock_agentcore_starter_toolkit import Runtime"),
        ("example.py", "from bedrock_agentcore_starter_toolkit.notebook import Evaluation"),
        ("example.py", "from bedrock_agentcore_starter_toolkit.operations.gateway.client import GatewayClient"),
        # A user's Python program can have the same name as the CLI.
        ("agentcore", "from bedrock_agentcore_starter_toolkit.utils.runtime.config import load_config"),
    ],
)
def test_first_sdk_import_warns_at_caller(script_name, first_import, tmp_path, monkeypatch):
    monkeypatch.delenv("PYTHONWARNINGS", raising=False)
    script = tmp_path / script_name
    script.write_text(
        f"{first_import}\n"
        "from bedrock_agentcore_starter_toolkit import Evaluation, Memory, Observability, ReferenceInputs, Runtime\n"
        "from bedrock_agentcore_starter_toolkit.operations.memory.manager import MemoryManager\n"
        "from bedrock_agentcore_starter_toolkit.operations.policy.client import PolicyClient\n"
        "Runtime()\n"
    )
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, check=True)
    assert result.stderr.count(WARNING) == 1
    assert f"{script}:1: {WARNING}" in result.stderr
    assert "Boto3" in result.stderr


@pytest.mark.parametrize("module_entry_point", [False, True], ids=["console-script", "python-module"])
def test_cli_uses_existing_banner(module_entry_point, monkeypatch):
    monkeypatch.delenv("AGENTCORE_SUPPRESS_RECOMMENDATION", raising=False)
    monkeypatch.setenv("PYTHONWARNINGS", "error:The Bedrock AgentCore Starter Toolkit:FutureWarning")
    if module_entry_point:
        command = [sys.executable, "-m", "bedrock_agentcore_starter_toolkit.cli.cli"]
    else:
        command = [str(Path(sysconfig.get_path("scripts")) / ("agentcore.exe" if os.name == "nt" else "agentcore"))]
    result = subprocess.run([*command, "dev", "--help"], capture_output=True, text=True, check=True)
    assert "DEPRECATED: Bedrock AgentCore Starter Toolkit." in result.stderr

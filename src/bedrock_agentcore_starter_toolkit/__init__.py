"""BedrockAgentCore Starter Toolkit."""

import sys
import warnings
from importlib.metadata import PackageNotFoundError, files
from pathlib import Path

from .notebook import Evaluation, Memory, Observability, ReferenceInputs, Runtime

__all__ = ["Runtime", "Observability", "Evaluation", "Memory", "ReferenceInputs"]


def _is_cli_invocation() -> bool:
    """Recognize the console script and Python's module entry point, which show the CLI banner."""
    if not sys.argv:
        return False
    launcher = Path(sys.argv[0])
    if launcher.name == "-m":
        return "bedrock_agentcore_starter_toolkit.cli.cli" in sys.orig_argv
    if launcher.name not in {"agentcore", "agentcore.exe", "agentcore-script.py", "agentcore-script.pyw"}:
        return False

    # A Python application can also be named agentcore. Only skip the installed toolkit launcher.
    try:
        installed_files = files("bedrock-agentcore-starter-toolkit") or ()
    except PackageNotFoundError:
        return False
    return any(path.locate().resolve() == launcher.resolve() for path in installed_files if path.name == launcher.name)


if not _is_cli_invocation():
    warnings.warn(
        "The Bedrock AgentCore Starter Toolkit is deprecated. "
        "Use the AgentCore Python SDK (bedrock-agentcore) for agent code, Boto3 for service API calls, "
        "or the AgentCore CLI (https://github.com/aws/agentcore-cli) for new projects.",
        FutureWarning,
        stacklevel=2,
    )

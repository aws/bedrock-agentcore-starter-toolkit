"""Shared AgentCore CLI migration recommendation.

The starter toolkit is no longer the recommended entry point; the AgentCore CLI
(``@aws/agentcore``) is. This module is the single source of truth for that
message so every surface (the per-command banner and the ``create`` success
screen) and the install/uninstall commands stay in sync.
"""

import os

from rich.console import Console

INSTALL_CMD = "npm install -g @aws/agentcore"
UNINSTALL_CMD = "pip uninstall bedrock-agentcore-starter-toolkit"

SUPPRESS_ENV_VAR = "AGENTCORE_SUPPRESS_RECOMMENDATION"
DEPRECATION_NOTICE = "[yellow bold]DEPRECATED: Bedrock AgentCore Starter Toolkit.[/yellow bold]"


def is_recommendation_suppressed() -> bool:
    """Return True when the user has opted out of the recommendation."""
    return os.environ.get(SUPPRESS_ENV_VAR, "").lower() in ("1", "true", "yes")


def recommendation_text() -> str:
    """Rich-markup recommendation block recommending the AgentCore CLI."""
    return (
        f"\n{DEPRECATION_NOTICE}\n"
        "[yellow bold]   Please use the AgentCore CLI (@aws/agentcore) to create, develop, and deploy agents on"
        " Amazon Bedrock AgentCore.[/yellow bold]\n"
        "\n"
        f"[yellow]   When ready to switch, uninstall the Starter Toolkit:[/yellow] [cyan]{UNINSTALL_CMD}[/cyan]\n"
        f"[yellow]   To install the AgentCore CLI:[/yellow] [cyan]{INSTALL_CMD}[/cyan]\n"
        "[yellow]   Start a new CLI project outside your toolkit project:[/yellow] [cyan]agentcore create[/cyan]\n"
        f"[dim]   Set {SUPPRESS_ENV_VAR}=1 to silence this warning.[/dim]\n"
    )


def print_recommendation(console: Console, *, short: bool = False) -> None:
    """Print the recommendation to ``console`` unless the user suppressed it."""
    if is_recommendation_suppressed():
        return
    if short:
        console.print(
            f"{DEPRECATION_NOTICE}\nUse the AgentCore CLI for new projects: https://github.com/aws/agentcore-cli"
        )
    else:
        console.print(recommendation_text())

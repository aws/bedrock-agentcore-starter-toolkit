"""BedrockAgentCore CLI main module."""

import typer
from rich.console import Console
from typer.core import TyperGroup

from ..cli.evaluation.commands import evaluation_app
from ..cli.gateway.commands import (
    create_mcp_gateway,
    create_mcp_gateway_target,
    gateway_app,
)
from ..cli.memory.commands import memory_app
from ..cli.observability.commands import observability_app
from ..cli.policy.commands import policy_app
from ..utils.logging_config import setup_toolkit_logging
from .create.commands import create_app
from .create.import_agent.commands import import_agent
from .identity.commands import identity_app
from .recommendation import print_recommendation
from .runtime.commands import (
    configure_app,
    deploy,
    destroy,
    invoke,
    status,
    stop_session,
)
from .runtime.dev_command import dev

_stderr_console = Console(stderr=True)


class _StarterToolkitGroup(TyperGroup):
    """Identify this CLI even when top-level help or a usage error ends parsing."""

    def make_context(self, info_name, args, parent=None, **extra):
        """Print the full banner for commands and a short notice for the root invocation."""
        if not extra.get("resilient_parsing"):
            command_args = args[1:] if args[:1] == ["--"] else args
            print_recommendation(_stderr_console, short=not command_args or command_args[0] not in self.commands)
        return super().make_context(info_name, args, parent=parent, **extra)


app = typer.Typer(
    name="agentcore",
    help="BedrockAgentCore CLI",
    cls=_StarterToolkitGroup,
    invoke_without_command=True,
    add_completion=False,
    rich_markup_mode="rich",
)

# Setup centralized logging for CLI
setup_toolkit_logging(mode="cli")

app.add_typer(create_app, name="create")
create_app.command("import")(import_agent)
app.command("dev")(dev)
app.command("deploy")(deploy)
app.command("invoke")(invoke)
app.command("status")(status)
app.command("destroy")(destroy)
app.command("stop-session")(stop_session)
app.add_typer(configure_app)

# Services
app.add_typer(identity_app, name="identity")
app.add_typer(gateway_app, name="gateway")
app.add_typer(memory_app, name="memory")
app.add_typer(observability_app, name="obs")
app.add_typer(policy_app, name="policy")
app.add_typer(evaluation_app, name="eval")
app.command("create_mcp_gateway")(create_mcp_gateway)
app.command("create_mcp_gateway_target")(create_mcp_gateway_target)

# Hidden Aliases
app.command("launch", hidden=True)(deploy)
app.command("import-agent", hidden=True)(import_agent)


def main():  # pragma: no cover
    """Entry point for the CLI application."""
    app()


if __name__ == "__main__":  # pragma: no cover
    main()

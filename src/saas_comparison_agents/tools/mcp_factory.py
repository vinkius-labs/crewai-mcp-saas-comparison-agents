"""MCP Server Factory — builds MCP URL lists from environment variables.

Each Vinkius MCP server has a unique URL with an embedded auth token.
This factory reads the URLs from environment variables and groups them
by agent role so crews can connect to the right set of MCP servers.

Usage:
    from saas_comparison_agents.tools.mcp_factory import get_research_mcps

    agent = Agent(
        role="Researcher",
        mcps=get_research_mcps(),
        ...
    )
"""

from __future__ import annotations

import os
from pathlib import Path

import yaml
from rich.console import Console

console = Console()

# Path to the MCP servers registry
_CONFIG_DIR = Path(__file__).parent.parent / "config"
_MCP_REGISTRY = _CONFIG_DIR / "mcp_servers.yaml"


def _load_registry() -> dict:
    """Load the MCP server registry from YAML."""
    with open(_MCP_REGISTRY) as f:
        return yaml.safe_load(f)


def _get_mcp_urls(group: str) -> list[str]:
    """Get MCP URLs for a specific agent group.

    Reads the registry, resolves env vars, and returns a list of
    URLs that the agent can connect to via the `mcps=` field.

    Args:
        group: One of 'research', 'sentiment', 'seo'.

    Returns:
        List of MCP server URLs.
    """
    registry = _load_registry()
    servers = registry.get(group, [])
    urls = []

    for server in servers:
        env_var = server["env_var"]
        url = os.getenv(env_var)

        if not url or "REPLACE_ME" in url:
            console.print(
                f"  [yellow]⚠ {server['name']}:[/yellow] "
                f"[dim]{env_var} not configured — skipping[/dim]"
            )
            continue

        urls.append(url)
        console.print(
            f"  [green]✓ {server['name']}:[/green] [dim]connected[/dim]"
        )

    return urls


def get_research_mcps() -> list[str]:
    """Get MCP URLs for the Market Researcher agent.

    Includes: Crunchbase, SimilarWeb, Product Hunt, BuiltWith, Firecrawl.
    """
    console.print("\n[bold blue]🔍 Loading Research MCP Servers...[/bold blue]")
    return _get_mcp_urls("research")


def get_sentiment_mcps() -> list[str]:
    """Get MCP URLs for the Sentiment Analyst agent.

    Includes: X/Twitter, Hacker News, Exa AI.
    """
    console.print("\n[bold magenta]💬 Loading Sentiment MCP Servers...[/bold magenta]")
    return _get_mcp_urls("sentiment")


def get_seo_mcps() -> list[str]:
    """Get MCP URLs for the SEO Strategist & Copywriter agent.

    Includes: SEMrush, SerpAPI.
    """
    console.print("\n[bold cyan]✍️  Loading SEO MCP Servers...[/bold cyan]")
    return _get_mcp_urls("seo")


def validate_environment() -> bool:
    """Validate that all required environment variables are set.

    Returns:
        True if at least Gemini + 1 MCP per agent group are configured.
    """
    console.print("\n[bold]🔐 Validating environment...[/bold]\n")

    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key or gemini_key == "your_gemini_api_key_here":
        console.print("[red]✗ GEMINI_API_KEY not configured[/red]")
        console.print("  Get your free key at: https://aistudio.google.com/apikey")
        return False
    console.print("[green]✓ GEMINI_API_KEY configured[/green]")

    registry = _load_registry()
    all_ok = True

    for group_name, servers in registry.items():
        configured = 0
        for server in servers:
            url = os.getenv(server["env_var"], "")
            if url and "REPLACE_ME" not in url:
                configured += 1

        if configured == 0:
            console.print(
                f"[red]✗ No MCP servers configured for '{group_name}' agent group[/red]"
            )
            all_ok = False
        else:
            console.print(
                f"[green]✓ {group_name}: {configured}/{len(servers)} MCP servers configured[/green]"
            )

    if not all_ok:
        console.print(
            "\n[yellow]💡 Copy .env.example to .env and add your Vinkius MCP URLs.[/yellow]"
        )
        console.print("[yellow]   Get MCP servers at: https://vinkius.com[/yellow]")

    return all_ok

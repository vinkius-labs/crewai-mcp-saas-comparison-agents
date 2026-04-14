"""CLI entry point — beautiful command-line interface.

Usage:
    # Compare two SaaS products
    python -m saas_comparison_agents.main compare "HubSpot" "Salesforce"

    # Validate your environment configuration
    python -m saas_comparison_agents.main validate

    # Show version and info
    python -m saas_comparison_agents.main info
"""

from __future__ import annotations

import sys
from pathlib import Path

import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from saas_comparison_agents import __version__

# Load .env from project root
_PROJECT_ROOT = Path(__file__).parent.parent.parent
load_dotenv(_PROJECT_ROOT / ".env")

console = Console()
app = typer.Typer(
    name="saas-compare",
    help="🤖 AI agent crew that generates data-driven B2B SaaS comparison articles.",
    add_completion=False,
)


@app.command()
def compare(
    software_a: str = typer.Argument(..., help="First SaaS product (e.g., 'HubSpot')"),
    software_b: str = typer.Argument(..., help="Second SaaS product (e.g., 'Salesforce')"),
):
    """Generate a data-driven comparison article for two SaaS products.

    Uses 3 AI agents with 10 MCP servers to research, analyze sentiment,
    and write an SEO-optimized article.
    """
    from saas_comparison_agents.flow import SaaSVersusFlow
    from saas_comparison_agents.state import VersusFlowState
    from saas_comparison_agents.tools.mcp_factory import validate_environment

    # Validate environment first
    if not validate_environment():
        console.print("\n[red]❌ Environment validation failed. Fix the issues above and try again.[/red]")
        raise typer.Exit(code=1)

    console.print()

    # Create and run the flow
    flow = SaaSVersusFlow()
    flow.state = VersusFlowState(
        software_a=software_a,
        software_b=software_b,
    )

    try:
        flow.kickoff()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠ Comparison interrupted by user.[/yellow]")
        raise typer.Exit(code=130)
    except Exception as e:
        console.print(f"\n[red]❌ Error during comparison: {e}[/red]")
        console.print("[dim]Run with CREWAI_DEBUG=1 for detailed logs.[/dim]")
        raise typer.Exit(code=1)

    if flow.state.is_complete:
        console.print(f"\n[bold green]🎉 Done! Article saved to: {flow.state.output_path}[/bold green]")
    else:
        console.print("\n[yellow]⚠ Flow completed but article may be incomplete.[/yellow]")


@app.command()
def validate():
    """Validate your environment configuration.

    Checks that GEMINI_API_KEY and Vinkius MCP URLs are properly configured.
    """
    from saas_comparison_agents.tools.mcp_factory import validate_environment

    if validate_environment():
        console.print("\n[bold green]✅ Environment is ready![/bold green]")
        console.print("[dim]Run: saas-compare compare 'HubSpot' 'Salesforce'[/dim]")
    else:
        console.print("\n[red]❌ Fix the issues above before running a comparison.[/red]")
        raise typer.Exit(code=1)


@app.command()
def info():
    """Show project information and architecture overview."""
    console.print(
        Panel(
            f"[bold]CrewAI MCP SaaS Comparison Agents[/bold] v{__version__}\n\n"
            f"AI agent crew that generates data-driven B2B SaaS\n"
            f"comparison articles using real data from MCP servers.\n\n"
            f"[dim]Powered by CrewAI + Vinkius AI Gateway + Google Gemini[/dim]",
            border_style="blue",
        )
    )

    # Architecture table
    table = Table(title="Agent Pipeline", show_header=True, header_style="bold")
    table.add_column("Phase", style="bold")
    table.add_column("Agent", style="cyan")
    table.add_column("MCP Servers", style="green")
    table.add_column("Purpose")

    table.add_row(
        "1️⃣",
        "Market Researcher",
        "Crunchbase, SimilarWeb,\nProduct Hunt, BuiltWith, Firecrawl",
        "Company data, features,\npricing, tech stack",
    )
    table.add_row(
        "2️⃣",
        "Sentiment Analyst",
        "X/Twitter, Hacker News,\nExa AI",
        "User opinions, complaints,\npraises, quotes",
    )
    table.add_row(
        "3️⃣",
        "SEO Copywriter",
        "SEMrush, SerpAPI",
        "Keyword research,\narticle generation",
    )

    console.print(table)

    console.print("\n[bold]Quick Start:[/bold]")
    console.print("  1. cp .env.example .env")
    console.print("  2. Add your GEMINI_API_KEY and Vinkius MCP URLs")
    console.print("  3. saas-compare compare 'HubSpot' 'Salesforce'")
    console.print(f"\n[dim]GitHub: github.com/vinkius-labs/crewai-mcp-saas-comparison-agents[/dim]")


if __name__ == "__main__":
    app()

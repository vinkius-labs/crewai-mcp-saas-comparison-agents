"""Flow orchestration — manages the full comparison pipeline.

The SaaSVersusFlow uses CrewAI Flows to:
1. Initialize state with the two software names
2. Run the research crew
3. Run the sentiment crew
4. Run the SEO article crew
5. Export the final article to a markdown file

State is managed via Pydantic models for type safety.
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

from crewai.flow.flow import Flow, listen, start
from rich.console import Console
from rich.panel import Panel

from saas_comparison_agents.crew import SaaSComparisonCrew
from saas_comparison_agents.state import VersusFlowState

console = Console()

# Output directory for generated articles
OUTPUT_DIR = Path(__file__).parent.parent.parent / "output"


class SaaSVersusFlow(Flow[VersusFlowState]):
    """Orchestrates the 3-phase SaaS comparison pipeline.

    Flow Steps:
        initialize → run_comparison_crew → export_article
    """

    @start()
    def initialize(self):
        """Set up the flow state with input software names."""
        console.print(
            Panel(
                f"[bold green]🚀 Starting SaaS Comparison[/bold green]\n\n"
                f"  [bold]{self.state.software_a}[/bold] vs [bold]{self.state.software_b}[/bold]\n\n"
                f"  [dim]Using CrewAI + Vinkius MCP + Google Gemini[/dim]",
                title="[bold]CrewAI MCP SaaS Comparison Agents[/bold]",
                border_style="green",
            )
        )

    @listen(initialize)
    def run_comparison_crew(self):
        """Execute the full 3-agent comparison crew.

        The crew runs sequentially:
        1. Market Researcher (5 MCP servers)
        2. Sentiment Analyst (3 MCP servers)
        3. SEO Copywriter (2 MCP servers)
        """
        console.print("\n[bold yellow]⚡ Launching crew...[/bold yellow]\n")

        current_year = datetime.now().year
        inputs = {
            "software_a": self.state.software_a,
            "software_b": self.state.software_b,
            "year": str(current_year),
        }

        crew_instance = SaaSComparisonCrew()
        result = crew_instance.crew().kickoff(inputs=inputs)

        # Store the raw article output
        self.state.article_markdown = result.raw
        self.state.research_raw = str(result.tasks_output[0]) if len(result.tasks_output) > 0 else ""
        self.state.sentiment_raw = str(result.tasks_output[1]) if len(result.tasks_output) > 1 else ""

    @listen(run_comparison_crew)
    def export_article(self):
        """Save the final article as a markdown file."""
        # Generate filename from software names
        slug_a = re.sub(r"[^a-z0-9]+", "-", self.state.software_a.lower()).strip("-")
        slug_b = re.sub(r"[^a-z0-9]+", "-", self.state.software_b.lower()).strip("-")
        filename = f"{slug_a}-vs-{slug_b}.md"

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        output_path = OUTPUT_DIR / filename

        # Add metadata header
        article_with_meta = (
            f"---\n"
            f"title: \"{self.state.software_a} vs {self.state.software_b}\"\n"
            f"generated: \"{datetime.now().isoformat()}\"\n"
            f"generator: crewai-mcp-saas-comparison-agents\n"
            f"mcps_used: 10\n"
            f"llm: gemini-2.0-flash\n"
            f"---\n\n"
            f"{self.state.article_markdown}"
        )

        output_path.write_text(article_with_meta, encoding="utf-8")
        self.state.output_path = str(output_path)
        self.state.is_complete = True

        console.print(
            Panel(
                f"[bold green]✅ Article generated successfully![/bold green]\n\n"
                f"  📄 [bold]{output_path}[/bold]\n"
                f"  📏 {len(self.state.article_markdown.split())} words\n"
                f"  🤖 3 agents × 10 MCP servers\n"
                f"  ⚡ Powered by Google Gemini + Vinkius AI Gateway",
                title="[bold]Output[/bold]",
                border_style="green",
            )
        )

"""Crew definition — the 3-agent SaaS comparison team.

This module defines the CrewAI crew with three specialized agents:
1. Market Researcher — gathers company data via MCP tools
2. Sentiment Analyst — analyzes real user opinions via social MCP tools
3. SEO Copywriter — writes the final comparison article using SEO MCP tools

Each agent connects to Vinkius MCP servers via the `mcps` field.
"""

from __future__ import annotations

import os

from crewai import Agent, Crew, LLM, Process, Task
from crewai.project import CrewBase, agent, crew, task

from saas_comparison_agents.tools.mcp_factory import (
    get_research_mcps,
    get_sentiment_mcps,
    get_seo_mcps,
)


@CrewBase
class SaaSComparisonCrew:
    """B2B SaaS Comparison Crew — 3 agents, 10 MCP servers, 1 article.

    This crew orchestrates the end-to-end comparison pipeline:
    Research → Sentiment Analysis → SEO Article Generation.
    """

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        """Initialize the crew with Gemini LLM."""
        self.gemini_llm = LLM(
            model="gemini/gemini-2.0-flash",
            api_key=os.getenv("GEMINI_API_KEY"),
        )

    # ── Agents ──────────────────────────────────────────────

    @agent
    def market_researcher(self) -> Agent:
        """Agent 1: Senior B2B SaaS Market Research Analyst.

        Connected to: Crunchbase, SimilarWeb, Product Hunt,
        BuiltWith, Firecrawl via Vinkius MCP.
        """
        return Agent(
            config=self.agents_config["market_researcher"],
            llm=self.gemini_llm,
            mcps=get_research_mcps(),
        )

    @agent
    def sentiment_analyst(self) -> Agent:
        """Agent 2: Real User Sentiment Intelligence Analyst.

        Connected to: X/Twitter, Hacker News, Exa AI
        via Vinkius MCP.
        """
        return Agent(
            config=self.agents_config["sentiment_analyst"],
            llm=self.gemini_llm,
            mcps=get_sentiment_mcps(),
        )

    @agent
    def seo_copywriter(self) -> Agent:
        """Agent 3: SEO & Conversion Copywriter.

        Connected to: SEMrush, SerpAPI via Vinkius MCP.
        """
        return Agent(
            config=self.agents_config["seo_copywriter"],
            llm=self.gemini_llm,
            mcps=get_seo_mcps(),
        )

    # ── Tasks ───────────────────────────────────────────────

    @task
    def research_software_profiles(self) -> Task:
        """Phase 1: Research both software products."""
        return Task(
            config=self.tasks_config["research_software_profiles"],
        )

    @task
    def analyze_user_sentiment(self) -> Task:
        """Phase 2: Analyze real user sentiment."""
        return Task(
            config=self.tasks_config["analyze_user_sentiment"],
        )

    @task
    def write_comparison_article(self) -> Task:
        """Phase 3: Write the SEO-optimized comparison article."""
        return Task(
            config=self.tasks_config["write_comparison_article"],
        )

    # ── Crew ────────────────────────────────────────────────

    @crew
    def crew(self) -> Crew:
        """Assemble the full comparison crew.

        Process is sequential: research feeds into sentiment,
        which feeds into the final article.
        """
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

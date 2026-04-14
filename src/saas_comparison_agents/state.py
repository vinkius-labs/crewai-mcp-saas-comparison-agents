"""Pydantic state models for the SaaS comparison flow.

These models define the structured state that flows through the
multi-agent pipeline: Research → Sentiment → SEO Article.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class SoftwareProfile(BaseModel):
    """Comprehensive profile of a B2B SaaS product."""

    name: str = ""
    description: str = ""
    website: str = ""
    founded_year: str = ""
    headquarters: str = ""
    employees_range: str = ""
    features: list[str] = Field(default_factory=list)
    pricing_tiers: list[str] = Field(default_factory=list)
    tech_stack: list[str] = Field(default_factory=list)
    funding_total: str = ""
    last_funding_round: str = ""
    traffic_rank: str = ""
    monthly_visits: str = ""
    top_markets: list[str] = Field(default_factory=list)
    integrations: list[str] = Field(default_factory=list)


class SentimentReport(BaseModel):
    """User sentiment analysis for a single software product."""

    software_name: str = ""
    total_mentions_analyzed: int = 0
    positive_percentage: float = 0.0
    negative_percentage: float = 0.0
    neutral_percentage: float = 0.0
    top_complaints: list[str] = Field(default_factory=list)
    top_praises: list[str] = Field(default_factory=list)
    user_quotes: list[str] = Field(default_factory=list)
    sources_analyzed: list[str] = Field(default_factory=list)


class SEOData(BaseModel):
    """SEO intelligence for the comparison keyword."""

    primary_keyword: str = ""
    keyword_difficulty: str = ""
    monthly_search_volume: str = ""
    current_serp_competitors: list[str] = Field(default_factory=list)
    content_gaps: list[str] = Field(default_factory=list)
    recommended_word_count: int = 2500
    secondary_keywords: list[str] = Field(default_factory=list)


class VersusFlowState(BaseModel):
    """Full state for the SaaS comparison pipeline.

    This is the structured state passed through CrewAI Flow steps.
    Each agent enriches its section, and the final step assembles
    the article from all collected data.
    """

    # Input
    software_a: str = ""
    software_b: str = ""

    # Phase 1 — Market Research
    profile_a: SoftwareProfile = Field(default_factory=SoftwareProfile)
    profile_b: SoftwareProfile = Field(default_factory=SoftwareProfile)
    research_raw: str = ""

    # Phase 2 — Sentiment Analysis
    sentiment_a: SentimentReport = Field(default_factory=SentimentReport)
    sentiment_b: SentimentReport = Field(default_factory=SentimentReport)
    sentiment_raw: str = ""

    # Phase 3 — SEO & Article
    seo_data: SEOData = Field(default_factory=SEOData)
    article_markdown: str = ""

    # Metadata
    is_complete: bool = False
    output_path: str = ""

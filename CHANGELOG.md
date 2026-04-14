# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-04-14

### Added

- Three-agent CrewAI pipeline: Market Researcher, Sentiment Analyst, SEO Copywriter
- Integration with 10 MCP servers via [Vinkius AI Gateway](https://vinkius.com):
  - [crunchbase-mcp](https://vinkius.com/en/apps/crunchbase-mcp) — company funding, valuation, headcount
  - [similarweb-analytics-mcp](https://vinkius.com/en/apps/similarweb-analytics-mcp) — web traffic and market share
  - [product-hunt-mcp](https://vinkius.com/en/apps/product-hunt-mcp) — product launches and positioning
  - [builtwith-tech-lookup-mcp](https://vinkius.com/en/apps/builtwith-tech-lookup-mcp) — technology stack detection
  - [firecrawl-mcp](https://vinkius.com/en/apps/firecrawl-mcp) — pricing page and documentation scraping
  - [x-twitter-mcp](https://vinkius.com/en/apps/x-twitter-mcp) — social mentions and sentiment
  - [hacker-news-mcp](https://vinkius.com/en/apps/hacker-news-mcp) — technical community discussions
  - [exa-ai-mcp](https://vinkius.com/en/apps/exa-ai-mcp) — semantic search across Reddit and forums
  - [semrush-mcp](https://vinkius.com/en/apps/semrush-mcp) — keyword research and SERP analysis
  - [serpapi-mcp](https://vinkius.com/en/apps/serpapi-mcp) — live SERP features and competitor data
- Google Gemini 2.0 Flash as the LLM (free tier compatible)
- CrewAI Flows with Pydantic structured state management
- CLI interface with three commands: `compare`, `validate`, `info`
- Rich console output with progress panels
- YAML-based configuration for agents, tasks, and MCP server registry
- MCP factory with automatic environment variable resolution
- Jinja2 article template with SEO frontmatter
- Markdown article output with YAML metadata headers
- Environment validation with per-server status reporting
- Rate limiting (`max_rpm=10`) to stay within Gemini free tier limits

### Architecture

- Sequential three-phase pipeline: Research → Sentiment → Article
- Each agent uses native CrewAI `mcps=` field for MCP server connections
- SSE transport to Vinkius AI Gateway endpoints
- Structured state passing between phases via Pydantic models
- Configuration/code separation via YAML + `@CrewBase` decorators

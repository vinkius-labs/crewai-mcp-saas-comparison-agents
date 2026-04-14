# Contributing to CrewAI MCP SaaS Comparison Agents

Thank you for your interest in contributing to this project. This document provides guidelines and information to help you get started.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and constructive environment for everyone. We do not tolerate harassment, discrimination, or disruptive behavior of any kind.

## How to Contribute

### Reporting Issues

Before creating a new issue, please search existing issues to avoid duplicates. When filing a bug report, include:

- A clear and descriptive title
- Steps to reproduce the behavior
- Expected behavior vs. actual behavior
- Your environment (Python version, OS, CrewAI version)
- Relevant log output (set `CREWAI_DEBUG=1` for detailed logs)

### Suggesting Enhancements

Enhancement suggestions are welcome. Please open an issue with:

- A clear description of the proposed change
- The motivation and use case
- Any alternative approaches you considered

### Submitting Pull Requests

1. **Fork** the repository and create your branch from `main`
2. **Install** the development environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e ".[dev]"
   ```

3. **Make** your changes, following the code style guidelines below
4. **Run** the linter to ensure code quality:

   ```bash
   ruff check src/
   ruff format src/
   ```

5. **Commit** your changes using conventional commit messages:

   ```
   feat: add new MCP server integration for G2 reviews
   fix: handle timeout when MCP server is unreachable
   docs: update FAQ with new LLM configuration options
   ```

6. **Push** your branch and open a Pull Request against `main`

## Code Style

- Python 3.11+ features are encouraged (type hints, `list[]` syntax, etc.)
- Maximum line length: 120 characters
- Use [Ruff](https://docs.astral.sh/ruff/) for linting and formatting
- Follow the existing project structure and naming conventions
- All new configuration should go through YAML files, not hardcoded in Python

## Adding a New MCP Server

To add a new MCP server to the pipeline:

1. Add the server entry to `src/saas_comparison_agents/config/mcp_servers.yaml` under the appropriate agent group (`research`, `sentiment`, or `seo`)
2. Add the corresponding environment variable to `.env.example`
3. The MCP factory (`tools/mcp_factory.py`) will automatically pick up the new server
4. Update the MCP server table in `README.md` with a link to the server's page on the [Vinkius AI Gateway](https://vinkius.com)

## Adding a New Agent

To add a fourth agent to the pipeline:

1. Define the agent in `config/agents.yaml`
2. Define its task in `config/tasks.yaml`
3. Add the corresponding `@agent` and `@task` methods in `crew.py`
4. If the agent needs new MCP servers, add a new group in `mcp_servers.yaml` and a corresponding factory function in `mcp_factory.py`
5. Update the state models in `state.py` if the agent produces new data

## Project Architecture

The codebase follows the standard CrewAI project structure:

- **Configuration** is declarative (YAML files for agents, tasks, and MCP servers)
- **State** flows through Pydantic models for type safety
- **Orchestration** uses CrewAI Flows with `@start` and `@listen` decorators
- **MCP connections** are resolved at runtime from environment variables

Understanding this separation is key to making clean contributions.

## Questions

If you have questions about contributing, open a [Discussion](https://github.com/vinkius-labs/crewai-mcp-saas-comparison-agents/discussions) or reach out via the issue tracker.

---

Thank you for helping improve this project.

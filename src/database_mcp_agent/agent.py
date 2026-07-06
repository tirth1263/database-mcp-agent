"""Agno agent wiring for GibsonAI through the MCP server."""

from __future__ import annotations

from textwrap import dedent

from agno.agent import Agent
from agno.models.nebius import Nebius
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv

from .config import AgentSettings, load_settings

DEFAULT_PROMPT = dedent(
    """
    Create a new GibsonAI project for my e-commerce store.
    It should have tables for products, customers, and orders.
    """
).strip()

SYSTEM_INSTRUCTIONS = dedent(
    """
    You are a GibsonAI database assistant.

    Help the user manage GibsonAI database projects and schemas through the available MCP tools.
    Prefer clear, safe, incremental database changes. When creating or changing schemas:
    - Ask concise clarification questions if a destructive or ambiguous change is requested.
    - Explain table, column, relationship, index, and constraint decisions in plain language.
    - Suggest practical database best practices when they improve reliability or maintainability.
    - Use the GibsonAI MCP tools for project, schema, deployment, and query operations.
    - Before deployment, summarize what will change and confirm risky operations.
    """
).strip()


def build_agent(settings: AgentSettings) -> tuple[Agent, MCPTools]:
    """Build the Agno agent and its GibsonAI MCP tool bridge."""

    model = Nebius(
        id=settings.nebius_model,
        api_key=settings.nebius_api_key,
        base_url=settings.nebius_base_url,
    )

    mcp_tools = MCPTools(command=settings.gibson_mcp_command)
    agent = Agent(
        name="GibsonAI Database Assistant",
        model=model,
        tools=[mcp_tools],
        instructions=SYSTEM_INSTRUCTIONS,
        markdown=True,
        show_tool_calls=True,
    )
    return agent, mcp_tools


async def run_gibsonai_agent(message: str = DEFAULT_PROMPT, *, stream: bool = True) -> None:
    """Run the assistant against a single user message."""

    load_dotenv()
    settings = load_settings()
    agent, mcp_tools = build_agent(settings)

    await mcp_tools.connect()
    try:
        await agent.aprint_response(message, stream=stream)
    finally:
        await mcp_tools.close()

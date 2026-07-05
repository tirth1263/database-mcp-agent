"""Agno agent wired to the GibsonAI MCP server."""

from __future__ import annotations

from contextlib import asynccontextmanager, suppress
from typing import AsyncIterator, Optional

from agno.agent import Agent
from agno.models.nebius import Nebius
from agno.tools.mcp import MCPTools

from .config import Settings
from .prompts import ASSISTANT_INSTRUCTIONS


@asynccontextmanager
async def create_database_agent(settings: Optional[Settings] = None) -> AsyncIterator[Agent]:
    """Create a GibsonAI-enabled Agno agent and close MCP resources afterwards."""
    active_settings = settings or Settings.from_env()
    active_settings.validate()

    mcp_tools = MCPTools(
        active_settings.mcp_command,
        timeout_seconds=active_settings.mcp_timeout_seconds,
    )

    await mcp_tools.connect()
    try:
        yield Agent(
            name="GibsonAI Database Assistant",
            model=Nebius(
                id=active_settings.model_id,
                api_key=active_settings.nebius_api_key,
            ),
            tools=[mcp_tools],
            description="Conversational assistant for GibsonAI database projects and schemas.",
            instructions=ASSISTANT_INSTRUCTIONS,
            markdown=True,
            show_tool_calls=True,
        )
    finally:
        with suppress(Exception):
            await mcp_tools.close()


async def run_gibsonai_agent(
    message: str,
    settings: Optional[Settings] = None,
    stream: bool = True,
) -> None:
    """Run the database assistant for a single user message."""
    async with create_database_agent(settings) as agent:
        await agent.aprint_response(message, stream=stream)

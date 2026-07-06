"""Configuration helpers for the GibsonAI database assistant."""

from __future__ import annotations

import os
from dataclasses import dataclass

DEFAULT_MODEL_ID = "meta-llama/Meta-Llama-3.1-70B-Instruct"
DEFAULT_NEBIUS_BASE_URL = "https://api.studio.nebius.com/v1"
DEFAULT_GIBSON_MCP_COMMAND = "uvx --from gibson-cli@latest gibson mcp run"


@dataclass(frozen=True)
class AgentSettings:
    """Runtime settings loaded from environment variables."""

    nebius_api_key: str
    nebius_model: str = DEFAULT_MODEL_ID
    nebius_base_url: str = DEFAULT_NEBIUS_BASE_URL
    gibson_mcp_command: str = DEFAULT_GIBSON_MCP_COMMAND


def _read_env(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name, default)
    return value.strip() if isinstance(value, str) else value


def load_settings() -> AgentSettings:
    """Load required settings and raise a clear error when a secret is missing."""

    api_key = _read_env("NEBIUS_API_KEY")
    if not api_key:
        raise RuntimeError(
            "NEBIUS_API_KEY is required. Copy .env.example to .env and add your Nebius key."
        )

    return AgentSettings(
        nebius_api_key=api_key,
        nebius_model=_read_env("NEBIUS_MODEL", DEFAULT_MODEL_ID) or DEFAULT_MODEL_ID,
        nebius_base_url=_read_env("NEBIUS_BASE_URL", DEFAULT_NEBIUS_BASE_URL)
        or DEFAULT_NEBIUS_BASE_URL,
        gibson_mcp_command=_read_env("GIBSON_MCP_COMMAND", DEFAULT_GIBSON_MCP_COMMAND)
        or DEFAULT_GIBSON_MCP_COMMAND,
    )

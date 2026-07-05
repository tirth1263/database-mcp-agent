"""Runtime configuration for the Database MCP Agent."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

DEFAULT_MODEL_ID = "meta-llama/Meta-Llama-3.1-70B-Instruct"
DEFAULT_MCP_COMMAND = "uvx --from gibson-cli@latest gibson mcp run"
DEFAULT_TIMEOUT_SECONDS = 300


@dataclass(frozen=True)
class Settings:
    """Environment-backed settings for the GibsonAI assistant."""

    nebius_api_key: Optional[str]
    model_id: str = DEFAULT_MODEL_ID
    mcp_command: str = DEFAULT_MCP_COMMAND
    mcp_timeout_seconds: int = DEFAULT_TIMEOUT_SECONDS

    @classmethod
    def from_env(cls, env_file: Optional[str] = ".env") -> "Settings":
        """Load settings from an optional .env file and process environment."""
        if env_file:
            env_path = Path(env_file)
            if env_path.exists():
                load_dotenv(env_path)
            else:
                load_dotenv()
        else:
            load_dotenv()

        timeout_raw = os.getenv("MCP_TIMEOUT_SECONDS", str(DEFAULT_TIMEOUT_SECONDS))
        try:
            timeout_seconds = int(timeout_raw)
        except ValueError as exc:
            raise ValueError("MCP_TIMEOUT_SECONDS must be an integer.") from exc

        return cls(
            nebius_api_key=os.getenv("NEBIUS_API_KEY"),
            model_id=os.getenv("NEBIUS_MODEL_ID", DEFAULT_MODEL_ID),
            mcp_command=os.getenv("GIBSON_MCP_COMMAND", DEFAULT_MCP_COMMAND),
            mcp_timeout_seconds=timeout_seconds,
        )

    def validate(self) -> None:
        """Raise a helpful error before the model call if required settings are missing."""
        if not self.nebius_api_key:
            raise RuntimeError(
                "NEBIUS_API_KEY is missing. Copy .env.example to .env and add your "
                "Nebius Token Factory API key."
            )

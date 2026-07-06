from __future__ import annotations

import pytest

from database_mcp_agent.config import (
    DEFAULT_GIBSON_MCP_COMMAND,
    DEFAULT_MODEL_ID,
    DEFAULT_NEBIUS_BASE_URL,
    load_settings,
)


def test_load_settings_uses_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("NEBIUS_API_KEY", "test-key")
    monkeypatch.delenv("NEBIUS_MODEL", raising=False)
    monkeypatch.delenv("NEBIUS_BASE_URL", raising=False)
    monkeypatch.delenv("GIBSON_MCP_COMMAND", raising=False)

    settings = load_settings()

    assert settings.nebius_api_key == "test-key"
    assert settings.nebius_model == DEFAULT_MODEL_ID
    assert settings.nebius_base_url == DEFAULT_NEBIUS_BASE_URL
    assert settings.gibson_mcp_command == DEFAULT_GIBSON_MCP_COMMAND


def test_load_settings_requires_nebius_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("NEBIUS_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="NEBIUS_API_KEY is required"):
        load_settings()

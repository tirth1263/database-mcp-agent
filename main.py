"""Convenience entrypoint for running the Database MCP Agent."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from database_mcp_agent.cli import main  # noqa: E402


if __name__ == "__main__":
    main()

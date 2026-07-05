"""Command line interface for the Database MCP Agent."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path
from typing import List, Optional

from rich.console import Console
from rich.panel import Panel

from .agent import create_database_agent, run_gibsonai_agent
from .config import Settings
from .prompts import DEFAULT_MESSAGE

console = Console()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="database-mcp-agent",
        description="Chat with a GibsonAI database assistant powered by Agno and Nebius.",
    )
    parser.add_argument(
        "message",
        nargs="*",
        help="Prompt to send to the database assistant.",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Start a persistent terminal chat session.",
    )
    parser.add_argument(
        "--prompt-file",
        help="Read the prompt from a text file.",
    )
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Path to the environment file. Defaults to .env.",
    )
    parser.add_argument(
        "--no-stream",
        action="store_true",
        help="Disable streaming output.",
    )
    parser.add_argument(
        "--check-config",
        action="store_true",
        help="Validate configuration without starting the MCP server.",
    )
    return parser


def resolve_message(args: argparse.Namespace) -> str:
    if args.prompt_file:
        return Path(args.prompt_file).read_text(encoding="utf-8").strip()

    if args.message:
        return " ".join(args.message).strip()

    return DEFAULT_MESSAGE


async def run_interactive(settings: Settings, stream: bool) -> None:
    settings.validate()
    console.print(
        Panel.fit(
            "GibsonAI Database Assistant is ready. Type 'exit' or 'quit' to stop.",
            title="database-mcp-agent",
        )
    )
    async with create_database_agent(settings) as agent:
        while True:
            try:
                message = console.input("\n[bold cyan]You[/bold cyan]> ").strip()
            except (EOFError, KeyboardInterrupt):
                console.print()
                return

            if message.lower() in {"exit", "quit"}:
                return
            if not message:
                continue

            await agent.aprint_response(message, stream=stream)


async def async_main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    settings = Settings.from_env(args.env_file)

    if args.check_config:
        settings.validate()
        console.print("[green]Configuration looks good.[/green]")
        console.print(f"Model: {settings.model_id}")
        console.print(f"MCP command: {settings.mcp_command}")
        console.print(f"MCP timeout: {settings.mcp_timeout_seconds}s")
        return 0

    stream = not args.no_stream
    if args.interactive:
        await run_interactive(settings, stream=stream)
        return 0

    await run_gibsonai_agent(resolve_message(args), settings=settings, stream=stream)
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    return asyncio.run(async_main(argv))


if __name__ == "__main__":
    raise SystemExit(main())

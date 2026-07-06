"""Command-line interface for Database MCP Agent."""

from __future__ import annotations

import argparse
import asyncio
import sys

from .agent import DEFAULT_PROMPT, run_gibsonai_agent


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="database-mcp-agent",
        description="Run a GibsonAI database assistant powered by Agno and the GibsonAI MCP server.",
    )
    parser.add_argument(
        "message",
        nargs="*",
        help="Natural-language database request. Uses the default demo prompt when omitted.",
    )
    parser.add_argument(
        "--no-stream",
        action="store_true",
        help="Print the final response at once instead of streaming tokens.",
    )
    return parser.parse_args(argv)


def resolve_message(parts: list[str]) -> str:
    if parts:
        return " ".join(parts).strip()

    if not sys.stdin.isatty():
        stdin_message = sys.stdin.read().strip()
        if stdin_message:
            return stdin_message

    return DEFAULT_PROMPT


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    message = resolve_message(args.message)
    asyncio.run(run_gibsonai_agent(message, stream=not args.no_stream))


if __name__ == "__main__":
    main()

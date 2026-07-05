# Database MCP Agent

[![Python](https://img.shields.io/badge/Python-3.10%2B-2d3436)](https://www.python.org/)
[![Agno](https://img.shields.io/badge/Agent-Agno-0e8f83)](https://docs.agno.com/)
[![MCP](https://img.shields.io/badge/MCP-GibsonAI-e0a93d)](https://gibson.ai/)
[![Website](https://img.shields.io/badge/Website-Live-67d8f5)](https://tirth1263.github.io/database-mcp-agent/)

Database MCP Agent is a conversational AI assistant for GibsonAI database work. It lets you describe a database project in natural language, then uses Agno, Nebius, and the GibsonAI MCP server to help create projects, design schemas, deploy changes, inspect database structure, and query data.

Live website: https://tirth1263.github.io/database-mcp-agent/

Repository: https://github.com/tirth1263/database-mcp-agent

![Database MCP Agent hero](docs/assets/database-agent-hero.png)

## Why This Project Stands Out

Most database tools expect you to start with SQL, migrations, dashboards, and a lot of manual clicking. Database MCP Agent starts with intent.

Tell the agent what you are building, such as an e-commerce store, SaaS analytics app, blog platform, CRM, or marketplace. The assistant can turn that idea into a structured GibsonAI database workflow: projects, tables, fields, relationships, indexes, and deployment steps. It is designed for builders who want to move quickly without skipping database design fundamentals.

## Features

- Create GibsonAI projects from plain English prompts.
- Define and modify tables, columns, relationships, keys, constraints, and indexes.
- Deploy approved schema changes to hosted GibsonAI databases.
- Query and inspect database schemas and data through MCP tools.
- Get practical database design recommendations while you build.
- Run one-off prompts or start an interactive terminal chat.
- Configure the model, MCP command, and timeout through environment variables.

## Architecture

```text
User prompt
    |
    v
Agno Agent
    |
    v
Nebius Token Factory
meta-llama/Meta-Llama-3.1-70B-Instruct
    |
    v
Agno MCPTools
    |
    v
uvx --from gibson-cli@latest gibson mcp run
    |
    v
GibsonAI projects, schemas, deployments, and data
```

The project uses:

- **Agno** for the agent runtime and tool orchestration.
- **Nebius** for the hosted `meta-llama/Meta-Llama-3.1-70B-Instruct` model.
- **GibsonAI MCP server** through `gibson-cli` for database project and schema operations.
- **uv / uvx** for fast dependency and CLI execution.

## Prerequisites

- Python 3.10 or newer.
- A GibsonAI account: https://gibson.ai/
- A Nebius API key.
- `uv` and `uvx` installed.

Install `uv` if needed:

```bash
pip install uv
```

## Installation

Clone the repository:

```bash
git clone https://github.com/tirth1263/database-mcp-agent.git
cd database-mcp-agent
```

Create a virtual environment and install dependencies:

```bash
uv venv
```

On Windows:

```powershell
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the Python dependencies:

```bash
uv pip install -r requirements.txt
```

## Configure GibsonAI

Log in to GibsonAI through the CLI:

```bash
uvx --from gibson-cli@latest gibson auth login
```

The agent starts the GibsonAI MCP server with this command:

```bash
uvx --from gibson-cli@latest gibson mcp run
```

## Configure Nebius

Create a `.env` file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Add your Nebius key:

```env
NEBIUS_API_KEY="your_nebius_api_key"
```

Optional settings:

```env
NEBIUS_MODEL_ID="meta-llama/Meta-Llama-3.1-70B-Instruct"
GIBSON_MCP_COMMAND="uvx --from gibson-cli@latest gibson mcp run"
MCP_TIMEOUT_SECONDS="300"
```

## Usage

Run the default example prompt:

```bash
python main.py
```

Run a custom prompt:

```bash
python main.py "Create a new GibsonAI project for my e-commerce store with products, customers, orders, and order items."
```

Start an interactive chat:

```bash
python main.py --interactive
```

Read a prompt from a file:

```bash
python main.py --prompt-file prompts/ecommerce.txt
```

Validate your environment before starting the MCP server:

```bash
python main.py --check-config
```

## Example Prompts

```text
Create a new GibsonAI project for my e-commerce store.
It should have products, customers, orders, order items, payments, and shipments.
Add sensible primary keys, foreign keys, timestamps, and indexes.
```

```text
Show me the current schema for my project and recommend improvements for performance, naming, and relationship design.
```

```text
Add a products table with name, slug, description, price, inventory_count, status, and timestamps.
Make slug unique and add an index for status.
```

```text
Deploy my approved schema changes to production and summarize what changed.
```

## Project Structure

```text
database-mcp-agent/
  database_mcp_agent/
    agent.py          # Agno agent and GibsonAI MCP wiring
    cli.py            # Terminal interface
    config.py         # Environment-backed settings
    prompts.py        # Assistant instructions and default prompt
  docs/
    index.html        # Published GitHub Pages website
    styles.css
    app.js
    assets/
  main.py             # Convenience entry point
  requirements.txt
  pyproject.toml
  .env.example
```

## Notes for Safe Database Work

This assistant can execute real GibsonAI operations through MCP tools. Treat prompts that create, modify, deploy, or query database resources as production-impacting actions. Review proposed schema changes, confirm destructive operations carefully, and use separate development projects when experimenting.

## License

MIT License. See [LICENSE](LICENSE).

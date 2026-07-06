# Database MCP Agent

![Database MCP Agent hero](public/images/database-assistant-hero.png)

**Database MCP Agent** is a conversational AI assistant for managing GibsonAI database projects with natural language. It combines the Agno agent framework, Nebius-hosted `meta-llama/Meta-Llama-3.1-70B-Instruct`, and the GibsonAI MCP server so developers can create projects, evolve schemas, deploy changes, and ask database questions from a single Python CLI.

This project is designed as a practical starter for AI-native database operations: describe the database you want, let the agent call GibsonAI through MCP, and keep the workflow understandable with clear prompts, tool-call visibility, and safe schema-change guidance.

## Live Project

- GitHub repository: [github.com/tirth1263/database-mcp-agent](https://github.com/tirth1263/database-mcp-agent)
- Website: [tirth1263.github.io/database-mcp-agent](https://tirth1263.github.io/database-mcp-agent/)

## Features

- **Create GibsonAI projects** from natural language requirements.
- **Manage schemas** by defining tables, columns, relationships, indexes, and constraints.
- **Deploy database changes** through the GibsonAI MCP server.
- **Query database structure and data** using a conversational workflow.
- **Receive database best practices** for normalization, naming, relationships, and safe deployments.
- **Use a clean CLI workflow** with environment-based configuration and a default demo prompt.
- **Override the MCP command** if your GibsonAI CLI setup needs a custom invocation.

## How It Works

The assistant is built with three moving parts:

1. **Agno** runs the agent, tool orchestration, and streaming responses.
2. **Nebius AI Studio** hosts the Llama 3.1 70B Instruct model used for language understanding and generation.
3. **GibsonAI MCP server** is launched through `uvx --from gibson-cli@latest gibson mcp run`, giving the agent tool access to GibsonAI project, schema, deployment, and query operations.

```mermaid
flowchart LR
    User["Developer prompt"] --> Agent["Agno agent"]
    Agent --> Model["Nebius Llama 3.1 70B"]
    Agent --> MCP["MCPTools stdio bridge"]
    MCP --> GibsonCLI["gibson-cli MCP server"]
    GibsonCLI --> GibsonAI["GibsonAI projects and databases"]
```

## Prerequisites

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) for fast Python environment and package management
- A [GibsonAI](https://gibson.ai/) account
- A Nebius API key
- Git and GitHub CLI if you plan to publish your own fork

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/tirth1263/database-mcp-agent.git
cd database-mcp-agent
```

### 2. Create a virtual environment and install dependencies

This project uses `uv` for package management.

```bash
uv venv
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project and runtime dependencies:

```bash
uv pip install -e .
```

If you prefer the simple requirements workflow from the reference instructions:

```bash
uv pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Then add your Nebius API key:

```env
NEBIUS_API_KEY=your_nebius_api_key
NEBIUS_MODEL=meta-llama/Meta-Llama-3.1-70B-Instruct
NEBIUS_BASE_URL=https://api.studio.nebius.com/v1
GIBSON_MCP_COMMAND=uvx --from gibson-cli@latest gibson mcp run
```

## How to Get `gibson-cli`

You can run the GibsonAI CLI without installing it globally by using `uvx`:

```bash
uvx --from gibson-cli@latest gibson --version
```

The agent uses a similar command to start the GibsonAI MCP server:

```bash
uvx --from gibson-cli@latest gibson mcp run
```

If GibsonAI requires authentication in your environment, sign in with the CLI before running the assistant:

```bash
uvx --from gibson-cli@latest gibson auth login
```

## Usage

Run the default demo prompt:

```bash
python main.py
```

The default prompt asks the assistant to create a GibsonAI project for an e-commerce store with products, customers, and orders.

Run your own prompt:

```bash
python main.py "Create a CRM database with companies, contacts, deals, activities, and notes."
```

Pipe a longer prompt:

```bash
Get-Content .\schema-request.txt | python main.py
```

After installing the package in editable mode, you can also use the console command:

```bash
database-mcp-agent "Review my database schema and suggest indexes."
```

## Example Prompts

```text
Create a new GibsonAI project for a subscription SaaS product.
Add tables for workspaces, users, subscriptions, invoices, and audit logs.
Use UUID primary keys and include created_at and updated_at timestamps.
```

```text
Add a many-to-many relationship between products and categories.
Create a join table with unique constraints and explain the schema decision before deployment.
```

```text
Inspect my current schema and recommend indexes for common dashboard queries.
```

## Project Structure

```text
.
|-- main.py                         # Direct script entrypoint
|-- src/database_mcp_agent/         # Python package
|   |-- agent.py                    # Agno, Nebius, and MCPTools wiring
|   |-- cli.py                      # CLI parsing and prompt resolution
|   `-- config.py                   # Environment configuration
|-- mcp/gibson.mcp.json             # MCP server config example
|-- tests/                          # Lightweight config tests
|-- app/                            # Published Next.js website
|-- public/images/                  # Website visual assets
|-- pyproject.toml                  # Python package metadata
|-- requirements.txt                # Simple dependency list
`-- .env.example                    # Environment variable template
```

## Development

Install development dependencies:

```bash
uv pip install -e ".[dev]"
```

Run tests:

```bash
pytest
```

Run linting:

```bash
ruff check .
```

Run the website locally:

```bash
npm install
npm run dev
```

## Safety and Best Practices

Database assistants should make important changes carefully. This agent is instructed to explain schema decisions, summarize changes before deployment, and ask for confirmation when a request could be destructive or ambiguous. For production use, review generated schema changes, keep backups, and use staged deployments whenever possible.

## Why This Project Matters

Most database tools still expect developers to translate product ideas into manual schema operations one step at a time. Database MCP Agent shows a more natural workflow: describe the data model, let the assistant operate through a real MCP server, and keep the developer in control of the decisions that matter. It is a compact but extensible foundation for AI-assisted database design, migration planning, and operational querying.

## License

This project is licensed under the MIT License.

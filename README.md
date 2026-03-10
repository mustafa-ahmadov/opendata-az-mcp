# Opendata.az MCP Server

A lightweight, highly optimized Model Context Protocol (MCP) server that connects AI chatbots (Claude, ChatGPT, Cursor) directly to the Republic of Azerbaijan's Open Data Portal (opendata.az).

Instead of manually browsing the portal, simply ask your AI:

- *"What datasets are available regarding public transport in Azerbaijan?"*
- *"Find me the CSV download link for the latest healthcare statistics."*

## Architecture Note

This project adheres to strict clean code principles. It acts as a lightweight middleware between the LLM and the CKAN API of opendata.az. No heavy data parsing or overengineered tracking is included—just fast, asynchronous API calls.

## Quick Start (Local Development)

We use [uv](https://github.com/astral-sh/uv) for lightning-fast Python dependency management.

1. **Clone the repository:**

   ```bash
   git clone https://github.com/your-org/opendata-az-mcp.git
   cd opendata-az-mcp
   ```

2. **Install dependencies:**

   ```bash
   uv sync
   ```

3. **Test with the MCP Inspector:**

   The easiest way to test your tools during development is using the official MCP Inspector.

   ```bash
   npx @modelcontextprotocol/inspector --command "uv run main.py"
   ```

## Connecting to Claude Desktop

To use this natively on your computer with Claude:

1. Open your Claude Desktop config file:
   - **Mac:** `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

2. Add the server configuration:

   ```json
   {
     "mcpServers": {
       "opendata-az": {
         "command": "uv",
         "args": [
           "--directory",
           "/absolute/path/to/opendata-az-mcp",
           "run",
           "main.py"
         ]
       }
     }
   }
   ```

3. Restart Claude Desktop. You will now see the hammer icon allowing Claude to search Azerbaijani open data.

## Available Tools

| Tool | Description |
|------|-------------|
| **search_datasets(query, limit)** | Search the opendata.az catalog by keyword. |
| **get_dataset_info(dataset_id)** | Retrieve detailed metadata and a list of files for a specific dataset. |
| **get_resource_info(resource_id)** | Get the file format, size, and direct download URL for a specific data file. |

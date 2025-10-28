# Network RAG MCP Server

A custom Model Context Protocol (MCP) server that serves RAG (Retrieval-Augmented Generation) documents for network observability platforms: Meraki, Splunk, and ThousandEyes.

## Features

- **Best Practices**: Retrieve detailed best practices for each platform
- **API Schemas**: Access sample JSON/YAML schemas and payloads
- **Technical Guides**: Get specific guides on pagination, rate limiting, optimization, etc.
- **Routing Playbook**: Access the network observability task routing playbook
- **Search**: Full-text search across all RAG documents
- **Overview**: Get comprehensive overviews of available documentation

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or download this repository**

2. **Create the knowledge base structure**:
   ```bash
   mkdir -p claude-knowledge/rag/{meraki,splunk,thousandeyes}
   mkdir -p claude-knowledge/playbooks
   ```

3. **Add your RAG documents** to the `claude-knowledge/` folder structure:
   ```
   claude-knowledge/
   ├─ rag/
   │  ├─ meraki/
   │  │  ├─ dashboards.json
   │  │  ├─ api_schemas.yaml
   │  │  ├─ best_practices.md
   │  │  ├─ pagination.md
   │  │  └─ rate_limits.md
   │  ├─ splunk/
   │  │  ├─ notable_events.json
   │  │  ├─ search_syntax.md
   │  │  ├─ best_practices.md
   │  │  ├─ optimization.md
   │  │  └─ token_rotation.md
   │  └─ thousandeyes/
   │     ├─ tests.json
   │     ├─ alerts.yaml
   │     ├─ best_practices.md
   │     ├─ alert_dedup.md
   │     └─ test_query.md
   └─ playbooks/
      └─ routing_playbook.md
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Make the server executable**:
   ```bash
   chmod +x server.py
   ```

## Configuration for Claude Desktop

Add this server to your Claude Desktop configuration file:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`  
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "network-rag": {
      "command": "python",
      "args": ["/absolute/path/to/network-rag-mcp/server.py"],
      "env": {}
    }
  }
}
```

Replace `/absolute/path/to/network-rag-mcp/` with the actual path to this directory.

### Using uv (Alternative)

If you prefer using `uv`:

```json
{
  "mcpServers": {
    "network-rag": {
      "command": "uvx",
      "args": ["--from", "fastmcp", "mcp", "run", "/absolute/path/to/network-rag-mcp/server.py"],
      "env": {}
    }
  }
}
```

## Available Tools

Once configured, Claude will have access to these tools:

### 1. `get_best_practices(platform: str)`
Retrieve best practices documentation for a platform.

**Example**: `get_best_practices("meraki")`

### 2. `get_api_schema(platform: str, format: str = "yaml")`
Get API schema documentation.

**Example**: `get_api_schema("thousandeyes", "yaml")`

### 3. `get_technical_guide(platform: str, topic: str)`
Retrieve specific technical guides.

**Example**: `get_technical_guide("splunk", "optimization")`

**Available Topics**:
- **Meraki**: pagination, rate_limits
- **Splunk**: search_syntax, optimization, token_rotation
- **ThousandEyes**: alert_dedup, test_query

### 4. `get_routing_playbook()`
Retrieve the complete network observability task routing playbook.

**Example**: `get_routing_playbook()`

### 5. `search_knowledge_base(query: str, platforms: List[str] = None)`
Search across all RAG documents.

**Example**: `search_knowledge_base("rate limiting")`

### 6. `list_available_resources()`
List all available documentation organized by platform.

**Example**: `list_available_resources()`

### 7. `get_platform_overview(platform: str)`
Get a comprehensive overview of documentation for a platform.

**Example**: `get_platform_overview("meraki")`

## Usage Examples

After configuring Claude Desktop, you can ask Claude questions like:

- "What are the best practices for Meraki API rate limiting?"
- "Show me the ThousandEyes alert schema"
- "Search for pagination across all platforms"
- "Give me the routing playbook for network troubleshooting"
- "What optimization guides are available for Splunk?"

Claude will automatically use the appropriate MCP tools to retrieve and present the information.

## Testing the Server

Test the server independently:

```bash
python server.py
```

The server will start and wait for MCP client connections.

## Troubleshooting

### Server Not Appearing in Claude Desktop

1. Check the configuration file path is correct
2. Ensure the `server.py` path is absolute, not relative
3. Restart Claude Desktop completely
4. Check Claude Desktop logs for errors

### Knowledge Base Files Not Found

1. Verify the `claude-knowledge/` folder is in the same directory as `server.py`
2. Ensure all file paths match the structure exactly
3. Check file permissions (files should be readable)

### Import Errors

```bash
pip install --upgrade -r requirements.txt
```

## Development

### Adding New Platforms

1. Create a new directory under `claude-knowledge/rag/`
2. Add your markdown, JSON, and YAML files
3. Update the `valid_platforms` list in the server code
4. Add platform-specific schema and topic mappings

### Adding New Tools

Add new functions decorated with `@mcp.tool()` to expose them to Claude.

## License

This MCP server is provided as-is for use with Claude Desktop.

## Support

For issues with:
- **MCP Server**: Check the FastMCP documentation at https://github.com/jlowin/fastmcp
- **Claude Desktop**: Visit https://support.claude.com
- **Your RAG Documents**: Ensure they follow the expected structure

## Version

Current version: 1.0.0

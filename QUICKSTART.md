# Quick Start Guide

Get your Network RAG MCP Server up and running in 5 minutes!

## Step 1: Download and Extract

Download the `network-rag-mcp` folder to your computer.

## Step 2: Set Up Knowledge Base

Run the setup script to create the folder structure:

```bash
cd network-rag-mcp
python setup.py
```

Then populate it with content:

```bash
python populate.py
```

This creates and populates the `claude-knowledge/` folder with all your RAG documents.

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Or if you prefer using a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Step 4: Configure Claude Desktop

### Find Your Config File

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`  
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

### Add the Server

Edit the config file (create it if it doesn't exist) and add:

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

**Important**: Replace `/absolute/path/to/network-rag-mcp/` with the actual full path on your system.

### Examples:

**macOS/Linux**:
```json
"args": ["/Users/yourname/Documents/network-rag-mcp/server.py"]
```

**Windows**:
```json
"args": ["C:\\Users\\yourname\\Documents\\network-rag-mcp\\server.py"]
```

## Step 5: Restart Claude Desktop

Completely quit and restart Claude Desktop for the changes to take effect.

## Step 6: Test It!

Open Claude Desktop and try asking:

- "What are the Meraki API rate limits?"
- "Show me the routing playbook"
- "Search for pagination across all platforms"
- "Give me an overview of ThousandEyes documentation"

Claude should now have access to all your RAG documents!

## Troubleshooting

### Server Not Showing Up?

1. Check the config file path is correct
2. Verify you're using absolute paths (not relative)
3. Look for errors in Claude Desktop's developer console
4. Make sure Python is in your PATH

### Permission Errors?

On macOS/Linux:
```bash
chmod +x server.py
```

### Import Errors?

Make sure dependencies are installed:
```bash
pip install --upgrade -r requirements.txt
```

## What's Next?

- Customize the RAG documents in `claude-knowledge/`
- Add your own platforms or topics
- Check the full README.md for advanced features

## Available Tools

Once configured, you can ask Claude to use these tools:

- `get_best_practices(platform)` - Get best practices
- `get_api_schema(platform, format)` - Get API schemas
- `get_technical_guide(platform, topic)` - Get specific guides
- `get_routing_playbook()` - Get the routing playbook
- `search_knowledge_base(query)` - Search all docs
- `list_available_resources()` - List everything
- `get_platform_overview(platform)` - Platform overview

Happy network observability! 🚀

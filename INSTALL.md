# Network RAG MCP Server - Complete Installation Guide

## What You're Getting

A custom MCP (Model Context Protocol) server that gives Claude Desktop access to your network observability RAG documents for Meraki, Splunk, and ThousandEyes platforms.

## Package Contents

```
network-rag-mcp/
├── server.py                              # Main MCP server
├── setup.py                               # Creates folder structure
├── populate.py                            # Populates with content
├── requirements.txt                       # Python dependencies
├── README.md                              # Full documentation
├── QUICKSTART.md                          # Quick start guide
├── claude_desktop_config.example.json     # Example configuration
└── claude-knowledge/                      # RAG documents (created by setup.py)
    ├── rag/
    │   ├── meraki/
    │   │   ├── dashboards.json
    │   │   ├── api_schemas.yaml
    │   │   ├── best_practices.md
    │   │   ├── pagination.md
    │   │   └── rate_limits.md
    │   ├── splunk/
    │   │   ├── notable_events.json
    │   │   ├── search_syntax.md
    │   │   ├── best_practices.md
    │   │   ├── optimization.md
    │   │   └── token_rotation.md
    │   └── thousandeyes/
    │       ├── tests.json
    │       ├── alerts.yaml
    │       ├── best_practices.md
    │       ├── alert_dedup.md
    │       └── test_query.md
    └── playbooks/
        └── routing_playbook.md
```

## Installation Instructions

### Prerequisites

- **Python 3.10+** installed on your system
- **Claude Desktop** application installed
- **pip** (Python package installer)

### Step-by-Step Installation

#### 1. Extract the Archive

Download `network-rag-mcp.tar.gz` and extract it:

**macOS/Linux**:
```bash
tar -xzf network-rag-mcp.tar.gz
cd network-rag-mcp
```

**Windows** (using PowerShell or extract tool):
```powershell
# Extract the archive using your preferred tool
cd network-rag-mcp
```

#### 2. Run Setup Scripts

Create the knowledge base structure:
```bash
python setup.py
```

Populate it with RAG content:
```bash
python populate.py
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or with a virtual environment (recommended):
```bash
# Create virtual environment
python -m venv venv

# Activate it
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 4. Configure Claude Desktop

**Locate your config file**:

- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Edit the config file** (create it if it doesn't exist):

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

**IMPORTANT**: Replace `/absolute/path/to/network-rag-mcp/` with your actual full path!

**Examples**:

macOS:
```json
"args": ["/Users/john/Documents/network-rag-mcp/server.py"]
```

Windows:
```json
"args": ["C:\\Users\\john\\Documents\\network-rag-mcp\\server.py"]
```

Linux:
```json
"args": ["/home/john/network-rag-mcp/server.py"]
```

**Using a Virtual Environment**:

If you created a virtual environment, use the venv's Python:

macOS/Linux:
```json
{
  "mcpServers": {
    "network-rag": {
      "command": "/absolute/path/to/network-rag-mcp/venv/bin/python",
      "args": ["/absolute/path/to/network-rag-mcp/server.py"],
      "env": {}
    }
  }
}
```

Windows:
```json
{
  "mcpServers": {
    "network-rag": {
      "command": "C:\\path\\to\\network-rag-mcp\\venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\network-rag-mcp\\server.py"],
      "env": {}
    }
  }
}
```

#### 5. Restart Claude Desktop

**Completely quit and restart** Claude Desktop for changes to take effect.

On macOS: Use Cmd+Q to quit, not just close the window.

#### 6. Verify Installation

Open Claude Desktop and ask:

> "List available RAG resources"

or

> "What are the Meraki API rate limits?"

If Claude responds with information from your RAG documents, it's working! 🎉

## Available Tools

Once configured, Claude can use these tools:

### Core Tools

1. **`get_best_practices(platform: str)`**
   - Get comprehensive best practices
   - Platforms: `"meraki"`, `"splunk"`, `"thousandeyes"`

2. **`get_api_schema(platform: str, format: str)`**
   - Get API schemas and sample payloads
   - Formats: `"json"`, `"yaml"`

3. **`get_technical_guide(platform: str, topic: str)`**
   - Get specific technical guides
   - Topics vary by platform (see below)

4. **`get_routing_playbook()`**
   - Get the network observability task router

### Discovery Tools

5. **`search_knowledge_base(query: str, platforms: List[str])`**
   - Full-text search across all documents

6. **`list_available_resources()`**
   - List all available documentation

7. **`get_platform_overview(platform: str)`**
   - Get comprehensive platform overview

## Available Topics by Platform

### Meraki
- `pagination` - Pagination guide
- `rate_limits` - Rate limiting info

### Splunk
- `search_syntax` - SPL syntax examples
- `optimization` - Search optimization
- `token_rotation` - Token management

### ThousandEyes
- `alert_dedup` - Alert management
- `test_query` - Test querying

## Example Usage

Here are some questions you can ask Claude:

**General Queries**:
- "Show me best practices for all three platforms"
- "Search for rate limiting information"
- "List all available resources"

**Platform-Specific**:
- "What's the Meraki API pagination strategy?"
- "Show me Splunk search optimization techniques"
- "How do I handle ThousandEyes alert deduplication?"

**Troubleshooting**:
- "Show me the routing playbook for outage detection"
- "How should I handle a network degradation scenario?"
- "What's the best way to correlate data across platforms?"

## Troubleshooting

### Server Doesn't Appear in Claude Desktop

1. **Check config file location**: Ensure you're editing the correct file
2. **Verify absolute paths**: Don't use `~` or relative paths
3. **Check JSON syntax**: Use a JSON validator to verify your config
4. **Restart properly**: Fully quit Claude Desktop (don't just close window)
5. **Check logs**: Look for errors in Claude Desktop's developer console

### Permission Errors

**macOS/Linux**:
```bash
chmod +x server.py
```

### Module Import Errors

```bash
pip install --upgrade -r requirements.txt
```

If using a virtual environment, make sure it's activated:
```bash
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### Knowledge Base Not Found

Ensure `claude-knowledge/` folder is in the same directory as `server.py`:
```bash
ls -la claude-knowledge/
```

If missing, run:
```bash
python setup.py
python populate.py
```

### Testing the Server Independently

You can test if the server runs without Claude Desktop:

```bash
python server.py
```

It should start without errors. Press Ctrl+C to stop.

## Customization

### Adding Your Own Content

Edit files in `claude-knowledge/`:

1. Modify existing files with your specific information
2. Add new `.md`, `.json`, or `.yaml` files
3. Update `server.py` if you add new platforms or topics

### Adding New Platforms

1. Create a new directory: `claude-knowledge/rag/newplatform/`
2. Add your documentation files
3. Update `server.py`:
   - Add to `valid_platforms` list
   - Add to `schema_files` dict
   - Add to `topics_map` dict

### Adding New Topics

1. Create new `.md` files in platform directories
2. Update `topics_map` in `server.py`

## Security Notes

- **No sensitive data**: Don't put API keys, passwords, or credentials in RAG docs
- **File permissions**: Ensure files are only readable by your user
- **Regular updates**: Keep dependencies updated with `pip install --upgrade -r requirements.txt`

## Performance Tips

- Keep individual files under 50KB for fast loading
- Use clear, descriptive filenames
- Organize content logically by platform and topic
- Remove unused files to reduce search time

## Uninstalling

1. Remove the MCP server from Claude Desktop config
2. Restart Claude Desktop
3. Delete the `network-rag-mcp` folder

## Support & Resources

- **MCP Documentation**: https://github.com/jlowin/fastmcp
- **Claude Desktop Support**: https://support.claude.com
- **Python Documentation**: https://docs.python.org/3/

## Version Information

- **MCP Server Version**: 1.0.0
- **Required Python**: 3.10+
- **FastMCP Version**: 0.2.0+
- **PyYAML Version**: 6.0+

---

**Congratulations!** 🎉 You now have a custom RAG-powered MCP server for network observability!

For a quicker reference, see `QUICKSTART.md`.

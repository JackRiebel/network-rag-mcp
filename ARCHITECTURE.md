# Network RAG MCP Server - Architecture Diagram

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         Claude Desktop                               │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    User Interface                             │  │
│  │                                                               │  │
│  │  "What are Meraki API rate limits?"                          │  │
│  │  "Show me the routing playbook"                              │  │
│  │  "Search for pagination examples"                            │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                              ↓                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    Claude AI Model                            │  │
│  │                                                               │  │
│  │  • Understands user intent                                   │  │
│  │  • Selects appropriate MCP tool                              │  │
│  │  • Formats response                                          │  │
│  └──────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ MCP Protocol
                               ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    Network RAG MCP Server                            │
│                       (server.py)                                    │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                     Tool Registry                             │  │
│  │                                                               │  │
│  │  1. get_best_practices(platform)                             │  │
│  │  2. get_api_schema(platform, format)                         │  │
│  │  3. get_technical_guide(platform, topic)                     │  │
│  │  4. get_routing_playbook()                                   │  │
│  │  5. search_knowledge_base(query, platforms)                  │  │
│  │  6. list_available_resources()                               │  │
│  │  7. get_platform_overview(platform)                          │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                              ↓                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                  Document Retrieval Layer                     │  │
│  │                                                               │  │
│  │  • File system access                                        │  │
│  │  • Content parsing (MD/JSON/YAML)                            │  │
│  │  • Search indexing                                           │  │
│  │  • Result formatting                                         │  │
│  └──────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    Knowledge Base (claude-knowledge/)                │
│                                                                      │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────────┐   │
│  │   Meraki       │  │    Splunk      │  │  ThousandEyes      │   │
│  │                │  │                │  │                    │   │
│  │ • best_prac..  │  │ • best_prac..  │  │ • best_prac...     │   │
│  │ • pagination   │  │ • optimization │  │ • alert_dedup      │   │
│  │ • rate_limits  │  │ • search_syn.. │  │ • test_query       │   │
│  │ • api_schemas  │  │ • token_rot..  │  │ • tests.json       │   │
│  │ • dashboards   │  │ • notable_ev.. │  │ • alerts.yaml      │   │
│  └────────────────┘  └────────────────┘  └────────────────────┘   │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │                        Playbooks                            │    │
│  │                                                             │    │
│  │  • routing_playbook.md - Network task routing logic        │    │
│  └────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow Example

### Query: "What are Meraki API rate limits?"

```
1. USER → Claude Desktop
   ┌─────────────────────────────────────────┐
   │ "What are Meraki API rate limits?"      │
   └─────────────────────────────────────────┘
                    ↓
2. Claude Desktop → Understands Intent
   ┌─────────────────────────────────────────┐
   │ Intent: Get technical info about Meraki │
   │ Tool: get_technical_guide()             │
   │ Params: platform="meraki"               │
   │         topic="rate_limits"             │
   └─────────────────────────────────────────┘
                    ↓
3. MCP Server → Retrieves Document
   ┌─────────────────────────────────────────┐
   │ Path: claude-knowledge/rag/meraki/      │
   │       rate_limits.md                    │
   │ Action: Read file                       │
   │ Parse: Markdown → Text                  │
   └─────────────────────────────────────────┘
                    ↓
4. MCP Server → Returns Content
   ┌─────────────────────────────────────────┐
   │ # Meraki Rate Limits                    │
   │ - Org: 10/sec, 86k/day                  │
   │ - IP: 100/sec global                    │
   │ - Handle 429: time.sleep(...)           │
   │ - Scale: Use SDK for auto-backoff       │
   └─────────────────────────────────────────┘
                    ↓
5. Claude → Formats Response
   ┌─────────────────────────────────────────┐
   │ "The Meraki API has the following       │
   │ rate limits:                            │
   │                                         │
   │ - 10 calls/second per organization      │
   │ - 86,000 calls/day per organization     │
   │ - 100 calls/second per IP globally      │
   │                                         │
   │ When you hit the rate limit (429):      │
   │ - Use the Retry-After header           │
   │ - Implement exponential backoff         │
   │                                         │
   │ For scale, use the official SDK which   │
   │ includes automatic retry logic..."      │
   └─────────────────────────────────────────┘
                    ↓
6. USER ← Sees Response
   ✓ Complete answer with context
   ✓ No web search needed
   ✓ Instant response
```

## Multi-Platform Query Example

### Query: "How do I troubleshoot a network outage?"

```
1. Claude identifies this needs the routing playbook
                    ↓
2. Calls: get_routing_playbook()
                    ↓
3. Retrieves: playbooks/routing_playbook.md
                    ↓
4. Finds "outage|degradation|latency" row
                    ↓
5. Determines: Need ALL THREE platforms
                    ↓
6. Makes parallel lookups:
   ├─ get_best_practices("meraki")
   ├─ get_best_practices("splunk")
   └─ get_best_practices("thousandeyes")
                    ↓
7. Synthesizes response with:
   • Meraki: Check /networks/{netId}/health
   • Splunk: Query index=netops error=1
   • ThousandEyes: Check /v7/alerts?state=active
   • Correlation strategy from playbook
```

## File Structure Detail

```
network-rag-mcp/
│
├── server.py ─────────────────┐
│   (MCP Server)                │ Core Components
├── requirements.txt            │
│   (Dependencies)              │
├── setup.py ──────────────────┤
│   (Setup Script)              │ Setup Tools
└── populate.py ───────────────┘
    (Content Loader)

├── README.md ─────────────────┐
├── QUICKSTART.md              │
├── INSTALL.md                 │ Documentation
├── SUMMARY.md                 │
└── claude_desktop_config...   │
    (Example Config)           │

└── claude-knowledge/ ─────────┐
    ├── rag/                   │
    │   ├── meraki/            │ Knowledge Base
    │   ├── splunk/            │ (15 files)
    │   └── thousandeyes/      │
    └── playbooks/             │
        └── routing_playbook...┘
```

## Component Interactions

```
┌─────────────┐
│    User     │
└─────┬───────┘
      │ Natural Language Query
      ↓
┌─────────────────────────────────────────┐
│        Claude Desktop Application        │
│  ┌─────────────────────────────────┐   │
│  │      Claude AI Model             │   │
│  │  • NLP Understanding             │   │
│  │  • Tool Selection                │   │
│  │  • Response Generation           │   │
│  └─────────────────────────────────┘   │
└────────┬─────────────────────────┬──────┘
         │                         │
         │ MCP Call                │ MCP Response
         ↓                         ↑
┌────────────────────────────────────────┐
│    Network RAG MCP Server (Python)     │
│  ┌──────────────────────────────────┐ │
│  │  FastMCP Framework               │ │
│  │  • Tool Registration             │ │
│  │  • Request Handling              │ │
│  │  • Response Formatting           │ │
│  └──────────────────────────────────┘ │
│  ┌──────────────────────────────────┐ │
│  │  Document Handler                │ │
│  │  • File System Access            │ │
│  │  • MD/JSON/YAML Parsing          │ │
│  │  • Search & Filter               │ │
│  └──────────────────────────────────┘ │
└────────┬───────────────────────────────┘
         │ File System I/O
         ↓
┌────────────────────────────────────────┐
│  Knowledge Base (File System)          │
│  • Markdown Files (.md)                │
│  • JSON Schemas (.json)                │
│  • YAML Configs (.yaml)                │
│                                        │
│  Organized by:                         │
│  • Platform (meraki/splunk/te)         │
│  • Document Type (guides/schemas)      │
│  • Topic (pagination/limits/etc)       │
└────────────────────────────────────────┘
```

## Tool Selection Logic

```
User Query → Intent Analysis → Tool Selection
                                     │
                ┌────────────────────┼─────────────────────┐
                │                    │                     │
         "best practices"       "schema"             "search"
                │                    │                     │
                ↓                    ↓                     ↓
    get_best_practices()    get_api_schema()    search_knowledge_base()
                │                    │                     │
                ├─ Platform?         ├─ Platform?         ├─ Query terms
                └─ Return MD         ├─ Format?           └─ Platforms?
                                     └─ Return JSON/YAML
```

## Configuration Flow

```
1. User creates claude_desktop_config.json
   ┌─────────────────────────────────────────┐
   │ {                                       │
   │   "mcpServers": {                       │
   │     "network-rag": {                    │
   │       "command": "python",              │
   │       "args": ["/path/to/server.py"]    │
   │     }                                   │
   │   }                                     │
   │ }                                       │
   └─────────────────────────────────────────┘
                    ↓
2. Claude Desktop reads config on startup
                    ↓
3. Spawns MCP server process
   ┌─────────────────────────────────────────┐
   │ python /path/to/server.py               │
   └─────────────────────────────────────────┘
                    ↓
4. Server initializes FastMCP
                    ↓
5. Registers 7 tools with Claude
                    ↓
6. Waits for tool calls via stdio
                    ↓
7. Ready! Claude can now use tools
```

## Scalability Considerations

```
Current: 15 files, ~50KB total
         ↓
Scales to: 100s of files, MBs of content
         ↓
Performance: O(1) for direct lookups
            O(n) for full-text search
         ↓
Optimization: 
  • Index files on startup
  • Cache frequently accessed docs
  • Implement fuzzy search
  • Add metadata tagging
```

## Security Model

```
┌────────────────────────────────────┐
│     Threat Surface: MINIMAL        │
├────────────────────────────────────┤
│ ✓ Local only (no network)          │
│ ✓ Read-only access to docs         │
│ ✓ No credential storage            │
│ ✓ No code execution from docs      │
│ ✓ Sandboxed by Claude Desktop      │
└────────────────────────────────────┘
```

---

This architecture provides:
- **Low latency** (local file access)
- **High reliability** (no external dependencies)
- **Privacy** (data stays local)
- **Flexibility** (easy to extend)
- **Simplicity** (minimal moving parts)

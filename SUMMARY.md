# Network RAG MCP Server - Summary

## What This Is

A **custom MCP (Model Context Protocol) server** that provides Claude Desktop with instant access to your network observability documentation for:

- **Meraki** (network management)
- **Splunk** (log analysis & SIEM)  
- **ThousandEyes** (network intelligence)

## What It Does

Turns Claude into a **network operations expert** with instant access to:

✅ **Best Practices** - Platform-specific guidance  
✅ **API Schemas** - Sample JSON/YAML payloads  
✅ **Technical Guides** - Pagination, rate limiting, optimization  
✅ **Routing Playbooks** - Task-specific troubleshooting workflows  
✅ **Full-Text Search** - Find information across all docs instantly  

## How It Works

```
You ask Claude → Claude uses MCP tools → Retrieves RAG docs → Gives expert answer
```

Example:
> **You**: "What's the Meraki API rate limit?"  
> **Claude**: *[Uses get_best_practices("meraki")]* "The Meraki API allows 10 calls/second per organization, with burst capacity up to 20 in the first second..."

## Key Features

### 🔧 **7 Powerful Tools**

1. `get_best_practices()` - Platform best practices
2. `get_api_schema()` - API schemas & examples
3. `get_technical_guide()` - Specific technical topics
4. `get_routing_playbook()` - Troubleshooting workflows
5. `search_knowledge_base()` - Full-text search
6. `list_available_resources()` - Inventory of all docs
7. `get_platform_overview()` - Platform summaries

### 📚 **Pre-Loaded Content**

**Meraki**:
- API rate limits (10/sec per org)
- Pagination strategies (RFC5988 Link headers)
- Sample device schemas
- Dashboard health alert payloads

**Splunk**:
- SPL search syntax examples
- Search optimization techniques
- Token rotation best practices
- Notable event schemas

**ThousandEyes**:
- Test configuration samples
- Alert deduplication strategies
- Path visualization queries
- QDB (quantile dynamic baselining) usage

**Playbooks**:
- Network observability task router
- Intent detection → routing logic
- Multi-platform correlation workflows

## Setup Time: ~5 Minutes

1. **Extract** the archive
2. **Run** `setup.py` and `populate.py`
3. **Install** dependencies: `pip install -r requirements.txt`
4. **Configure** Claude Desktop (1 JSON edit)
5. **Restart** Claude Desktop
6. **Done!** 🎉

## Example Questions You Can Ask

### General
- "List all available resources"
- "Search for pagination across all platforms"
- "Show me the routing playbook"

### Meraki
- "What are Meraki API rate limits?"
- "Show me a sample device schema"
- "How do I paginate through large device lists?"

### Splunk
- "Give me Splunk search optimization tips"
- "Show me SPL syntax for CIDR matching"
- "What's the best practice for token rotation?"

### ThousandEyes
- "How do I deduplicate ThousandEyes alerts?"
- "Show me a sample test configuration"
- "What's QDB and how do I use it?"

### Multi-Platform
- "How do I troubleshoot a network outage across all platforms?"
- "Show me how to correlate Meraki and ThousandEyes data"
- "What's the best approach for root cause analysis?"

## Files Included

```
network-rag-mcp.tar.gz (16KB)
│
├── server.py                    # MCP server (FastMCP-based)
├── setup.py                     # Creates folder structure
├── populate.py                  # Populates with content
├── requirements.txt             # Dependencies (fastmcp, pyyaml)
├── README.md                    # Full documentation
├── QUICKSTART.md               # 5-minute setup guide
├── INSTALL.md                  # Detailed installation
└── claude-knowledge/           # RAG documents (15 files)
    ├── rag/
    │   ├── meraki/            # 5 files
    │   ├── splunk/            # 5 files
    │   └── thousandeyes/      # 5 files
    └── playbooks/             # 1 file
```

## Requirements

- **Python**: 3.10 or higher
- **Claude Desktop**: Latest version
- **Dependencies**: FastMCP 0.2.0+, PyYAML 6.0+
- **OS**: macOS, Windows, or Linux

## What Makes This Unique

### vs. Uploading Files to Chat
- **Persistent**: Always available, not per-conversation
- **Structured**: Organized tools, not raw text
- **Searchable**: Built-in full-text search
- **Reusable**: Claude learns the structure

### vs. Web Search
- **Instant**: No API latency
- **Accurate**: Your curated content
- **Offline**: Works without internet
- **Private**: Data stays local

### vs. Manual Documentation
- **Contextual**: Claude understands relationships
- **Queryable**: Natural language interface
- **Up-to-date**: Easy to update files
- **Scalable**: Add platforms/topics easily

## Security & Privacy

✅ **Local only** - All data stays on your machine  
✅ **No API calls** - No external services  
✅ **No credentials** - Docs are documentation, not secrets  
✅ **Your control** - Edit/remove content anytime  

## Next Steps After Setup

1. **Test** with example questions
2. **Customize** RAG docs with your specific info
3. **Extend** by adding new platforms/topics
4. **Share** with your team (they just need the config)

## Troubleshooting

Most common issues:

1. **Server not appearing**: Use absolute paths in config
2. **Import errors**: Run `pip install -r requirements.txt`
3. **Permission errors**: Run `chmod +x server.py` (macOS/Linux)
4. **Files not found**: Ensure `claude-knowledge/` exists in same dir as `server.py`

See `INSTALL.md` for detailed troubleshooting.

## Future Enhancements (Ideas)

- Add more platforms (Catalyst Center, Duo, etc.)
- Include sample Python/API scripts
- Add topology diagrams
- Include troubleshooting flowcharts
- Version control integration
- Automatic doc updates from official sources

## Support

- **MCP Issues**: https://github.com/jlowin/fastmcp
- **Claude Desktop**: https://support.claude.com
- **Python Help**: https://docs.python.org/3/

## License

This MCP server code is provided as-is for use with Claude Desktop. The RAG content is sample documentation - replace with your own.

---

**Ready to get started?**

1. Download [network-rag-mcp.tar.gz](computer:///mnt/user-data/outputs/network-rag-mcp.tar.gz)
2. Follow `QUICKSTART.md`
3. Ask Claude questions!

**Version**: 1.0.0  
**Last Updated**: October 2025  
**Python**: 3.10+  
**MCP**: FastMCP 0.2.0+

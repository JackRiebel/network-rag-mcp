# 🚀 START HERE - Network RAG MCP Server

## Welcome! 👋

You've just downloaded a **custom MCP server** that turns Claude Desktop into a network observability expert with instant access to Meraki, Splunk, and ThousandEyes documentation.

## ⚡ Quick Start (5 Minutes)

### 1️⃣ Extract the Archive
```bash
tar -xzf network-rag-mcp.tar.gz
cd network-rag-mcp
```

### 2️⃣ Run Setup
```bash
python setup.py      # Creates folder structure
python populate.py   # Adds RAG content
pip install -r requirements.txt  # Installs dependencies
```

### 3️⃣ Configure Claude Desktop

**Find your config file**:
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

**Add this** (replace path with your actual path):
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

### 4️⃣ Restart Claude Desktop

Completely quit and reopen Claude Desktop.

### 5️⃣ Test It!

Ask Claude: **"List available RAG resources"**

If you see a list of platforms and documents, you're all set! 🎉

## 📚 What to Read Next

Choose based on your needs:

### I want to get started quickly
→ Read **[QUICKSTART.md](QUICKSTART.md)** (5 min)

### I need detailed installation help
→ Read **[INSTALL.md](INSTALL.md)** (10 min)

### I want to understand how it works
→ Read **[ARCHITECTURE.md](ARCHITECTURE.md)** (15 min)

### I want the big picture
→ Read **[SUMMARY.md](SUMMARY.md)** (5 min)

### I want full documentation
→ Read **[README.md](README.md)** (20 min)

## 🎯 What You Get

### 7 Powerful Tools
1. **get_best_practices()** - Platform best practices
2. **get_api_schema()** - API schemas & samples
3. **get_technical_guide()** - Specific guides
4. **get_routing_playbook()** - Troubleshooting workflows
5. **search_knowledge_base()** - Full-text search
6. **list_available_resources()** - List all docs
7. **get_platform_overview()** - Platform summaries

### 15 Pre-Loaded Documents

**Meraki** (5 docs):
- Best practices, pagination, rate limits
- API schemas, dashboard samples

**Splunk** (5 docs):
- Best practices, optimization, search syntax
- Token rotation, notable events

**ThousandEyes** (5 docs):
- Best practices, alert dedup, test queries
- Test configs, alert samples

**Playbooks** (1 doc):
- Network observability task router

## 💡 Example Questions

Try asking Claude:

**Getting Started**:
- "List all available resources"
- "Give me an overview of Splunk documentation"
- "What tools are available?"

**Meraki**:
- "What are the Meraki API rate limits?"
- "Show me how to paginate through Meraki devices"
- "What's the best practice for Meraki API calls?"

**Splunk**:
- "Give me Splunk search syntax examples"
- "How do I optimize Splunk queries?"
- "Show me how to rotate Splunk tokens"

**ThousandEyes**:
- "How do I deduplicate ThousandEyes alerts?"
- "Show me a sample ThousandEyes test configuration"
- "What's quantile dynamic baselining in ThousandEyes?"

**Multi-Platform**:
- "How do I troubleshoot a network outage?"
- "Show me the routing playbook for root cause analysis"
- "Search for rate limiting across all platforms"

## 🔍 File Structure

```
network-rag-mcp/
├── 📄 START_HERE.md          ← You are here!
├── 📄 QUICKSTART.md           ← 5-minute setup guide
├── 📄 INSTALL.md              ← Detailed installation
├── 📄 README.md               ← Full documentation
├── 📄 SUMMARY.md              ← Overview & features
├── 📄 ARCHITECTURE.md         ← How it works
│
├── 🐍 server.py               ← MCP server (main file)
├── 🐍 setup.py                ← Setup script
├── 🐍 populate.py             ← Content loader
├── 📦 requirements.txt        ← Dependencies
├── ⚙️  claude_desktop_config... ← Config example
│
└── 📁 claude-knowledge/       ← RAG documents
    ├── 📁 rag/
    │   ├── 📁 meraki/         ← Meraki docs (5 files)
    │   ├── 📁 splunk/         ← Splunk docs (5 files)
    │   └── 📁 thousandeyes/   ← ThousandEyes docs (5 files)
    └── 📁 playbooks/          ← Routing playbook (1 file)
```

## ⚠️ Troubleshooting

### Server Not Showing Up?
1. Use **absolute paths** in config (not relative)
2. Restart Claude Desktop **completely** (Cmd+Q on Mac)
3. Check JSON syntax in config file

### Import Errors?
```bash
pip install --upgrade -r requirements.txt
```

### Permission Errors? (macOS/Linux)
```bash
chmod +x server.py
```

### Files Not Found?
Make sure you ran:
```bash
python setup.py
python populate.py
```

**More help**: See [INSTALL.md](INSTALL.md#troubleshooting)

## 🎓 Learning Path

1. **Start**: Read this file
2. **Setup**: Follow QUICKSTART.md
3. **Test**: Ask Claude example questions
4. **Learn**: Read ARCHITECTURE.md to understand how it works
5. **Customize**: Edit files in `claude-knowledge/` with your content
6. **Extend**: Add new platforms or topics

## 🛠️ Customization

### Add Your Own Content
Edit files in `claude-knowledge/rag/<platform>/` with your specific information.

### Add New Platforms
1. Create: `claude-knowledge/rag/newplatform/`
2. Add files: `best_practices.md`, etc.
3. Update: `server.py` to include the new platform

### Add New Topics
1. Create: `claude-knowledge/rag/<platform>/new_topic.md`
2. Update: `server.py` topics_map

## 🔐 Security

- ✅ **Local only** - No internet required
- ✅ **Read-only** - Server only reads files
- ✅ **No credentials** - Docs are documentation, not secrets
- ✅ **Private** - All data stays on your machine

## 📊 System Requirements

- **Python**: 3.10 or higher
- **Claude Desktop**: Latest version
- **Disk Space**: ~25KB (tiny!)
- **OS**: macOS, Windows, or Linux

## 🚦 Status Check

After setup, verify everything is working:

1. ✅ Claude Desktop is running
2. ✅ Config file is updated with correct path
3. ✅ `claude-knowledge/` folder exists
4. ✅ Dependencies are installed
5. ✅ Claude responds to "List available resources"

If all ✅, you're ready to go!

## 💬 Need Help?

**Common Issues**: See [INSTALL.md](INSTALL.md#troubleshooting)  
**How It Works**: See [ARCHITECTURE.md](ARCHITECTURE.md)  
**Full Docs**: See [README.md](README.md)  

**MCP Framework**: https://github.com/jlowin/fastmcp  
**Claude Support**: https://support.claude.com  

## 🎉 Next Steps

1. **Test** with the example questions above
2. **Customize** RAG docs with your team's specific info
3. **Share** config with teammates (they need same setup)
4. **Explore** by asking Claude creative questions!

---

**Ready to start?**

Run these three commands:
```bash
python setup.py
python populate.py
pip install -r requirements.txt
```

Then follow step 3 above to configure Claude Desktop.

**Welcome to AI-powered network operations!** 🚀

---

**Version**: 1.0.0  
**Created**: October 2025  
**Python**: 3.10+  
**Framework**: FastMCP 0.2.0+

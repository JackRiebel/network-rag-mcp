#!/usr/bin/env python3
"""
Network RAG MCP Server
Serves RAG documents for Meraki, Splunk, and ThousandEyes best practices
"""

import os
import json
import yaml
from pathlib import Path
from typing import Optional, List
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("Network RAG")

# Base path for knowledge documents
KNOWLEDGE_BASE = Path(__file__).parent / "claude-knowledge"


@mcp.tool()
def get_best_practices(platform: str) -> str:
    """
    Retrieve best practices documentation for a specific platform.
    
    Args:
        platform: Platform name (meraki, splunk, or thousandeyes)
    
    Returns:
        Markdown formatted best practices documentation
    """
    platform = platform.lower()
    valid_platforms = ["meraki", "splunk", "thousandeyes"]
    
    if platform not in valid_platforms:
        return f"Error: Platform must be one of {valid_platforms}"
    
    file_path = KNOWLEDGE_BASE / "rag" / platform / "best_practices.md"
    
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return f"# {platform.title()} Best Practices\n\n{content}"
    except FileNotFoundError:
        return f"Error: Best practices file not found for {platform}"
    except Exception as e:
        return f"Error reading file: {str(e)}"


@mcp.tool()
def get_api_schema(platform: str, format: str = "yaml") -> str:
    """
    Retrieve API schema documentation for a platform.
    
    Args:
        platform: Platform name (meraki, splunk, or thousandeyes)
        format: Schema format (yaml or json)
    
    Returns:
        API schema in requested format
    """
    platform = platform.lower()
    valid_platforms = ["meraki", "splunk", "thousandeyes"]
    
    if platform not in valid_platforms:
        return f"Error: Platform must be one of {valid_platforms}"
    
    # Platform-specific schema files
    schema_files = {
        "meraki": {
            "yaml": "api_schemas.yaml",
            "json": "dashboards.json"
        },
        "splunk": {
            "json": "notable_events.json"
        },
        "thousandeyes": {
            "json": "tests.json",
            "yaml": "alerts.yaml"
        }
    }
    
    if platform not in schema_files:
        return f"No schema available for {platform}"
    
    if format not in schema_files[platform]:
        available = ", ".join(schema_files[platform].keys())
        return f"Format '{format}' not available for {platform}. Available: {available}"
    
    file_name = schema_files[platform][format]
    file_path = KNOWLEDGE_BASE / "rag" / platform / file_name
    
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return f"# {platform.title()} API Schema ({format.upper()})\n\n```{format}\n{content}\n```"
    except FileNotFoundError:
        return f"Error: Schema file not found: {file_name}"
    except Exception as e:
        return f"Error reading file: {str(e)}"


@mcp.tool()
def get_technical_guide(platform: str, topic: str) -> str:
    """
    Retrieve specific technical guides for a platform.
    
    Args:
        platform: Platform name (meraki, splunk, or thousandeyes)
        topic: Topic name (e.g., pagination, rate_limits, optimization, etc.)
    
    Returns:
        Technical guide content
    """
    platform = platform.lower()
    topic = topic.lower()
    
    valid_platforms = ["meraki", "splunk", "thousandeyes"]
    
    if platform not in valid_platforms:
        return f"Error: Platform must be one of {valid_platforms}"
    
    # Map of available topics per platform
    topics_map = {
        "meraki": ["pagination", "rate_limits"],
        "splunk": ["search_syntax", "optimization", "token_rotation"],
        "thousandeyes": ["alert_dedup", "test_query"]
    }
    
    if platform not in topics_map:
        return f"No topics available for {platform}"
    
    if topic not in topics_map[platform]:
        available = ", ".join(topics_map[platform])
        return f"Topic '{topic}' not available for {platform}. Available: {available}"
    
    file_path = KNOWLEDGE_BASE / "rag" / platform / f"{topic}.md"
    
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return f"# {platform.title()} - {topic.replace('_', ' ').title()}\n\n{content}"
    except FileNotFoundError:
        return f"Error: Guide not found: {topic}.md"
    except Exception as e:
        return f"Error reading file: {str(e)}"


@mcp.tool()
def get_routing_playbook() -> str:
    """
    Retrieve the network observability task routing playbook.
    
    Returns:
        Complete routing playbook with intent detection and execution steps
    """
    file_path = KNOWLEDGE_BASE / "playbooks" / "routing_playbook.md"
    
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return f"# Network Observability Task Router\n\n{content}"
    except FileNotFoundError:
        return "Error: Routing playbook not found"
    except Exception as e:
        return f"Error reading file: {str(e)}"


@mcp.tool()
def search_knowledge_base(query: str, platforms: Optional[List[str]] = None) -> str:
    """
    Search across all RAG documents for relevant information.
    
    Args:
        query: Search query string
        platforms: Optional list of platforms to search (defaults to all)
    
    Returns:
        Relevant excerpts from matching documents
    """
    if platforms is None:
        platforms = ["meraki", "splunk", "thousandeyes"]
    
    query_lower = query.lower()
    results = []
    
    # Search through all markdown files
    for platform in platforms:
        platform_path = KNOWLEDGE_BASE / "rag" / platform
        
        if not platform_path.exists():
            continue
        
        for md_file in platform_path.glob("*.md"):
            try:
                with open(md_file, 'r') as f:
                    content = f.read()
                
                # Simple search: find paragraphs containing query terms
                if query_lower in content.lower():
                    # Extract relevant sections
                    lines = content.split('\n')
                    relevant_lines = []
                    
                    for i, line in enumerate(lines):
                        if query_lower in line.lower():
                            # Get context: 2 lines before and after
                            start = max(0, i - 2)
                            end = min(len(lines), i + 3)
                            context = '\n'.join(lines[start:end])
                            relevant_lines.append(context)
                    
                    if relevant_lines:
                        results.append({
                            "platform": platform,
                            "file": md_file.name,
                            "excerpts": relevant_lines[:3]  # Limit to 3 excerpts per file
                        })
            
            except Exception as e:
                continue
    
    if not results:
        return f"No results found for query: '{query}'"
    
    # Format results
    output = [f"# Search Results for: '{query}'\n"]
    
    for result in results:
        output.append(f"\n## {result['platform'].title()} - {result['file']}\n")
        for i, excerpt in enumerate(result['excerpts'], 1):
            output.append(f"### Excerpt {i}\n```\n{excerpt}\n```\n")
    
    return '\n'.join(output)


@mcp.tool()
def list_available_resources() -> str:
    """
    List all available RAG resources organized by platform.
    
    Returns:
        Structured list of all available documentation
    """
    resources = {
        "platforms": {},
        "playbooks": []
    }
    
    # Scan RAG directory
    rag_path = KNOWLEDGE_BASE / "rag"
    if rag_path.exists():
        for platform_dir in rag_path.iterdir():
            if platform_dir.is_dir():
                platform_name = platform_dir.name
                resources["platforms"][platform_name] = {
                    "markdown": [],
                    "json": [],
                    "yaml": []
                }
                
                for file in platform_dir.iterdir():
                    if file.suffix == ".md":
                        resources["platforms"][platform_name]["markdown"].append(file.name)
                    elif file.suffix == ".json":
                        resources["platforms"][platform_name]["json"].append(file.name)
                    elif file.suffix in [".yaml", ".yml"]:
                        resources["platforms"][platform_name]["yaml"].append(file.name)
    
    # Scan playbooks directory
    playbooks_path = KNOWLEDGE_BASE / "playbooks"
    if playbooks_path.exists():
        for file in playbooks_path.glob("*.md"):
            resources["playbooks"].append(file.name)
    
    return json.dumps(resources, indent=2)


@mcp.tool()
def get_platform_overview(platform: str) -> str:
    """
    Get a comprehensive overview of all available documentation for a platform.
    
    Args:
        platform: Platform name (meraki, splunk, or thousandeyes)
    
    Returns:
        Overview of all available resources and quick-start guide
    """
    platform = platform.lower()
    valid_platforms = ["meraki", "splunk", "thousandeyes"]
    
    if platform not in valid_platforms:
        return f"Error: Platform must be one of {valid_platforms}"
    
    overview = [f"# {platform.title()} Documentation Overview\n"]
    
    # List available files
    platform_path = KNOWLEDGE_BASE / "rag" / platform
    
    if not platform_path.exists():
        return f"No documentation found for {platform}"
    
    overview.append("## Available Resources\n")
    
    md_files = list(platform_path.glob("*.md"))
    json_files = list(platform_path.glob("*.json"))
    yaml_files = list(platform_path.glob("*.yaml"))
    
    if md_files:
        overview.append("### Guides (Markdown)")
        for f in md_files:
            overview.append(f"- {f.stem.replace('_', ' ').title()}")
        overview.append("")
    
    if json_files:
        overview.append("### Sample Data (JSON)")
        for f in json_files:
            overview.append(f"- {f.stem.replace('_', ' ').title()}")
        overview.append("")
    
    if yaml_files:
        overview.append("### Schemas (YAML)")
        for f in yaml_files:
            overview.append(f"- {f.stem.replace('_', ' ').title()}")
        overview.append("")
    
    # Add quick-start commands
    overview.append("## Quick Start\n")
    overview.append("Use these tools to access specific content:")
    overview.append(f"- `get_best_practices('{platform}')`")
    overview.append(f"- `get_api_schema('{platform}', 'json')` or `'yaml'`")
    overview.append(f"- `get_technical_guide('{platform}', 'topic_name')`")
    
    return '\n'.join(overview)


# Run the server
if __name__ == "__main__":
    mcp.run()

#!/usr/bin/env python3
"""
Setup script to create the knowledge base structure and populate with sample files
"""

import os
from pathlib import Path

# Base structure
STRUCTURE = {
    "rag/meraki": [
        "dashboards.json",
        "api_schemas.yaml",
        "best_practices.md",
        "pagination.md",
        "rate_limits.md"
    ],
    "rag/splunk": [
        "notable_events.json",
        "search_syntax.md",
        "best_practices.md",
        "optimization.md",
        "token_rotation.md"
    ],
    "rag/thousandeyes": [
        "tests.json",
        "alerts.yaml",
        "best_practices.md",
        "alert_dedup.md",
        "test_query.md"
    ],
    "playbooks": [
        "routing_playbook.md"
    ]
}

def create_knowledge_base():
    """Create the claude-knowledge folder structure"""
    base_path = Path(__file__).parent / "claude-knowledge"
    
    print(f"Creating knowledge base at: {base_path}")
    
    for folder, files in STRUCTURE.items():
        folder_path = base_path / folder
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {folder}")
        
        for file in files:
            file_path = folder_path / file
            if not file_path.exists():
                file_path.touch()
                print(f"  ✓ Created file: {file}")
            else:
                print(f"  - File exists: {file}")
    
    print("\n✅ Knowledge base structure created successfully!")
    print("\nNext steps:")
    print("1. Copy your RAG document content into the files in claude-knowledge/")
    print("2. Install dependencies: pip install -r requirements.txt")
    print("3. Configure Claude Desktop (see README.md)")
    print("4. Restart Claude Desktop")
    
    return base_path

if __name__ == "__main__":
    create_knowledge_base()

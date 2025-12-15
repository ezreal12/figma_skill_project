---
name: figma-annotations
description: Manage annotations, node scanning by type, reactions, and connector relationships
---

## Purpose

Work with Figma annotations, scan nodes by type, manage prototype reactions, and create connector relationships between nodes. Essential for documentation, prototyping, and node discovery.

## When to Use

- Adding or reading annotations on nodes
- Scanning for specific node types (e.g., all frames, all text)
- Working with prototype interactions and reactions
- Creating connections between nodes with connectors

## Supported Commands

**Core Commands:**
- `get_annotations` - Read annotations on a node
- `set_annotation` - Add annotation to a single node
- `set_multiple_annotations` - Add annotations to multiple nodes
- `scan_nodes_by_types` - Find all nodes of specific types
- `get_reactions` - Get prototype reactions on a node
- `set_default_connector` - Set default connector properties
- `create_connections` - Create connector lines between nodes

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Add annotation
send_command('set_annotation', {
    "nodeId": "5:10",
    "text": "This needs review"
})

# Scan for all frames
frames = send_command('scan_nodes_by_types', {
    "types": ["FRAME"]
})

# Create connection
send_command('create_connections', {
    "startNodeId": "5:10",
    "endNodeId": "5:11"
})
```

## Node Type Scanning

**Common Node Types:**
- `FRAME` - Frames and auto-layout frames
- `TEXT` - Text nodes
- `RECTANGLE` - Rectangle shapes
- `COMPONENT` - Main components
- `INSTANCE` - Component instances
- `GROUP` - Groups
- `SECTION` - Sections

**Usage:**
```python
# Find all text and frames
result = send_command('scan_nodes_by_types', {
    "types": ["TEXT", "FRAME"]
})
```

## Examples

**Example 1: Add Annotations**
```
사용자: "이 노드에 '검토 필요' 주석을 달아줘"

→ set_annotation 호출
→ text: "검토 필요"
```

**Example 2: Find All Frames**
```
사용자: "모든 프레임을 찾아줘"

→ scan_nodes_by_types 호출
→ types: ["FRAME"]
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

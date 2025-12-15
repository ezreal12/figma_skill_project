---
name: figma-layout
description: Manage node positioning, sizing, auto-layout, and deletion operations
---

## Purpose

Control the physical layout and structure of Figma nodes including positioning, sizing, auto-layout properties, cloning, and deletion. Essential for organizing and structuring design elements.

## When to Use

- Moving or resizing nodes
- Setting up auto-layout frames
- Configuring padding, spacing, and alignment
- Cloning nodes or deleting elements
- Batch deletion operations

## Supported Commands

**Core Commands:**
- `move_node` - Change node position (x, y)
- `resize_node` - Change node dimensions (width, height)
- `delete_node` - Delete a single node
- `delete_multiple_nodes` - Delete multiple nodes at once
- `clone_node` - Duplicate a node
- `set_layout_mode` - Enable/configure auto-layout
- `set_padding` - Set auto-layout padding
- `set_axis_align` - Set alignment along primary/counter axis
- `set_layout_sizing` - Set sizing mode (fixed, fill, hug)
- `set_item_spacing` - Set spacing between items

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Move a node
send_command('move_node', {"nodeId": "5:10", "x": 100, "y": 200})

# Resize a node
send_command('resize_node', {"nodeId": "5:10", "width": 300, "height": 150})

# Enable auto-layout
send_command('set_layout_mode', {"nodeId": "5:10", "layoutMode": "HORIZONTAL"})
```

## Auto-Layout Workflow

Complete auto-layout setup:
1. `set_layout_mode` - Enable auto-layout (HORIZONTAL/VERTICAL)
2. `set_padding` - Set internal padding
3. `set_item_spacing` - Set spacing between items
4. `set_axis_align` - Set alignment
5. `set_layout_sizing` - Set sizing mode

## Examples

**Example 1: Position Elements**
```
사용자: "이 버튼을 (100, 200) 위치로 옮겨줘"

→ move_node 호출
→ x: 100, y: 200 설정
```

**Example 2: Auto-Layout Setup**
```
사용자: "이 프레임을 수평 auto-layout으로 만들어줘"

→ set_layout_mode (HORIZONTAL)
→ set_item_spacing (16)
→ set_padding (24)
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

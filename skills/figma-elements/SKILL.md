---
name: figma-elements
description: Create new design elements including rectangles, frames, and text nodes
---

## Purpose

Create new design elements in Figma documents programmatically. Essential for generating designs, creating templates, or automating design tasks.

## When to Use

- Creating new shapes (rectangles, frames)
- Adding new text nodes with content
- Building design templates programmatically
- Automating design element generation

## Supported Commands

**Core Commands:**
- `create_rectangle` - Create a new rectangle shape
- `create_frame` - Create a new frame
- `create_text` - Create a new text node with content

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Create rectangle
rect = send_command('create_rectangle', {
    "x": 100,
    "y": 200,
    "width": 300,
    "height": 150
})

# Create frame
frame = send_command('create_frame', {
    "x": 0,
    "y": 0,
    "width": 800,
    "height": 600,
    "name": "Container"
})

# Create text
text = send_command('create_text', {
    "x": 100,
    "y": 100,
    "characters": "Hello World"
})
```

## Element Creation Parameters

**Common Parameters:**
- `x`, `y` - Position coordinates
- `width`, `height` - Dimensions
- `name` - Optional element name

**Text-Specific:**
- `characters` - Text content
- Font properties applied after creation via styling commands

## Examples

**Example 1: Create Shape**
```
사용자: "300x200 크기의 사각형을 (100, 100) 위치에 만들어줘"

→ create_rectangle 호출
→ x: 100, y: 100, width: 300, height: 200
```

**Example 2: Create Template**
```
사용자: "카드 레이아웃 템플릿을 만들어줘"

→ create_frame (외부 프레임)
→ create_rectangle (이미지 영역)
→ create_text (제목)
→ create_text (설명)
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

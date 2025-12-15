---
name: figma-styling
description: Apply visual styles including fills, strokes, and corner radius to nodes
---

## Purpose

Apply and modify visual styling properties to Figma nodes including fill colors, stroke colors, and corner radius. Essential for controlling the visual appearance of design elements.

## When to Use

- Changing fill colors of shapes, frames, or text
- Applying stroke colors and borders
- Setting corner radius for rounded corners
- Batch styling operations across multiple nodes

## Supported Commands

**Core Commands:**
- `set_fill_color` - Set fill color with RGB/RGBA values
- `set_stroke_color` - Set stroke color and weight
- `set_corner_radius` - Set corner radius for rounded corners

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Set fill color (RGB with opacity)
send_command('set_fill_color', {
    "nodeId": "5:10",
    "r": 1.0,
    "g": 0.5,
    "b": 0.0,
    "opacity": 1.0
})

# Set stroke
send_command('set_stroke_color', {
    "nodeId": "5:10",
    "r": 0.0,
    "g": 0.0,
    "b": 0.0,
    "strokeWeight": 2
})

# Set corner radius
send_command('set_corner_radius', {
    "nodeId": "5:10",
    "radius": 8
})
```

## Color Format

**RGB Values:** 0.0 to 1.0 (not 0-255)
- Red = 1.0, Green = 0.5, Blue = 0.0 → Orange
- Opacity: 0.0 (transparent) to 1.0 (opaque)

**Common Colors:**
- White: `{r: 1.0, g: 1.0, b: 1.0}`
- Black: `{r: 0.0, g: 0.0, b: 0.0}`
- Red: `{r: 1.0, g: 0.0, b: 0.0}`
- Blue: `{r: 0.0, g: 0.5, b: 1.0}`

## Examples

**Example 1: Apply Brand Color**
```
사용자: "이 버튼을 브랜드 컬러(파란색)로 바꿔줘"

→ set_fill_color 호출
→ r: 0.0, g: 0.5, b: 1.0
```

**Example 2: Add Border**
```
사용자: "검은색 테두리 2px 추가해줘"

→ set_stroke_color 호출
→ r: 0.0, g: 0.0, b: 0.0, strokeWeight: 2
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

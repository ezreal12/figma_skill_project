---
name: figma-export
description: Export Figma nodes as images in various formats (PNG, JPG, SVG, PDF)
---

## Purpose

Export Figma nodes as image files in various formats. Essential for generating assets, creating mockups, or extracting design elements.

## When to Use

- Exporting designs as image files
- Generating design assets for development
- Creating thumbnails or previews
- Batch exporting multiple nodes

## Supported Commands

**Core Commands:**
- `export_node_as_image` - Export a node as an image file

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Export as PNG
result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "PNG",
    "scale": 2
})

# Export as SVG
result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "SVG"
})
```

## Export Formats

**Supported Formats:**
- `PNG` - Raster image (supports scale)
- `JPG` - Raster image (supports scale, no transparency)
- `SVG` - Vector image (scalable)
- `PDF` - Document format (scalable)

**Scale Options (PNG/JPG only):**
- `1` - 1x (default)
- `2` - 2x (retina)
- `3` - 3x (high DPI)

## Export Settings

**Quality Options:**
- PNG: Lossless compression
- JPG: Set quality with `quality` parameter (0-100)
- SVG: Vector, no quality parameter
- PDF: Vector, no quality parameter

## Examples

**Example 1: Export Component**
```
사용자: "이 컴포넌트를 PNG로 내보내줘"

→ export_node_as_image 호출
→ format: "PNG", scale: 2
```

**Example 2: Batch Export**
```
사용자: "모든 프레임을 이미지로 내보내줘"

→ scan_nodes_by_types (FRAME)
→ export_node_as_image (각 프레임마다)
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

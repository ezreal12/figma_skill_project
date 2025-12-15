# Input/Output Schemas

## export_node_as_image

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "format": {
      "type": "string",
      "enum": ["PNG", "JPG", "SVG", "PDF"]
    },
    "scale": {
      "type": "number",
      "enum": [1, 2, 3],
      "description": "Only for PNG/JPG formats"
    },
    "quality": {
      "type": "number",
      "minimum": 0,
      "maximum": 100,
      "description": "Only for JPG format"
    }
  },
  "required": ["nodeId", "format"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": {"type": "boolean"},
    "nodeId": {"type": "string"},
    "imageData": {
      "type": "string",
      "description": "Base64 encoded for PNG/JPG/PDF, raw SVG string for SVG"
    },
    "format": {"type": "string"}
  }
}
```

**Format-Specific Notes:**

**PNG Export:**
- Supports transparency
- Lossless compression
- Best for UI elements, icons with transparency

**JPG Export:**
- No transparency support
- Lossy compression
- Best for photos, large images
- Use `quality` parameter to control file size

**SVG Export:**
- Vector format (scalable)
- Returns SVG XML string (not base64)
- Best for icons, logos
- No `scale` parameter

**PDF Export:**
- Vector format (scalable)
- Returns base64 encoded PDF
- Best for print-ready documents
- No `scale` parameter

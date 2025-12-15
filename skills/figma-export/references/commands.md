# figma-export Commands

## export_node_as_image

**Description:** Export a node as an image file

**Input:**
```json
{
  "nodeId": "5:10",
  "format": "PNG",
  "scale": 2
}
```

**Output:**
```json
{
  "success": true,
  "nodeId": "5:10",
  "imageData": "base64_encoded_image_data",
  "format": "PNG"
}
```

**Supported Formats:**
- `"PNG"` - Portable Network Graphics (lossless, transparency)
- `"JPG"` - JPEG (lossy, no transparency)
- `"SVG"` - Scalable Vector Graphics (vector)
- `"PDF"` - Portable Document Format (vector)

**Scale Parameter (PNG/JPG only):**
- `1` - 1x resolution (default)
- `2` - 2x resolution (retina displays)
- `3` - 3x resolution (high DPI)
- Not applicable for SVG/PDF (vector formats)

**Optional Parameters:**
```json
{
  "nodeId": "5:10",
  "format": "JPG",
  "scale": 2,
  "quality": 90
}
```

**Quality Parameter (JPG only):**
- Range: 0-100
- Default: 90
- Higher values = better quality, larger file size

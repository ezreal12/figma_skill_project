# figma-document Commands

## get_document_info

**Description:** Get overall document information including pages, root nodes, and metadata

**Input Parameters:**
- None

**Output:**
```json
{
  "id": "0:0",
  "name": "Document Name",
  "pages": [
    {
      "id": "1:1",
      "name": "Page 1",
      "type": "PAGE"
    }
  ],
  "root": {
    "id": "0:0",
    "children": [...],
    "type": "DOCUMENT"
  }
}
```

**Error Responses:**
- `"Connection refused"` - WebSocket server not running
- `"Timeout"` - Figma plugin not responding

---

## get_selection

**Description:** Get information about currently selected nodes

**Input Parameters:**
- None

**Output:**
```json
{
  "selectedNodeIds": ["5:10", "5:11"],
  "nodes": [
    {
      "id": "5:10",
      "name": "Button",
      "type": "COMPONENT",
      "x": 100,
      "y": 200
    }
  ]
}
```

---

## read_my_design

**Description:** Get detailed design information without explicit parameters

**Input Parameters:**
- None

**Output:**
Similar to get_selection but with more detailed styling information

---

## get_node_info

**Description:** Get detailed information about a specific node

**Input Parameters:**
```json
{
  "nodeId": "5:10"
}
```

**Output:**
```json
{
  "id": "5:10",
  "name": "Button",
  "type": "COMPONENT",
  "x": 100,
  "y": 200,
  "width": 200,
  "height": 50,
  "children": [...],
  "fills": [...],
  "strokes": [...]
}
```

---

## get_nodes_info

**Description:** Get detailed information about multiple nodes at once

**Input Parameters:**
```json
{
  "nodeIds": ["5:10", "5:11", "5:12"]
}
```

**Output:**
```json
{
  "nodes": [
    {
      "id": "5:10",
      "name": "Button 1",
      "type": "COMPONENT",
      "x": 100,
      "y": 200
    },
    {
      "id": "5:11",
      "name": "Button 2",
      "type": "COMPONENT",
      "x": 150,
      "y": 250
    }
  ]
}
```

---

## set_focus

**Description:** Select and focus viewport on a specific node

**Input Parameters:**
```json
{
  "nodeId": "5:10"
}
```

**Output:**
```json
{
  "success": true,
  "focusedNodeId": "5:10"
}
```

---

## set_selections

**Description:** Select multiple nodes and focus viewport

**Input Parameters:**
```json
{
  "nodeIds": ["5:10", "5:11", "5:12"]
}
```

**Output:**
```json
{
  "success": true,
  "selectedNodeIds": ["5:10", "5:11", "5:12"]
}
```

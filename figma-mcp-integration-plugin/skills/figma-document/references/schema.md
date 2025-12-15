# Input/Output Schemas

## get_document_info

**Input Schema:**
```json
{}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "id": { "type": "string" },
    "name": { "type": "string" },
    "pages": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": { "type": "string" },
          "name": { "type": "string" },
          "type": { "type": "string" }
        }
      }
    },
    "root": {
      "type": "object",
      "properties": {
        "id": { "type": "string" },
        "type": { "type": "string" },
        "children": { "type": "array" }
      }
    }
  }
}
```

---

## get_selection

**Input Schema:**
```json
{}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "selectedNodeIds": {
      "type": "array",
      "items": { "type": "string" }
    },
    "nodes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": { "type": "string" },
          "name": { "type": "string" },
          "type": { "type": "string" },
          "x": { "type": "number" },
          "y": { "type": "number" }
        }
      }
    }
  }
}
```

---

## get_node_info

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": { "type": "string" }
  },
  "required": ["nodeId"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "id": { "type": "string" },
    "name": { "type": "string" },
    "type": { "type": "string" },
    "x": { "type": "number" },
    "y": { "type": "number" },
    "width": { "type": "number" },
    "height": { "type": "number" },
    "children": { "type": "array" },
    "fills": { "type": "array" },
    "strokes": { "type": "array" }
  }
}
```

---

## get_nodes_info

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeIds": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": ["nodeIds"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": { "type": "string" },
          "name": { "type": "string" },
          "type": { "type": "string" },
          "x": { "type": "number" },
          "y": { "type": "number" }
        }
      }
    }
  }
}
```

---

## set_focus

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": { "type": "string" }
  },
  "required": ["nodeId"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": { "type": "boolean" },
    "focusedNodeId": { "type": "string" }
  }
}
```

---

## set_selections

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeIds": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": ["nodeIds"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": { "type": "boolean" },
    "selectedNodeIds": {
      "type": "array",
      "items": { "type": "string" }
    }
  }
}
```

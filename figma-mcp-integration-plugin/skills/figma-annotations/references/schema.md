# Input/Output Schemas

## get_annotations

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"}
  },
  "required": ["nodeId"]
}
```

---

## set_annotation

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "text": {"type": "string"}
  },
  "required": ["nodeId", "text"]
}
```

---

## set_multiple_annotations

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "annotations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "nodeId": {"type": "string"},
          "text": {"type": "string"}
        }
      }
    }
  },
  "required": ["annotations"]
}
```

---

## scan_nodes_by_types

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "types": {
      "type": "array",
      "items": {"type": "string"}
    }
  },
  "required": ["types"]
}
```

---

## create_connections

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "startNodeId": {"type": "string"},
    "endNodeId": {"type": "string"}
  },
  "required": ["startNodeId", "endNodeId"]
}
```

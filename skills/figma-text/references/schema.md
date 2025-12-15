# Input/Output Schemas

## scan_text_nodes

**Input Schema:**
```json
{}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "textNodes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": { "type": "string" },
          "name": { "type": "string" },
          "characters": { "type": "string" },
          "type": { "type": "string" }
        }
      }
    }
  }
}
```

---

## set_text_content

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": { "type": "string" },
    "characters": { "type": "string" }
  },
  "required": ["nodeId", "characters"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": { "type": "boolean" },
    "nodeId": { "type": "string" }
  }
}
```

---

## set_multiple_text_contents

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "updates": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "nodeId": { "type": "string" },
          "characters": { "type": "string" }
        },
        "required": ["nodeId", "characters"]
      }
    }
  },
  "required": ["updates"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": { "type": "boolean" },
    "updated": { "type": "number" },
    "chunks": { "type": "number" }
  }
}
```

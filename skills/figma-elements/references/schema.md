# Input/Output Schemas

## create_rectangle

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "x": {"type": "number"},
    "y": {"type": "number"},
    "width": {"type": "number"},
    "height": {"type": "number"},
    "name": {"type": "string"}
  },
  "required": ["x", "y", "width", "height"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": {"type": "boolean"},
    "nodeId": {"type": "string"}
  }
}
```

---

## create_frame

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "x": {"type": "number"},
    "y": {"type": "number"},
    "width": {"type": "number"},
    "height": {"type": "number"},
    "name": {"type": "string"}
  },
  "required": ["x", "y", "width", "height"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": {"type": "boolean"},
    "nodeId": {"type": "string"}
  }
}
```

---

## create_text

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "x": {"type": "number"},
    "y": {"type": "number"},
    "characters": {"type": "string"},
    "name": {"type": "string"}
  },
  "required": ["x", "y", "characters"]
}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "success": {"type": "boolean"},
    "nodeId": {"type": "string"}
  }
}
```

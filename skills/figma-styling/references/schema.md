# Input/Output Schemas

## set_fill_color

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "r": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "g": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "b": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "opacity": {"type": "number", "minimum": 0.0, "maximum": 1.0}
  },
  "required": ["nodeId", "r", "g", "b"]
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

## set_stroke_color

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "r": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "g": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "b": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "strokeWeight": {"type": "number", "minimum": 0}
  },
  "required": ["nodeId", "r", "g", "b", "strokeWeight"]
}
```

---

## set_corner_radius

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "radius": {"type": "number", "minimum": 0}
  },
  "required": ["nodeId", "radius"]
}
```

# Input/Output Schemas

## move_node

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "x": {"type": "number"},
    "y": {"type": "number"}
  },
  "required": ["nodeId", "x", "y"]
}
```

---

## resize_node

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "width": {"type": "number"},
    "height": {"type": "number"}
  },
  "required": ["nodeId", "width", "height"]
}
```

---

## delete_node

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

## delete_multiple_nodes

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeIds": {
      "type": "array",
      "items": {"type": "string"}
    }
  },
  "required": ["nodeIds"]
}
```

---

## set_layout_mode

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "layoutMode": {"type": "string", "enum": ["HORIZONTAL", "VERTICAL", "NONE"]}
  },
  "required": ["nodeId", "layoutMode"]
}
```

---

## set_padding

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "padding": {"type": "number"}
  },
  "required": ["nodeId", "padding"]
}
```

---

## set_axis_align

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "primaryAxisAlign": {"type": "string"},
    "counterAxisAlign": {"type": "string"}
  },
  "required": ["nodeId"]
}
```

---

## set_layout_sizing

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "primaryAxisSizing": {"type": "string"},
    "counterAxisSizing": {"type": "string"}
  },
  "required": ["nodeId"]
}
```

---

## set_item_spacing

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "nodeId": {"type": "string"},
    "itemSpacing": {"type": "number"}
  },
  "required": ["nodeId", "itemSpacing"]
}
```

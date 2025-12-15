# Input/Output Schemas

## get_styles

**Input Schema:**
```json
{}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "textStyles": {"type": "array"},
    "colorStyles": {"type": "array"}
  }
}
```

---

## get_local_components

**Input Schema:**
```json
{}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "components": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {"type": "string"},
          "name": {"type": "string"},
          "type": {"type": "string"}
        }
      }
    }
  }
}
```

---

## create_component_instance

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "componentId": {"type": "string"},
    "x": {"type": "number"},
    "y": {"type": "number"}
  },
  "required": ["componentId", "x", "y"]
}
```

---

## get_instance_overrides

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "instanceId": {"type": "string"}
  },
  "required": ["instanceId"]
}
```

---

## set_instance_overrides

**Input Schema:**
```json
{
  "type": "object",
  "properties": {
    "instanceId": {"type": "string"},
    "overrides": {"type": "object"}
  },
  "required": ["instanceId", "overrides"]
}
```

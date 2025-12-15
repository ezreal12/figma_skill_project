# figma-components Commands

## get_styles

**Description:** Get all text and color styles in document

**Input:**
```json
{}
```

**Output:**
```json
{
  "textStyles": [
    {"id": "1:1", "name": "Heading 1", "type": "TEXT"}
  ],
  "colorStyles": [
    {"id": "2:1", "name": "Primary", "type": "FILL"}
  ]
}
```

---

## get_local_components

**Description:** Get all local components (main components)

**Input:**
```json
{}
```

**Output:**
```json
{
  "components": [
    {"id": "5:10", "name": "Button/Primary", "type": "COMPONENT"}
  ]
}
```

---

## create_component_instance

**Description:** Create instance from component

**Input:**
```json
{
  "componentId": "5:10",
  "x": 100,
  "y": 200
}
```

**Output:**
```json
{
  "success": true,
  "instanceId": "5:20"
}
```

---

## get_instance_overrides

**Description:** Get overridable properties of instance

**Input:**
```json
{
  "instanceId": "5:20"
}
```

**Output:**
```json
{
  "overrides": {
    "text": "Button Text",
    "visible": true
  }
}
```

---

## set_instance_overrides

**Description:** Modify component instance overrides

**Input:**
```json
{
  "instanceId": "5:20",
  "overrides": {
    "text": "Custom Text"
  }
}
```

**Output:**
```json
{
  "success": true,
  "instanceId": "5:20"
}
```

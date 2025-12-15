# figma-annotations Commands

## get_annotations

**Description:** Read annotations on a node

**Input:**
```json
{"nodeId": "5:10"}
```

**Output:**
```json
{
  "annotations": [
    {"text": "Review needed", "author": "User"}
  ]
}
```

---

## set_annotation

**Description:** Add annotation to a single node

**Input:**
```json
{
  "nodeId": "5:10",
  "text": "This needs review"
}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

---

## set_multiple_annotations

**Description:** Add annotations to multiple nodes

**Input:**
```json
{
  "annotations": [
    {"nodeId": "5:10", "text": "Review 1"},
    {"nodeId": "5:11", "text": "Review 2"}
  ]
}
```

**Output:**
```json
{"success": true, "annotated": 2}
```

---

## scan_nodes_by_types

**Description:** Find all nodes of specific types

**Input:**
```json
{
  "types": ["FRAME", "TEXT"]
}
```

**Output:**
```json
{
  "nodes": [
    {"id": "5:10", "name": "Frame 1", "type": "FRAME"},
    {"id": "5:11", "name": "Text 1", "type": "TEXT"}
  ]
}
```

---

## get_reactions

**Description:** Get prototype reactions on a node

**Input:**
```json
{"nodeId": "5:10"}
```

**Output:**
```json
{
  "reactions": [
    {"action": "NAVIGATE", "trigger": "ON_CLICK"}
  ]
}
```

---

## set_default_connector

**Description:** Set default connector properties

**Input:**
```json
{
  "strokeWeight": 2,
  "stroke": {"r": 0.0, "g": 0.0, "b": 0.0}
}
```

**Output:**
```json
{"success": true}
```

---

## create_connections

**Description:** Create connector lines between nodes

**Input:**
```json
{
  "startNodeId": "5:10",
  "endNodeId": "5:11"
}
```

**Output:**
```json
{
  "success": true,
  "connectorId": "5:20"
}
```

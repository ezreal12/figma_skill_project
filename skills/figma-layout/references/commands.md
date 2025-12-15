# figma-layout Commands

## move_node

**Description:** Change node position

**Input:**
```json
{"nodeId": "5:10", "x": 100, "y": 200}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

---

## resize_node

**Description:** Change node dimensions

**Input:**
```json
{"nodeId": "5:10", "width": 300, "height": 150}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

---

## delete_node

**Description:** Delete a single node

**Input:**
```json
{"nodeId": "5:10"}
```

**Output:**
```json
{"success": true, "deletedNodeId": "5:10"}
```

---

## delete_multiple_nodes

**Description:** Delete multiple nodes at once

**Input:**
```json
{"nodeIds": ["5:10", "5:11", "5:12"]}
```

**Output:**
```json
{"success": true, "deleted": 3}
```

---

## clone_node

**Description:** Duplicate a node

**Input:**
```json
{"nodeId": "5:10"}
```

**Output:**
```json
{"success": true, "clonedNodeId": "5:20"}
```

---

## set_layout_mode

**Description:** Enable/configure auto-layout

**Input:**
```json
{"nodeId": "5:10", "layoutMode": "HORIZONTAL"}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

**Layout Modes:**
- `"HORIZONTAL"` - Horizontal auto-layout
- `"VERTICAL"` - Vertical auto-layout
- `"NONE"` - Disable auto-layout

---

## set_padding

**Description:** Set auto-layout padding

**Input:**
```json
{"nodeId": "5:10", "padding": 24}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

---

## set_axis_align

**Description:** Set alignment along axis

**Input:**
```json
{"nodeId": "5:10", "primaryAxisAlign": "CENTER", "counterAxisAlign": "CENTER"}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

**Alignment Options:**
- `"MIN"`, `"CENTER"`, `"MAX"`
- `"SPACE_BETWEEN"`, `"SPACE_AROUND"` (primary axis only)

---

## set_layout_sizing

**Description:** Set sizing mode

**Input:**
```json
{"nodeId": "5:10", "primaryAxisSizing": "FIXED", "counterAxisSizing": "AUTO"}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

**Sizing Modes:**
- `"FIXED"` - Fixed size
- `"AUTO"` - Hug contents
- `"FILL"` - Fill container

---

## set_item_spacing

**Description:** Set spacing between items

**Input:**
```json
{"nodeId": "5:10", "itemSpacing": 16}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

# figma-text Commands

## scan_text_nodes

**Description:** Get all text nodes in the document with their content

**Input Parameters:**
- None

**Output:**
```json
{
  "textNodes": [
    {
      "id": "5:10",
      "name": "Title",
      "characters": "Hello World",
      "type": "TEXT"
    }
  ]
}
```

---

## set_text_content

**Description:** Update text content of a single text node

**Input Parameters:**
```json
{
  "nodeId": "5:10",
  "characters": "New text content"
}
```

**Output:**
```json
{
  "success": true,
  "nodeId": "5:10"
}
```

---

## set_multiple_text_contents

**Description:** Update multiple text nodes at once with automatic chunking

**Input Parameters:**
```json
{
  "updates": [
    {"nodeId": "5:10", "characters": "Text 1"},
    {"nodeId": "5:11", "characters": "Text 2"}
  ]
}
```

**Output:**
```json
{
  "success": true,
  "updated": 2,
  "chunks": 1
}
```

**Chunking Behavior:**
- Automatically splits into chunks of 50 updates
- For 150 updates: 3 chunks processed sequentially
- Each chunk waits for completion before next

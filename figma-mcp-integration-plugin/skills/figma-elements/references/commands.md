# figma-elements Commands

## create_rectangle

**Description:** Create a new rectangle shape

**Input:**
```json
{
  "x": 100,
  "y": 200,
  "width": 300,
  "height": 150,
  "name": "My Rectangle"
}
```

**Output:**
```json
{
  "success": true,
  "nodeId": "5:20"
}
```

**Note:** `name` is optional

---

## create_frame

**Description:** Create a new frame

**Input:**
```json
{
  "x": 0,
  "y": 0,
  "width": 800,
  "height": 600,
  "name": "Container"
}
```

**Output:**
```json
{
  "success": true,
  "nodeId": "5:21"
}
```

**Note:** `name` is optional

---

## create_text

**Description:** Create a new text node with content

**Input:**
```json
{
  "x": 100,
  "y": 100,
  "characters": "Hello World",
  "name": "Title"
}
```

**Output:**
```json
{
  "success": true,
  "nodeId": "5:22"
}
```

**Note:** `name` is optional

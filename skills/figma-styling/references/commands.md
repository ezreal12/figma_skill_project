# figma-styling Commands

## set_fill_color

**Description:** Set fill color with RGB/RGBA values

**Input:**
```json
{
  "nodeId": "5:10",
  "r": 1.0,
  "g": 0.5,
  "b": 0.0,
  "opacity": 1.0
}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

**Note:** RGB values are 0.0-1.0, not 0-255

---

## set_stroke_color

**Description:** Set stroke color and weight

**Input:**
```json
{
  "nodeId": "5:10",
  "r": 0.0,
  "g": 0.0,
  "b": 0.0,
  "strokeWeight": 2
}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

---

## set_corner_radius

**Description:** Set corner radius for rounded corners

**Input:**
```json
{
  "nodeId": "5:10",
  "radius": 8
}
```

**Output:**
```json
{"success": true, "nodeId": "5:10"}
```

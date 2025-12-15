# Real-World Examples

## Example 1: Export Single Node

**Task:** "이 컴포넌트를 2배 해상도 PNG로 내보내줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "PNG",
    "scale": 2
})

# Save to file
import base64
with open("component.png", "wb") as f:
    f.write(base64.b64decode(result['imageData']))
```

---

## Example 2: Batch Export Frames

**Task:** "모든 프레임을 이미지로 내보내줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command
import base64

# Get all frames
frames = send_command('scan_nodes_by_types', {"types": ["FRAME"]})

# Export each frame
for frame in frames['nodes']:
    result = send_command('export_node_as_image', {
        "nodeId": frame['id'],
        "format": "PNG",
        "scale": 2
    })

    # Save with frame name
    filename = f"{frame['name']}.png"
    with open(filename, "wb") as f:
        f.write(base64.b64decode(result['imageData']))
```

---

## Example 3: Export as SVG

**Task:** "이 아이콘을 SVG로 내보내줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "SVG"
})

# Save SVG
with open("icon.svg", "w") as f:
    f.write(result['imageData'])
```

---

## Example 4: Export with Quality Control

**Task:** "이 이미지를 JPG로 고품질로 내보내줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command
import base64

result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "JPG",
    "scale": 2,
    "quality": 95
})

with open("image.jpg", "wb") as f:
    f.write(base64.b64decode(result['imageData']))
```

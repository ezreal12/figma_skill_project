# Real-World Examples

## Example 1: Create Basic Shape

**Task:** "빨간색 사각형을 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Create rectangle
rect = send_command('create_rectangle', {
    "x": 100,
    "y": 100,
    "width": 200,
    "height": 200,
    "name": "Red Box"
})

# Apply red fill
send_command('set_fill_color', {
    "nodeId": rect['nodeId'],
    "r": 1.0,
    "g": 0.0,
    "b": 0.0,
    "opacity": 1.0
})
```

---

## Example 2: Create Card Template

**Task:** "카드 레이아웃을 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Create container frame
frame = send_command('create_frame', {
    "x": 0,
    "y": 0,
    "width": 300,
    "height": 400,
    "name": "Card"
})

# Create image placeholder
image = send_command('create_rectangle', {
    "x": 20,
    "y": 20,
    "width": 260,
    "height": 200,
    "name": "Image"
})

# Create title
title = send_command('create_text', {
    "x": 20,
    "y": 240,
    "characters": "Card Title"
})

# Create description
desc = send_command('create_text', {
    "x": 20,
    "y": 280,
    "characters": "Card description goes here"
})
```

---

## Example 3: Batch Element Creation

**Task:** "여러 개의 프레임을 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

for i in range(5):
    send_command('create_frame', {
        "x": i * 220,
        "y": 0,
        "width": 200,
        "height": 300,
        "name": f"Frame {i + 1}"
    })
```

# Real-World Examples

## Example 1: Apply Color Palette

**Task:** "이 요소들에 브랜드 컬러를 적용해줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Primary brand color (blue)
send_command('set_fill_color', {
    "nodeId": "5:10",
    "r": 0.0,
    "g": 0.5,
    "b": 1.0,
    "opacity": 1.0
})

# Secondary brand color (orange)
send_command('set_fill_color', {
    "nodeId": "5:11",
    "r": 1.0,
    "g": 0.5,
    "b": 0.0,
    "opacity": 1.0
})
```

---

## Example 2: Style Button

**Task:** "버튼을 파란색 배경에 흰색 테두리 1px, 모서리 8px로 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

node_id = "5:10"

# Blue fill
send_command('set_fill_color', {
    "nodeId": node_id,
    "r": 0.0,
    "g": 0.5,
    "b": 1.0,
    "opacity": 1.0
})

# White stroke
send_command('set_stroke_color', {
    "nodeId": node_id,
    "r": 1.0,
    "g": 1.0,
    "b": 1.0,
    "strokeWeight": 1
})

# Rounded corners
send_command('set_corner_radius', {
    "nodeId": node_id,
    "radius": 8
})
```

---

## Example 3: Semi-Transparent Overlay

**Task:** "반투명 검은색 오버레이를 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

send_command('set_fill_color', {
    "nodeId": "5:10",
    "r": 0.0,
    "g": 0.0,
    "b": 0.0,
    "opacity": 0.5  # 50% transparent
})
```

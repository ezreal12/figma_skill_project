# Real-World Examples

## Example 1: Move and Resize

**Task:** "이 요소를 (100, 200)으로 옮기고 크기를 300x200으로 바꿔줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

send_command('move_node', {"nodeId": "5:10", "x": 100, "y": 200})
send_command('resize_node', {"nodeId": "5:10", "width": 300, "height": 200})
```

---

## Example 2: Complete Auto-Layout Setup

**Task:** "이 프레임을 수평 auto-layout으로 만들고 16px 간격, 24px 패딩 설정해줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

node_id = "5:10"

# Enable horizontal auto-layout
send_command('set_layout_mode', {"nodeId": node_id, "layoutMode": "HORIZONTAL"})

# Set spacing
send_command('set_item_spacing', {"nodeId": node_id, "itemSpacing": 16})

# Set padding
send_command('set_padding', {"nodeId": node_id, "padding": 24})

# Center alignment
send_command('set_axis_align', {
    "nodeId": node_id,
    "primaryAxisAlign": "CENTER",
    "counterAxisAlign": "CENTER"
})
```

---

## Example 3: Batch Delete

**Task:** "이 노드들을 모두 삭제해줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

node_ids = ["5:10", "5:11", "5:12", "5:13"]
result = send_command('delete_multiple_nodes', {"nodeIds": node_ids})
print(f"Deleted {result['deleted']} nodes")
```

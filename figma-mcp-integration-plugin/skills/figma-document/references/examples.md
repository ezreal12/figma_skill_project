# Real-World Examples

## Example 1: Document Overview

**Task:** "이 파일의 모든 페이지를 알려줄래?"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

doc_info = send_command('get_document_info', {})
for page in doc_info['pages']:
    print(f"Page: {page['name']} (ID: {page['id']})")
```

**Output:**
```
Page: Design System (ID: 1:1)
Page: Components (ID: 1:2)
Page: Wireframes (ID: 1:3)
```

---

## Example 2: Batch Node Information

**Task:** "여러 노드의 정보를 한번에 가져올래?"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

node_ids = ["5:10", "5:11", "5:12"]
result = send_command('get_nodes_info', {
    "nodeIds": node_ids
})
for node in result['nodes']:
    print(f"{node['name']}: {node['width']}x{node['height']}")
```

**Output:**
```
Button Primary: 200x50
Button Secondary: 180x45
Button Tertiary: 160x40
```

---

## Example 3: Focus on Specific Node

**Task:** "이 노드를 선택하고 화면에 표시해줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Focus on a specific node
result = send_command('set_focus', {
    "nodeId": "5:10"
})

if result['success']:
    print(f"Focused on node: {result['focusedNodeId']}")
```

**Output:**
```
Focused on node: 5:10
```

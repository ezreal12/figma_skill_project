# Real-World Examples

## Example 1: Annotate Multiple Nodes

**Task:** "여러 노드에 주석을 달아줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

annotations = [
    {"nodeId": "5:10", "text": "Needs approval"},
    {"nodeId": "5:11", "text": "Ready for dev"},
    {"nodeId": "5:12", "text": "In progress"}
]

send_command('set_multiple_annotations', {"annotations": annotations})
```

---

## Example 2: Find All Components

**Task:** "모든 컴포넌트와 인스턴스를 찾아줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

result = send_command('scan_nodes_by_types', {
    "types": ["COMPONENT", "INSTANCE"]
})

print("Components and Instances:")
for node in result['nodes']:
    print(f"  - {node['name']} ({node['type']})")
```

---

## Example 3: Create Flow Diagram

**Task:** "이 노드들을 연결하는 다이어그램을 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Set connector style
send_command('set_default_connector', {
    "strokeWeight": 2,
    "stroke": {"r": 0.0, "g": 0.0, "b": 1.0}
})

# Create connections
connections = [
    ("5:10", "5:11"),
    ("5:11", "5:12"),
    ("5:12", "5:13")
]

for start, end in connections:
    send_command('create_connections', {
        "startNodeId": start,
        "endNodeId": end
    })
```

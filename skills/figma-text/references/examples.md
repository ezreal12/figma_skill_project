# Real-World Examples

## Example 1: Scan All Text Nodes

**Task:** "이 파일의 모든 텍스트를 찾아줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

result = send_command('scan_text_nodes', {})
for node in result['textNodes']:
    print(f"{node['name']}: {node['characters']}")
```

---

## Example 2: Batch Text Update

**Task:** "여러 텍스트를 한번에 바꿔줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

updates = [
    {"nodeId": "5:10", "characters": "Updated Text 1"},
    {"nodeId": "5:11", "characters": "Updated Text 2"},
    {"nodeId": "5:12", "characters": "Updated Text 3"}
]

result = send_command('set_multiple_text_contents', {"updates": updates})
print(f"Updated {result['updated']} text nodes in {result['chunks']} chunks")
```

---

## Example 3: Large Scale Update

**Task:** "100개 이상의 텍스트를 동시에 업데이트"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Automatically chunked into groups of 50
updates = [{"nodeId": f"5:{i}", "characters": f"Text {i}"} for i in range(150)]

result = send_command('set_multiple_text_contents', {"updates": updates})
# Result: 3 chunks processed (50 + 50 + 50)
```

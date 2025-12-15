# Real-World Examples

## Example 1: List All Components

**Task:** "이 파일의 모든 컴포넌트와 스타일을 보여줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Get components
components = send_command('get_local_components', {})
print("Components:")
for comp in components['components']:
    print(f"  - {comp['name']} (ID: {comp['id']})")

# Get styles
styles = send_command('get_styles', {})
print("\nText Styles:")
for style in styles['textStyles']:
    print(f"  - {style['name']}")
```

---

## Example 2: Create and Customize Instance

**Task:** "버튼 컴포넌트로 인스턴스를 만들고 텍스트를 바꿔줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Create instance
instance = send_command('create_component_instance', {
    "componentId": "5:10",
    "x": 100,
    "y": 200
})

# Customize instance
send_command('set_instance_overrides', {
    "instanceId": instance['instanceId'],
    "overrides": {
        "text": "Submit"
    }
})
```

---

## Example 3: Batch Instance Creation

**Task:** "이 컴포넌트로 여러 인스턴스를 만들어줘"

**Solution:**
```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

component_id = "5:10"
positions = [(100, 100), (200, 100), (300, 100)]

for x, y in positions:
    send_command('create_component_instance', {
        "componentId": component_id,
        "x": x,
        "y": y
    })
```

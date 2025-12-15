---
name: figma-components
description: Work with components, instances, styles, and component overrides
---

## Purpose

Manage Figma components, styles, and component instances including retrieving available components/styles, creating instances, and managing component property overrides.

## When to Use

- Listing available components and styles in document
- Creating component instances from main components
- Reading or modifying component instance overrides
- Working with design systems and reusable components

## Supported Commands

**Core Commands:**
- `get_styles` - Get all text and color styles in document
- `get_local_components` - Get all local components (main components)
- `create_component_instance` - Create instance from component
- `get_instance_overrides` - Get overridable properties of instance
- `set_instance_overrides` - Modify component instance overrides

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# List all components
components = send_command('get_local_components', {})
print(f"Found {len(components)} components")

# Create instance
instance = send_command('create_component_instance', {
    "componentId": "5:10",
    "x": 100,
    "y": 200
})

# Get instance overrides
overrides = send_command('get_instance_overrides', {
    "instanceId": instance['instanceId']
})

# Set instance overrides
send_command('set_instance_overrides', {
    "instanceId": instance['instanceId'],
    "overrides": {"text": "Custom Text"}
})
```

## Component Override Strategy

**Common Override Types:**
- Text content overrides
- Visibility toggles
- Nested instance swaps
- Component property values

**Best Practices:**
1. Always get overrides first to see available properties
2. Preserve existing overrides when updating
3. Use batch operations for multiple instances

## Examples

**Example 1: List Components**
```
사용자: "이 파일의 모든 컴포넌트를 보여줘"

→ get_local_components 호출
→ 컴포넌트 목록 표시
```

**Example 2: Create Instance**
```
사용자: "이 컴포넌트의 인스턴스를 만들어줘"

→ create_component_instance 호출
→ 지정된 위치에 인스턴스 생성
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

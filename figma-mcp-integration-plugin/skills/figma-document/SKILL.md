---
name: figma-document
description: Read Figma document structure, selections, and detailed node information
---

## Purpose

Retrieve and explore detailed information from Figma documents including document structure, current selections, and specific node properties. Essential for understanding the design before making modifications.

## When to Use

- Understanding document hierarchy and page structure
- Getting current selection to work with selected elements
- Finding specific nodes by ID or exploring node properties
- Checking document metadata

## Supported Commands

**Core Commands:**
- `get_document_info` - Get overall document structure and metadata
- `get_selection` - Get currently selected nodes in Figma
- `read_my_design` - Get detailed info about current selection
- `get_node_info` - Get detailed info about a specific node by ID
- `get_nodes_info` - Get detailed info about multiple nodes at once
- `set_focus` - Select and focus viewport on a specific node
- `set_selections` - Select multiple nodes and focus viewport

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Get document overview
doc_info = send_command('get_document_info', {})
print(f"Pages: {[p['name'] for p in doc_info['pages']]}")

# Get current selection
selection = send_command('get_selection', {})
print(f"Selected: {selection['selectedNodeIds']}")
```

## Examples

**Example 1: Explore Document Structure**
```
사용자: "이 Figma 파일의 구조를 알려줄래?"

→ get_document_info 호출
→ 모든 페이지, 루트 노드, 컴포넌트 반환
→ 페이지 목록, 주요 요소 표시
```

**Example 2: Get Current Selection**
```
사용자: "지금 뭐가 선택되어있어?"

→ get_selection 호출
→ 선택된 노드 ID 반환
→ 선택된 요소의 이름, 타입 표시
```

**Example 3: Explore Node Details**
```
사용자: "이 노드의 상세 정보를 알려줄래?"

→ get_node_info(nodeId) 호출
→ 노드의 위치, 크기, 스타일, 자식 노드 반환
→ 구조화된 정보 표시
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running
- Plugin has joined a channel with `join_channel` command

## Error Handling

**Error: "Connection refused: localhost:3055"**
- WebSocket 서버가 실행되지 않음
- 해결: `bun socket` 명령으로 서버 시작

**Error: "Timeout: No response from Figma plugin"**
- Figma 플러그인이 실행되지 않음
- 해결: Figma에서 플러그인 실행 및 채널 참여

**Error: "Unknown command: get_document_info"**
- 명령명이 정확하지 않음
- 해결: 정확한 명령명 확인 (references/commands.md 참조)

---

### Additional Resources

See also:
- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

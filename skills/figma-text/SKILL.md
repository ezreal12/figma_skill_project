---
name: figma-text
description: Manage text content in Figma nodes with batch operations and chunking support
---

## Purpose

Efficiently scan, read, and update text content across Figma documents. Supports batch operations and large-scale text replacements with automatic chunking for handling large datasets.

## When to Use

- Scanning all text nodes in a document
- Updating text content in single or multiple nodes
- Batch text replacements (e.g., translations, content updates)
- Working with large volumes of text nodes (automatic chunking)

## Supported Commands

**Core Commands:**
- `scan_text_nodes` - Get all text nodes in the document
- `set_text_content` - Update text content of a single node
- `set_multiple_text_contents` - Update multiple text nodes at once (with chunking)

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Scan all text nodes
text_nodes = send_command('scan_text_nodes', {})
print(f"Found {len(text_nodes)} text nodes")

# Update single text
send_command('set_text_content', {
    "nodeId": "5:10",
    "characters": "New text content"
})

# Batch update (with automatic chunking)
updates = [
    {"nodeId": "5:10", "characters": "Text 1"},
    {"nodeId": "5:11", "characters": "Text 2"}
]
send_command('set_multiple_text_contents', {"updates": updates})
```

## Chunking Strategy

For large datasets (>50 nodes), `set_multiple_text_contents` automatically chunks requests:
- Chunk size: 50 updates per request
- Prevents timeout issues
- Maintains sequential processing

## Examples

**Example 1: Replace All Text**
```
사용자: "모든 'Hello'를 'Hi'로 바꿔줘"

→ scan_text_nodes로 모든 텍스트 검색
→ 'Hello' 포함된 노드 필터링
→ set_multiple_text_contents로 일괄 업데이트
```

**Example 2: Translation**
```
사용자: "이 페이지의 모든 영어를 한글로 번역해줘"

→ scan_text_nodes로 텍스트 수집
→ 번역 처리
→ set_multiple_text_contents로 일괄 적용
```

## Connection Requirements

- WebSocket server running on localhost:3055
- Figma plugin active and running

## Additional Resources

- `references/commands.md` - Detailed command specifications
- `references/examples.md` - More usage examples
- `references/schema.md` - Input/output schemas

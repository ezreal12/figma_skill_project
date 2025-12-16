# Figma MCP Integration Plugin - API Reference

> **완전한 API 레퍼런스 문서** - 39개 명령어 전체 설명

이 문서는 Figma MCP Integration Plugin의 모든 API 명령어에 대한 상세한 레퍼런스를 제공합니다. 각 명령어의 입력 파라미터, 출력 형식, 예제 코드, 에러 처리 방법을 포함합니다.

---

## 목차

1. [개요](#개요)
2. [빠른 시작](#빠른-시작)
3. [스킬별 명령어](#스킬별-명령어)
   - [figma-document (7개)](#figma-document-7개-명령어)
   - [figma-text (3개)](#figma-text-3개-명령어)
   - [figma-layout (10개)](#figma-layout-10개-명령어)
   - [figma-styling (3개)](#figma-styling-3개-명령어)
   - [figma-components (5개)](#figma-components-5개-명령어)
   - [figma-annotations (7개)](#figma-annotations-7개-명령어)
   - [figma-elements (3개)](#figma-elements-3개-명령어)
   - [figma-export (1개)](#figma-export-1개-명령어)
4. [에러 타입 레퍼런스](#에러-타입-레퍼런스)
5. [데이터 타입 및 구조](#데이터-타입-및-구조)
6. [전체 명령어 인덱스](#전체-명령어-인덱스)
7. [빠른 찾기 가이드](#빠른-찾기-가이드)

---

## 개요

Figma MCP Integration Plugin은 WebSocket 기반으로 Figma와 직접 통신하며, 8개의 독립적인 스킬을 통해 39개의 명령어를 제공합니다.

### 지원 기능

- **문서 읽기**: 전체 문서 정보, 선택된 노드, 특정 노드 정보 조회
- **텍스트 편집**: 텍스트 노드 스캔, 단일/다중 텍스트 수정
- **레이아웃 관리**: 노드 이동, 크기 조정, 삭제, 복제, Auto-layout 설정
- **스타일링**: 색상(Fill/Stroke), 모서리 둥글기 설정
- **컴포넌트**: 컴포넌트 조회, 인스턴스 생성 및 오버라이드
- **주석/어노테이션**: 주석 추가, 타입별 노드 검색, 프로토타입 연결
- **요소 생성**: 사각형, 프레임, 텍스트 노드 생성
- **내보내기**: PNG, JPG, SVG, PDF 포맷으로 이미지 내보내기

### 연결 요구사항

- **WebSocket Server**: `localhost:3055` (bun socket으로 시작)
- **Figma Plugin**: 활성화 및 채널 참여 필수
- **Python**: 3.9 이상

---

## 빠른 시작

### 기본 연결 및 명령 실행

```python
from figma_client import FigmaClient

# 클라이언트 생성
client = FigmaClient(
    server_url="localhost:3055",
    channel="default",
    timeout=30
)

# 연결 및 채널 참여
client.connect()
client.join_channel()

# 명령 실행
result = client.send_command('get_document_info')
print(result)

# 파라미터를 포함한 명령 실행
result = client.send_command('get_node_info', {
    'nodeId': '5:10'
})
print(result)

# 연결 종료
client.disconnect()
```

### 헬퍼 함수 사용 (권장)

```python
from figma_client import send_command

# 자동 연결/종료
result = send_command('get_document_info')

# 파라미터 포함
result = send_command('set_text_content', {
    'nodeId': '5:10',
    'characters': 'New Text'
})
```

---

## 스킬별 명령어

### figma-document (7개 명령어)

문서 정보 조회, 노드 선택, 포커스 관련 기능

#### 1. get_document_info

전체 문서의 정보를 가져옵니다 (페이지, 루트 노드, 메타데이터).

**입력 파라미터**

없음

**출력 형식**

```json
{
  "id": "0:0",
  "name": "My Design File",
  "pages": [
    {
      "id": "1:1",
      "name": "Page 1",
      "type": "PAGE"
    }
  ],
  "root": {
    "id": "0:0",
    "type": "DOCUMENT",
    "children": [...]
  }
}
```

**예제 코드**

```python
from figma_client import send_command

# 문서 정보 가져오기
doc_info = send_command('get_document_info')
print(f"Document: {doc_info['name']}")
print(f"Pages: {len(doc_info['pages'])}")
```

**에러 처리**

- `FigmaConnectionError`: WebSocket 서버 미실행 또는 연결 실패
- `CommandTimeoutError`: Figma 플러그인 응답 없음 (30초 타임아웃)

**주의사항**

- 대용량 문서의 경우 응답 시간이 길어질 수 있습니다
- 전체 노드 트리가 반환되므로 메모리 사용량에 주의하세요

---

#### 2. get_selection

현재 선택된 노드의 정보를 가져옵니다.

**입력 파라미터**

없음

**출력 형식**

```json
{
  "selectedNodeIds": ["5:10", "5:11"],
  "nodes": [
    {
      "id": "5:10",
      "name": "Button",
      "type": "COMPONENT",
      "x": 100,
      "y": 200,
      "width": 120,
      "height": 40
    }
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 선택된 노드 가져오기
selection = send_command('get_selection')

if selection['selectedNodeIds']:
    for node in selection['nodes']:
        print(f"{node['name']} ({node['type']}) at ({node['x']}, {node['y']})")
else:
    print("No nodes selected")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 아무것도 선택하지 않으면 빈 배열 반환
- 선택 순서는 보장되지 않습니다

---

#### 3. read_my_design

선택된 노드의 상세 디자인 정보를 가져옵니다 (스타일 포함).

**입력 파라미터**

없음

**출력 형식**

```json
{
  "selectedNodeIds": ["5:10"],
  "nodes": [
    {
      "id": "5:10",
      "name": "Button",
      "type": "COMPONENT",
      "fills": [...],
      "strokes": [...],
      "effects": [...]
    }
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 디자인 정보 읽기
design = send_command('read_my_design')

for node in design['nodes']:
    print(f"Node: {node['name']}")
    if 'fills' in node:
        print(f"Fills: {node['fills']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- `get_selection`보다 더 상세한 정보를 반환합니다
- 스타일 정보가 필요한 경우 이 명령을 사용하세요

---

#### 4. get_node_info

특정 노드의 상세 정보를 가져옵니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 조회할 노드의 ID (예: "5:10") |

**출력 형식**

```json
{
  "id": "5:10",
  "name": "Button",
  "type": "COMPONENT",
  "x": 100,
  "y": 200,
  "width": 200,
  "height": 50,
  "children": [...],
  "fills": [...],
  "strokes": [...]
}
```

**예제 코드**

```python
from figma_client import send_command

# 특정 노드 정보 가져오기
node_info = send_command('get_node_info', {
    'nodeId': '5:10'
})

print(f"Name: {node_info['name']}")
print(f"Type: {node_info['type']}")
print(f"Position: ({node_info['x']}, {node_info['y']})")
print(f"Size: {node_info['width']} x {node_info['height']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 존재하지 않는 nodeId
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 유효한 nodeId를 제공해야 합니다
- 노드가 삭제된 경우 에러가 발생합니다

---

#### 5. get_nodes_info

여러 노드의 정보를 한 번에 가져옵니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeIds | array[string] | Yes | 조회할 노드 ID 배열 |

**출력 형식**

```json
{
  "nodes": [
    {
      "id": "5:10",
      "name": "Button 1",
      "type": "COMPONENT",
      "x": 100,
      "y": 200
    },
    {
      "id": "5:11",
      "name": "Button 2",
      "type": "COMPONENT",
      "x": 150,
      "y": 250
    }
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 여러 노드 정보 가져오기
nodes_info = send_command('get_nodes_info', {
    'nodeIds': ['5:10', '5:11', '5:12']
})

for node in nodes_info['nodes']:
    print(f"{node['name']}: {node['type']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 잘못된 nodeIds
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 대량의 노드를 조회할 경우 응답 시간이 길어질 수 있습니다
- 존재하지 않는 노드는 결과에서 제외됩니다

---

#### 6. set_focus

특정 노드를 선택하고 뷰포트를 해당 노드로 이동합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 포커스할 노드의 ID |

**출력 형식**

```json
{
  "success": true,
  "focusedNodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 특정 노드에 포커스
result = send_command('set_focus', {
    'nodeId': '5:10'
})

if result['success']:
    print(f"Focused on node: {result['focusedNodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 존재하지 않는 nodeId
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 뷰포트가 자동으로 해당 노드로 이동합니다
- 단일 노드만 선택됩니다

---

#### 7. set_selections

여러 노드를 선택하고 뷰포트를 이동합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeIds | array[string] | Yes | 선택할 노드 ID 배열 |

**출력 형식**

```json
{
  "success": true,
  "selectedNodeIds": ["5:10", "5:11", "5:12"]
}
```

**예제 코드**

```python
from figma_client import send_command

# 여러 노드 선택
result = send_command('set_selections', {
    'nodeIds': ['5:10', '5:11', '5:12']
})

if result['success']:
    print(f"Selected {len(result['selectedNodeIds'])} nodes")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 잘못된 nodeIds
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 뷰포트는 첫 번째 노드로 이동합니다
- 잠긴 레이어는 선택할 수 없습니다

---

### figma-text (3개 명령어)

텍스트 노드 스캔 및 수정 기능

#### 1. scan_text_nodes

문서 내 모든 텍스트 노드를 스캔하여 목록을 반환합니다.

**입력 파라미터**

없음

**출력 형식**

```json
{
  "textNodes": [
    {
      "id": "5:10",
      "name": "Title",
      "characters": "Hello World",
      "type": "TEXT"
    },
    {
      "id": "5:11",
      "name": "Body Text",
      "characters": "Lorem ipsum dolor sit amet",
      "type": "TEXT"
    }
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 모든 텍스트 노드 스캔
text_nodes = send_command('scan_text_nodes')

print(f"Found {len(text_nodes['textNodes'])} text nodes:")
for node in text_nodes['textNodes']:
    print(f"- {node['name']}: '{node['characters']}'")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃 (대용량 문서)

**주의사항**

- 숨겨진 텍스트 노드도 포함됩니다
- 대용량 문서에서는 시간이 걸릴 수 있습니다

---

#### 2. set_text_content

단일 텍스트 노드의 내용을 수정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 텍스트 노드 ID |
| characters | string | Yes | 새로운 텍스트 내용 |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 텍스트 수정
result = send_command('set_text_content', {
    'nodeId': '5:10',
    'characters': 'Updated Text Content'
})

if result['success']:
    print(f"Text updated for node {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 텍스트 노드가 아닌 경우
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 텍스트 노드가 아닌 경우 에러 발생
- 폰트가 로드되지 않은 경우 실패할 수 있습니다

---

#### 3. set_multiple_text_contents

여러 텍스트 노드를 한 번에 수정합니다 (자동 청킹).

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| updates | array[object] | Yes | 업데이트할 텍스트 노드 배열 |

각 업데이트 객체:
- `nodeId` (string): 텍스트 노드 ID
- `characters` (string): 새로운 텍스트

**출력 형식**

```json
{
  "success": true,
  "updated": 150,
  "chunks": 3
}
```

**예제 코드**

```python
from figma_client import send_command

# 여러 텍스트 수정
updates = [
    {'nodeId': '5:10', 'characters': 'Text 1'},
    {'nodeId': '5:11', 'characters': 'Text 2'},
    {'nodeId': '5:12', 'characters': 'Text 3'}
]

result = send_command('set_multiple_text_contents', {
    'updates': updates
})

print(f"Updated {result['updated']} text nodes in {result['chunks']} chunks")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 일부 노드 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- **자동 청킹**: 50개씩 자동으로 나누어 처리
- 150개 업데이트 = 3개 청크로 순차 처리
- 대량 업데이트에 최적화되어 있습니다

---

### figma-layout (10개 명령어)

노드 위치, 크기, Auto-layout 관련 기능

#### 1. move_node

노드의 위치를 변경합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 이동할 노드 ID |
| x | number | Yes | 새로운 X 좌표 |
| y | number | Yes | 새로운 Y 좌표 |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 노드 이동
result = send_command('move_node', {
    'nodeId': '5:10',
    'x': 100,
    'y': 200
})

if result['success']:
    print(f"Moved node {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 이동 불가능한 노드 (잠김)
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Auto-layout 내부 노드는 이동할 수 없습니다
- 페이지는 이동할 수 없습니다

---

#### 2. resize_node

노드의 크기를 변경합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 크기를 변경할 노드 ID |
| width | number | Yes | 새로운 너비 |
| height | number | Yes | 새로운 높이 |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 노드 크기 변경
result = send_command('resize_node', {
    'nodeId': '5:10',
    'width': 300,
    'height': 150
})

if result['success']:
    print(f"Resized node {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 크기 조정 불가능한 노드
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 최소 크기는 0.01입니다
- 텍스트 노드는 자동 크기 조정됩니다

---

#### 3. delete_node

단일 노드를 삭제합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 삭제할 노드 ID |

**출력 형식**

```json
{
  "success": true,
  "deletedNodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 노드 삭제
result = send_command('delete_node', {
    'nodeId': '5:10'
})

if result['success']:
    print(f"Deleted node {result['deletedNodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 삭제 불가능한 노드 (페이지)
- `CommandTimeoutError`: 타임아웃

**주의사항**

- **실행 취소 불가능** - 영구 삭제됩니다
- 페이지는 삭제할 수 없습니다

---

#### 4. delete_multiple_nodes

여러 노드를 한 번에 삭제합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeIds | array[string] | Yes | 삭제할 노드 ID 배열 |

**출력 형식**

```json
{
  "success": true,
  "deleted": 3
}
```

**예제 코드**

```python
from figma_client import send_command

# 여러 노드 삭제
result = send_command('delete_multiple_nodes', {
    'nodeIds': ['5:10', '5:11', '5:12']
})

print(f"Deleted {result['deleted']} nodes")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 일부 노드 삭제 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- **실행 취소 불가능** - 영구 삭제됩니다
- 일부 노드만 삭제될 수 있습니다

---

#### 5. clone_node

노드를 복제합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 복제할 노드 ID |

**출력 형식**

```json
{
  "success": true,
  "clonedNodeId": "5:20"
}
```

**예제 코드**

```python
from figma_client import send_command

# 노드 복제
result = send_command('clone_node', {
    'nodeId': '5:10'
})

if result['success']:
    print(f"Cloned node created: {result['clonedNodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 복제 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 복제된 노드는 원본 옆에 생성됩니다
- 모든 자식 노드도 함께 복제됩니다

---

#### 6. set_layout_mode

Auto-layout 모드를 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| layoutMode | string | Yes | 레이아웃 모드 |

**레이아웃 모드 옵션**
- `"HORIZONTAL"` - 가로 Auto-layout
- `"VERTICAL"` - 세로 Auto-layout
- `"NONE"` - Auto-layout 비활성화

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 가로 Auto-layout 설정
result = send_command('set_layout_mode', {
    'nodeId': '5:10',
    'layoutMode': 'HORIZONTAL'
})

if result['success']:
    print(f"Layout mode set for {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Auto-layout 지원하지 않는 노드
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Frame, Component만 Auto-layout 가능
- 기존 Auto-layout 설정은 덮어씌워집니다

---

#### 7. set_padding

Auto-layout 패딩을 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| padding | number | Yes | 패딩 값 (픽셀) |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 패딩 설정
result = send_command('set_padding', {
    'nodeId': '5:10',
    'padding': 24
})

if result['success']:
    print(f"Padding set to 24px")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Auto-layout 노드가 아님
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Auto-layout이 활성화된 노드만 가능
- 모든 방향(상하좌우)에 동일한 패딩 적용

---

#### 8. set_axis_align

Auto-layout 축 정렬을 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| primaryAxisAlign | string | Yes | 주 축 정렬 |
| counterAxisAlign | string | Yes | 교차 축 정렬 |

**정렬 옵션**
- `"MIN"` - 시작 정렬
- `"CENTER"` - 가운데 정렬
- `"MAX"` - 끝 정렬
- `"SPACE_BETWEEN"` - 공간 균등 분배 (주 축만)
- `"SPACE_AROUND"` - 양쪽 공간 포함 균등 분배 (주 축만)

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 가운데 정렬 설정
result = send_command('set_axis_align', {
    'nodeId': '5:10',
    'primaryAxisAlign': 'CENTER',
    'counterAxisAlign': 'CENTER'
})

if result['success']:
    print("Alignment set to center")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Auto-layout 노드가 아님
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Auto-layout이 활성화된 노드만 가능
- HORIZONTAL 모드: 주 축은 가로, 교차 축은 세로
- VERTICAL 모드: 주 축은 세로, 교차 축은 가로

---

#### 9. set_layout_sizing

Auto-layout 크기 조정 모드를 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| primaryAxisSizing | string | Yes | 주 축 크기 모드 |
| counterAxisSizing | string | Yes | 교차 축 크기 모드 |

**크기 모드 옵션**
- `"FIXED"` - 고정 크기
- `"AUTO"` - 내용에 맞춤 (Hug)
- `"FILL"` - 컨테이너 채우기

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 크기 모드 설정
result = send_command('set_layout_sizing', {
    'nodeId': '5:10',
    'primaryAxisSizing': 'FIXED',
    'counterAxisSizing': 'AUTO'
})

if result['success']:
    print("Sizing mode configured")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Auto-layout 노드가 아님
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Auto-layout이 활성화된 노드만 가능
- FILL은 부모가 Auto-layout인 경우만 동작

---

#### 10. set_item_spacing

Auto-layout 아이템 간격을 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| itemSpacing | number | Yes | 아이템 간격 (픽셀) |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 아이템 간격 설정
result = send_command('set_item_spacing', {
    'nodeId': '5:10',
    'itemSpacing': 16
})

if result['success']:
    print("Item spacing set to 16px")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Auto-layout 노드가 아님
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Auto-layout이 활성화된 노드만 가능
- 음수 값은 허용되지 않습니다

---

### figma-styling (3개 명령어)

색상 및 스타일 관련 기능

#### 1. set_fill_color

노드의 Fill 색상을 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| r | number | Yes | Red (0.0 ~ 1.0) |
| g | number | Yes | Green (0.0 ~ 1.0) |
| b | number | Yes | Blue (0.0 ~ 1.0) |
| opacity | number | No | 투명도 (0.0 ~ 1.0), 기본값: 1.0 |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 빨간색 Fill 설정 (RGB: 255, 0, 0)
result = send_command('set_fill_color', {
    'nodeId': '5:10',
    'r': 1.0,
    'g': 0.0,
    'b': 0.0,
    'opacity': 1.0
})

# 반투명 파란색 (RGB: 0, 128, 255, 50% opacity)
result = send_command('set_fill_color', {
    'nodeId': '5:11',
    'r': 0.0,
    'g': 0.5,
    'b': 1.0,
    'opacity': 0.5
})
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Fill을 지원하지 않는 노드
- `CommandTimeoutError`: 타임아웃

**주의사항**

- **중요**: RGB 값은 0-255가 아닌 0.0-1.0 범위
- 255 기준 값을 255로 나누어 사용 (예: 128 → 0.5)
- 기존 Fill은 모두 제거되고 단색으로 대체됩니다

---

#### 2. set_stroke_color

노드의 Stroke 색상과 굵기를 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| r | number | Yes | Red (0.0 ~ 1.0) |
| g | number | Yes | Green (0.0 ~ 1.0) |
| b | number | Yes | Blue (0.0 ~ 1.0) |
| strokeWeight | number | No | 선 굵기 (픽셀), 기본값: 1 |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 검은색 2px Stroke
result = send_command('set_stroke_color', {
    'nodeId': '5:10',
    'r': 0.0,
    'g': 0.0,
    'b': 0.0,
    'strokeWeight': 2
})

# 회색 1px Stroke (RGB: 128, 128, 128)
result = send_command('set_stroke_color', {
    'nodeId': '5:11',
    'r': 0.5,
    'g': 0.5,
    'b': 0.5,
    'strokeWeight': 1
})
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Stroke를 지원하지 않는 노드
- `CommandTimeoutError`: 타임아웃

**주의사항**

- RGB 값은 0.0-1.0 범위
- 기존 Stroke는 모두 제거되고 단색으로 대체됩니다

---

#### 3. set_corner_radius

노드의 모서리 둥글기를 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| radius | number | Yes | 모서리 반경 (픽셀) |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 8px 모서리 둥글기
result = send_command('set_corner_radius', {
    'nodeId': '5:10',
    'radius': 8
})

# 완전히 둥근 모서리 (큰 값)
result = send_command('set_corner_radius', {
    'nodeId': '5:11',
    'radius': 999
})
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: Corner radius를 지원하지 않는 노드
- `CommandTimeoutError`: 타임아웃

**주의사항**

- Rectangle, Frame 등만 지원
- 모든 모서리에 동일한 반경 적용
- 큰 값을 사용하면 완전히 둥근 모양이 됩니다

---

### figma-components (5개 명령어)

컴포넌트 및 스타일 관련 기능

#### 1. get_styles

문서의 모든 텍스트 및 색상 스타일을 가져옵니다.

**입력 파라미터**

없음

**출력 형식**

```json
{
  "textStyles": [
    {"id": "1:1", "name": "Heading 1", "type": "TEXT"}
  ],
  "colorStyles": [
    {"id": "2:1", "name": "Primary", "type": "FILL"}
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 모든 스타일 가져오기
styles = send_command('get_styles')

print("Text Styles:")
for style in styles['textStyles']:
    print(f"- {style['name']}")

print("\nColor Styles:")
for style in styles['colorStyles']:
    print(f"- {style['name']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 로컬 스타일만 반환됩니다
- 팀 라이브러리 스타일은 포함되지 않습니다

---

#### 2. get_local_components

문서의 모든 로컬 컴포넌트를 가져옵니다.

**입력 파라미터**

없음

**출력 형식**

```json
{
  "components": [
    {"id": "5:10", "name": "Button/Primary", "type": "COMPONENT"},
    {"id": "5:11", "name": "Button/Secondary", "type": "COMPONENT"}
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 모든 컴포넌트 가져오기
components = send_command('get_local_components')

print(f"Found {len(components['components'])} components:")
for comp in components['components']:
    print(f"- {comp['name']} (ID: {comp['id']})")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 메인 컴포넌트만 반환됩니다 (인스턴스 제외)
- 팀 라이브러리 컴포넌트는 포함되지 않습니다

---

#### 3. create_component_instance

컴포넌트로부터 인스턴스를 생성합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| componentId | string | Yes | 컴포넌트 ID |
| x | number | Yes | X 좌표 |
| y | number | Yes | Y 좌표 |

**출력 형식**

```json
{
  "success": true,
  "instanceId": "5:20"
}
```

**예제 코드**

```python
from figma_client import send_command

# 컴포넌트 인스턴스 생성
result = send_command('create_component_instance', {
    'componentId': '5:10',
    'x': 100,
    'y': 200
})

if result['success']:
    print(f"Created instance: {result['instanceId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 존재하지 않는 componentId
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 현재 페이지에 생성됩니다
- 컴포넌트가 삭제된 경우 에러 발생

---

#### 4. get_instance_overrides

컴포넌트 인스턴스의 오버라이드 가능한 속성을 가져옵니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| instanceId | string | Yes | 인스턴스 ID |

**출력 형식**

```json
{
  "overrides": {
    "text": "Button Text",
    "visible": true,
    "iconName": "arrow-right"
  }
}
```

**예제 코드**

```python
from figma_client import send_command

# 인스턴스 오버라이드 가져오기
overrides = send_command('get_instance_overrides', {
    'instanceId': '5:20'
})

print("Available overrides:")
for key, value in overrides['overrides'].items():
    print(f"- {key}: {value}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 인스턴스가 아닌 노드
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 컴포넌트 인스턴스만 가능
- 오버라이드 가능 속성은 컴포넌트 설정에 따라 다릅니다

---

#### 5. set_instance_overrides

컴포넌트 인스턴스의 오버라이드를 수정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| instanceId | string | Yes | 인스턴스 ID |
| overrides | object | Yes | 수정할 오버라이드 (키-값 쌍) |

**출력 형식**

```json
{
  "success": true,
  "instanceId": "5:20"
}
```

**예제 코드**

```python
from figma_client import send_command

# 인스턴스 오버라이드 수정
result = send_command('set_instance_overrides', {
    'instanceId': '5:20',
    'overrides': {
        'text': 'Custom Button Text',
        'visible': True
    }
})

if result['success']:
    print("Overrides updated successfully")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 오버라이드 불가능한 속성
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 컴포넌트 인스턴스만 가능
- 오버라이드 불가능한 속성 수정 시 에러

---

### figma-annotations (7개 명령어)

주석, 검색, 프로토타입 연결 기능

#### 1. get_annotations

노드의 주석을 가져옵니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |

**출력 형식**

```json
{
  "annotations": [
    {"text": "Review needed", "author": "User"}
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 주석 가져오기
annotations = send_command('get_annotations', {
    'nodeId': '5:10'
})

for ann in annotations['annotations']:
    print(f"{ann['author']}: {ann['text']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 존재하지 않는 nodeId
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 주석이 없으면 빈 배열 반환

---

#### 2. set_annotation

단일 노드에 주석을 추가합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |
| text | string | Yes | 주석 내용 |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10"
}
```

**예제 코드**

```python
from figma_client import send_command

# 주석 추가
result = send_command('set_annotation', {
    'nodeId': '5:10',
    'text': 'This needs review before launch'
})

if result['success']:
    print("Annotation added")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 주석 추가 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 기존 주석에 추가됩니다 (덮어쓰지 않음)

---

#### 3. set_multiple_annotations

여러 노드에 주석을 한 번에 추가합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| annotations | array[object] | Yes | 주석 배열 |

각 주석 객체:
- `nodeId` (string): 노드 ID
- `text` (string): 주석 내용

**출력 형식**

```json
{
  "success": true,
  "annotated": 2
}
```

**예제 코드**

```python
from figma_client import send_command

# 여러 주석 추가
annotations = [
    {'nodeId': '5:10', 'text': 'Review 1'},
    {'nodeId': '5:11', 'text': 'Review 2'}
]

result = send_command('set_multiple_annotations', {
    'annotations': annotations
})

print(f"Added {result['annotated']} annotations")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 일부 주석 추가 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 일부만 성공할 수 있습니다

---

#### 4. scan_nodes_by_types

특정 타입의 모든 노드를 찾습니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| types | array[string] | Yes | 노드 타입 배열 |

**노드 타입 예시**
- `"FRAME"`, `"TEXT"`, `"RECTANGLE"`, `"COMPONENT"`, `"INSTANCE"`, 등

**출력 형식**

```json
{
  "nodes": [
    {"id": "5:10", "name": "Frame 1", "type": "FRAME"},
    {"id": "5:11", "name": "Text 1", "type": "TEXT"}
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# Frame과 Text 노드 찾기
nodes = send_command('scan_nodes_by_types', {
    'types': ['FRAME', 'TEXT']
})

print(f"Found {len(nodes['nodes'])} nodes:")
for node in nodes['nodes']:
    print(f"- {node['name']} ({node['type']})")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃 (대용량 문서)

**주의사항**

- 대용량 문서에서는 시간이 걸릴 수 있습니다
- 숨겨진 노드도 포함됩니다

---

#### 5. get_reactions

노드의 프로토타입 반응을 가져옵니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 노드 ID |

**출력 형식**

```json
{
  "reactions": [
    {"action": "NAVIGATE", "trigger": "ON_CLICK"}
  ]
}
```

**예제 코드**

```python
from figma_client import send_command

# 프로토타입 반응 가져오기
reactions = send_command('get_reactions', {
    'nodeId': '5:10'
})

for reaction in reactions['reactions']:
    print(f"{reaction['trigger']} -> {reaction['action']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 존재하지 않는 nodeId
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 프로토타입 반응이 없으면 빈 배열 반환

---

#### 6. set_default_connector

기본 커넥터 속성을 설정합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| strokeWeight | number | Yes | 선 굵기 |
| stroke | object | Yes | 색상 (r, g, b) |

**출력 형식**

```json
{
  "success": true
}
```

**예제 코드**

```python
from figma_client import send_command

# 기본 커넥터 설정 (2px 검은색)
result = send_command('set_default_connector', {
    'strokeWeight': 2,
    'stroke': {'r': 0.0, 'g': 0.0, 'b': 0.0}
})

if result['success']:
    print("Default connector configured")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 이후 생성되는 모든 커넥터에 적용됩니다

---

#### 7. create_connections

두 노드 사이에 커넥터 라인을 생성합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| startNodeId | string | Yes | 시작 노드 ID |
| endNodeId | string | Yes | 끝 노드 ID |

**출력 형식**

```json
{
  "success": true,
  "connectorId": "5:20"
}
```

**예제 코드**

```python
from figma_client import send_command

# 커넥터 생성
result = send_command('create_connections', {
    'startNodeId': '5:10',
    'endNodeId': '5:11'
})

if result['success']:
    print(f"Connector created: {result['connectorId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 존재하지 않는 nodeId
- `CommandTimeoutError`: 타임아웃

**주의사항**

- FigJam 또는 Figjam 파일에서만 동작합니다
- 일반 Figma 디자인 파일에서는 사용할 수 없습니다

---

### figma-elements (3개 명령어)

기본 도형 및 요소 생성 기능

#### 1. create_rectangle

새로운 사각형을 생성합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| x | number | Yes | X 좌표 |
| y | number | Yes | Y 좌표 |
| width | number | Yes | 너비 |
| height | number | Yes | 높이 |
| name | string | No | 이름 (기본값: "Rectangle") |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:20"
}
```

**예제 코드**

```python
from figma_client import send_command

# 사각형 생성
result = send_command('create_rectangle', {
    'x': 100,
    'y': 200,
    'width': 300,
    'height': 150,
    'name': 'My Rectangle'
})

if result['success']:
    print(f"Rectangle created: {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 생성 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 현재 페이지에 생성됩니다
- 기본 회색 Fill로 생성됩니다

---

#### 2. create_frame

새로운 프레임을 생성합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| x | number | Yes | X 좌표 |
| y | number | Yes | Y 좌표 |
| width | number | Yes | 너비 |
| height | number | Yes | 높이 |
| name | string | No | 이름 (기본값: "Frame") |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:21"
}
```

**예제 코드**

```python
from figma_client import send_command

# 프레임 생성
result = send_command('create_frame', {
    'x': 0,
    'y': 0,
    'width': 800,
    'height': 600,
    'name': 'Container'
})

if result['success']:
    print(f"Frame created: {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 생성 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 현재 페이지에 생성됩니다
- 기본적으로 Fill이 없습니다 (투명)

---

#### 3. create_text

새로운 텍스트 노드를 생성합니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| x | number | Yes | X 좌표 |
| y | number | Yes | Y 좌표 |
| characters | string | Yes | 텍스트 내용 |
| name | string | No | 이름 (기본값: 텍스트 내용) |

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:22"
}
```

**예제 코드**

```python
from figma_client import send_command

# 텍스트 생성
result = send_command('create_text', {
    'x': 100,
    'y': 100,
    'characters': 'Hello World',
    'name': 'Title'
})

if result['success']:
    print(f"Text created: {result['nodeId']}")
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 생성 실패
- `CommandTimeoutError`: 타임아웃

**주의사항**

- 현재 페이지에 생성됩니다
- 기본 폰트로 생성됩니다

---

### figma-export (1개 명령어)

이미지 내보내기 기능

#### 1. export_node_as_image

노드를 이미지 파일로 내보냅니다.

**입력 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|---------|------|------|------|
| nodeId | string | Yes | 내보낼 노드 ID |
| format | string | Yes | 이미지 포맷 |
| scale | number | No | 배율 (PNG/JPG만, 기본값: 1) |
| quality | number | No | 품질 (JPG만, 0-100, 기본값: 90) |

**포맷 옵션**
- `"PNG"` - PNG (무손실, 투명도 지원)
- `"JPG"` - JPEG (손실, 투명도 미지원)
- `"SVG"` - SVG (벡터)
- `"PDF"` - PDF (벡터)

**배율 옵션 (PNG/JPG만)**
- `1` - 1배 (기본)
- `2` - 2배 (레티나)
- `3` - 3배 (고해상도)

**출력 형식**

```json
{
  "success": true,
  "nodeId": "5:10",
  "imageData": "base64_encoded_image_data...",
  "format": "PNG"
}
```

**예제 코드**

```python
from figma_client import send_command
import base64

# PNG 내보내기 (2x)
result = send_command('export_node_as_image', {
    'nodeId': '5:10',
    'format': 'PNG',
    'scale': 2
})

if result['success']:
    # Base64 디코딩 및 파일 저장
    image_data = base64.b64decode(result['imageData'])
    with open('output.png', 'wb') as f:
        f.write(image_data)
    print("Image saved as output.png")

# JPG 내보내기 (품질 80)
result = send_command('export_node_as_image', {
    'nodeId': '5:11',
    'format': 'JPG',
    'scale': 1,
    'quality': 80
})

# SVG 내보내기 (벡터)
result = send_command('export_node_as_image', {
    'nodeId': '5:12',
    'format': 'SVG'
})
```

**에러 처리**

- `FigmaConnectionError`: 연결 실패
- `CommandExecutionError`: 내보내기 실패 (잘못된 포맷)
- `CommandTimeoutError`: 타임아웃 (대용량 노드)

**주의사항**

- **Base64 인코딩**: 이미지 데이터는 Base64로 인코딩되어 반환
- **SVG/PDF**: scale 파라미터는 무시됩니다 (벡터 포맷)
- **대용량 노드**: 복잡한 노드는 내보내기 시간이 오래 걸릴 수 있습니다
- **품질 파라미터**: JPG에만 적용됩니다

---

## 에러 타입 레퍼런스

모든 에러는 `FigmaClientError`를 상속합니다.

### 1. FigmaClientError

**설명**: 기본 에러 클래스 (모든 Figma 클라이언트 에러의 부모)

**발생 시점**: 일반적인 클라이언트 에러

**처리 방법**
```python
from figma_client import send_command
from errors import FigmaClientError

try:
    result = send_command('get_document_info')
except FigmaClientError as e:
    print(f"Figma error occurred: {e}")
```

---

### 2. FigmaConnectionError

**설명**: WebSocket 연결 실패

**발생 시점**
- WebSocket 서버가 실행되지 않음 (`localhost:3055`)
- 네트워크 연결 문제
- 서버가 응답하지 않음

**해결 방법**
1. WebSocket 서버 시작: `bun socket`
2. 포트 3055가 사용 가능한지 확인
3. 방화벽 설정 확인

**처리 방법**
```python
from errors import ConnectionError as FigmaConnectionError

try:
    client.connect()
except FigmaConnectionError as e:
    print(f"Connection failed: {e}")
    print("Please start WebSocket server: bun socket")
```

---

### 3. FigmaChannelJoinError

**설명**: 채널 참여 실패

**발생 시점**
- 채널이 존재하지 않음
- 채널 이름이 잘못됨
- 서버가 채널 참여를 거부

**해결 방법**
1. 채널 이름 확인 (기본값: "default")
2. Figma 플러그인에서 동일한 채널 사용 확인

**처리 방법**
```python
from errors import ChannelJoinError

try:
    client.join_channel()
except ChannelJoinError as e:
    print(f"Failed to join channel: {e}")
    print("Check channel name in Figma plugin")
```

---

### 4. FigmaCommandExecutionError

**설명**: 명령 실행 실패

**발생 시점**
- 존재하지 않는 nodeId
- 잘못된 파라미터
- 권한 부족 (잠긴 레이어)
- 명령 자체가 실패

**해결 방법**
1. nodeId 유효성 확인
2. 파라미터 타입 및 값 확인
3. 레이어 잠금 상태 확인

**처리 방법**
```python
from errors import CommandExecutionError

try:
    result = send_command('get_node_info', {'nodeId': 'invalid-id'})
except CommandExecutionError as e:
    print(f"Command execution failed: {e}")
    print("Check nodeId and parameters")
```

---

### 5. FigmaCommandTimeoutError

**설명**: 명령 실행 타임아웃

**발생 시점**
- Figma 플러그인이 응답하지 않음
- Figma 플러그인이 실행되지 않음
- 대용량 데이터 처리 중 타임아웃 (기본: 30초)

**해결 방법**
1. Figma에서 플러그인 실행 확인
2. 플러그인이 채널에 참여했는지 확인
3. 타임아웃 값 증가 (대용량 데이터)

**처리 방법**
```python
from errors import CommandTimeoutError

try:
    # 타임아웃 60초로 증가
    client = FigmaClient(timeout=60)
    result = send_command('get_document_info')
except CommandTimeoutError as e:
    print(f"Command timed out: {e}")
    print("Check if Figma plugin is running and joined channel")
```

---

### 전체 에러 처리 예제

```python
from figma_client import send_command
from errors import (
    FigmaClientError,
    ConnectionError as FigmaConnectionError,
    ChannelJoinError,
    CommandExecutionError,
    CommandTimeoutError
)

def safe_command(command, params=None):
    """안전한 명령 실행 with 전체 에러 처리"""
    try:
        result = send_command(command, params)
        return result
    except FigmaConnectionError as e:
        print(f"❌ Connection Error: {e}")
        print("→ Solution: Start WebSocket server with 'bun socket'")
        return None
    except ChannelJoinError as e:
        print(f"❌ Channel Join Error: {e}")
        print("→ Solution: Check channel name matches Figma plugin")
        return None
    except CommandTimeoutError as e:
        print(f"❌ Timeout Error: {e}")
        print("→ Solution: Check Figma plugin is running")
        return None
    except CommandExecutionError as e:
        print(f"❌ Execution Error: {e}")
        print("→ Solution: Check nodeId and parameters")
        return None
    except FigmaClientError as e:
        print(f"❌ Unknown Figma Error: {e}")
        return None

# 사용 예시
result = safe_command('get_document_info')
if result:
    print(f"Document: {result['name']}")
```

---

## 데이터 타입 및 구조

### Node 객체

모든 Figma 노드의 기본 구조입니다.

```json
{
  "id": "5:10",
  "name": "Button",
  "type": "COMPONENT",
  "x": 100,
  "y": 200,
  "width": 200,
  "height": 50,
  "visible": true,
  "locked": false,
  "children": [...],
  "fills": [...],
  "strokes": [...],
  "effects": [...]
}
```

**필드 설명**

| 필드 | 타입 | 설명 |
|-----|------|------|
| id | string | 고유 노드 ID (예: "5:10") |
| name | string | 노드 이름 |
| type | string | 노드 타입 (FRAME, TEXT, COMPONENT, 등) |
| x | number | X 좌표 |
| y | number | Y 좌표 |
| width | number | 너비 |
| height | number | 높이 |
| visible | boolean | 표시 여부 |
| locked | boolean | 잠금 여부 |
| children | array | 자식 노드 배열 (컨테이너 노드만) |
| fills | array | Fill 배열 |
| strokes | array | Stroke 배열 |
| effects | array | Effect 배열 (그림자, 블러 등) |

---

### Color 객체

색상 정보를 나타냅니다.

```json
{
  "r": 1.0,
  "g": 0.5,
  "b": 0.0,
  "a": 1.0
}
```

**필드 설명**

| 필드 | 타입 | 범위 | 설명 |
|-----|------|------|------|
| r | number | 0.0 ~ 1.0 | Red (빨강) |
| g | number | 0.0 ~ 1.0 | Green (초록) |
| b | number | 0.0 ~ 1.0 | Blue (파랑) |
| a | number | 0.0 ~ 1.0 | Alpha (투명도) |

**변환 예시**

```python
# RGB 255 → Figma 색상 변환
def rgb_to_figma(r, g, b, a=255):
    """RGB 255 기준을 Figma 0.0-1.0으로 변환"""
    return {
        'r': r / 255.0,
        'g': g / 255.0,
        'b': b / 255.0,
        'a': a / 255.0
    }

# 사용 예시
red_color = rgb_to_figma(255, 0, 0)  # 빨간색
# {'r': 1.0, 'g': 0.0, 'b': 0.0, 'a': 1.0}

# Figma → RGB 255 변환
def figma_to_rgb(color):
    """Figma 색상을 RGB 255로 변환"""
    return {
        'r': int(color['r'] * 255),
        'g': int(color['g'] * 255),
        'b': int(color['b'] * 255),
        'a': int(color.get('a', 1.0) * 255)
    }
```

---

### Vector 객체

2D 벡터 (위치, 크기 등).

```json
{
  "x": 100,
  "y": 200
}
```

---

### Paint 객체 (Fill/Stroke)

Fill 또는 Stroke의 상세 정보.

```json
{
  "type": "SOLID",
  "color": {
    "r": 1.0,
    "g": 0.5,
    "b": 0.0
  },
  "opacity": 1.0,
  "visible": true
}
```

**Paint 타입**
- `"SOLID"` - 단색
- `"GRADIENT_LINEAR"` - 선형 그라디언트
- `"GRADIENT_RADIAL"` - 원형 그라디언트
- `"IMAGE"` - 이미지 Fill

---

### Layout 객체 (Auto-layout)

Auto-layout 설정 정보.

```json
{
  "layoutMode": "HORIZONTAL",
  "primaryAxisSizingMode": "AUTO",
  "counterAxisSizingMode": "FIXED",
  "primaryAxisAlignItems": "CENTER",
  "counterAxisAlignItems": "CENTER",
  "paddingLeft": 24,
  "paddingRight": 24,
  "paddingTop": 16,
  "paddingBottom": 16,
  "itemSpacing": 12
}
```

**필드 설명**

| 필드 | 타입 | 설명 |
|-----|------|------|
| layoutMode | string | HORIZONTAL / VERTICAL / NONE |
| primaryAxisSizingMode | string | FIXED / AUTO / FILL |
| counterAxisSizingMode | string | FIXED / AUTO / FILL |
| primaryAxisAlignItems | string | MIN / CENTER / MAX / SPACE_BETWEEN |
| counterAxisAlignItems | string | MIN / CENTER / MAX |
| paddingLeft | number | 왼쪽 패딩 |
| paddingRight | number | 오른쪽 패딩 |
| paddingTop | number | 위쪽 패딩 |
| paddingBottom | number | 아래쪽 패딩 |
| itemSpacing | number | 아이템 간격 |

---

### 노드 타입 목록

Figma의 주요 노드 타입입니다.

| 타입 | 설명 |
|-----|------|
| DOCUMENT | 문서 루트 |
| PAGE | 페이지 |
| FRAME | 프레임 |
| GROUP | 그룹 |
| VECTOR | 벡터 |
| BOOLEAN_OPERATION | 불린 연산 |
| STAR | 별 모양 |
| LINE | 선 |
| ELLIPSE | 원/타원 |
| REGULAR_POLYGON | 정다각형 |
| RECTANGLE | 사각형 |
| TEXT | 텍스트 |
| SLICE | 슬라이스 |
| COMPONENT | 컴포넌트 (메인) |
| COMPONENT_SET | 컴포넌트 세트 |
| INSTANCE | 컴포넌트 인스턴스 |

---

## 전체 명령어 인덱스

알파벳순 정렬 (39개)

| 명령어 | 카테고리 | 설명 |
|--------|---------|------|
| clone_node | figma-layout | 노드 복제 |
| create_component_instance | figma-components | 컴포넌트 인스턴스 생성 |
| create_connections | figma-annotations | 노드 간 커넥터 생성 |
| create_frame | figma-elements | 프레임 생성 |
| create_rectangle | figma-elements | 사각형 생성 |
| create_text | figma-elements | 텍스트 노드 생성 |
| delete_multiple_nodes | figma-layout | 여러 노드 삭제 |
| delete_node | figma-layout | 단일 노드 삭제 |
| export_node_as_image | figma-export | 노드를 이미지로 내보내기 |
| get_annotations | figma-annotations | 노드의 주석 가져오기 |
| get_document_info | figma-document | 문서 정보 가져오기 |
| get_instance_overrides | figma-components | 인스턴스 오버라이드 가져오기 |
| get_local_components | figma-components | 로컬 컴포넌트 목록 |
| get_node_info | figma-document | 단일 노드 정보 |
| get_nodes_info | figma-document | 여러 노드 정보 |
| get_reactions | figma-annotations | 프로토타입 반응 가져오기 |
| get_selection | figma-document | 선택된 노드 가져오기 |
| get_styles | figma-components | 텍스트/색상 스타일 가져오기 |
| move_node | figma-layout | 노드 이동 |
| read_my_design | figma-document | 상세 디자인 정보 |
| resize_node | figma-layout | 노드 크기 조정 |
| scan_nodes_by_types | figma-annotations | 타입별 노드 검색 |
| scan_text_nodes | figma-text | 모든 텍스트 노드 스캔 |
| set_annotation | figma-annotations | 주석 추가 |
| set_axis_align | figma-layout | Auto-layout 축 정렬 |
| set_corner_radius | figma-styling | 모서리 둥글기 설정 |
| set_default_connector | figma-annotations | 기본 커넥터 설정 |
| set_fill_color | figma-styling | Fill 색상 설정 |
| set_focus | figma-document | 노드 포커스 |
| set_instance_overrides | figma-components | 인스턴스 오버라이드 설정 |
| set_item_spacing | figma-layout | Auto-layout 아이템 간격 |
| set_layout_mode | figma-layout | Auto-layout 모드 설정 |
| set_layout_sizing | figma-layout | Auto-layout 크기 모드 |
| set_multiple_annotations | figma-annotations | 여러 주석 추가 |
| set_multiple_text_contents | figma-text | 여러 텍스트 수정 |
| set_padding | figma-layout | Auto-layout 패딩 |
| set_selections | figma-document | 여러 노드 선택 |
| set_stroke_color | figma-styling | Stroke 색상 설정 |
| set_text_content | figma-text | 텍스트 내용 수정 |

---

## 빠른 찾기 가이드

### 용도별 명령어 그룹

#### 📖 문서 읽기
- `get_document_info` - 전체 문서 정보
- `get_selection` - 선택된 노드
- `read_my_design` - 상세 디자인 정보
- `get_node_info` - 단일 노드 정보
- `get_nodes_info` - 여러 노드 정보

#### 🔍 검색
- `scan_text_nodes` - 모든 텍스트 노드
- `scan_nodes_by_types` - 타입별 노드 검색

#### ✏️ 텍스트 편집
- `set_text_content` - 단일 텍스트 수정
- `set_multiple_text_contents` - 여러 텍스트 수정

#### 📐 레이아웃
- `move_node` - 이동
- `resize_node` - 크기 조정
- `delete_node`, `delete_multiple_nodes` - 삭제
- `clone_node` - 복제

#### 🎨 Auto-layout
- `set_layout_mode` - 모드 설정
- `set_padding` - 패딩
- `set_axis_align` - 정렬
- `set_layout_sizing` - 크기 모드
- `set_item_spacing` - 간격

#### 🌈 스타일링
- `set_fill_color` - Fill 색상
- `set_stroke_color` - Stroke 색상
- `set_corner_radius` - 모서리 둥글기

#### 🧩 컴포넌트
- `get_local_components` - 컴포넌트 목록
- `create_component_instance` - 인스턴스 생성
- `get_instance_overrides` - 오버라이드 조회
- `set_instance_overrides` - 오버라이드 수정
- `get_styles` - 스타일 목록

#### 📝 주석/어노테이션
- `get_annotations` - 주석 조회
- `set_annotation` - 주석 추가
- `set_multiple_annotations` - 여러 주석 추가

#### 🔗 프로토타입
- `get_reactions` - 프로토타입 반응
- `create_connections` - 커넥터 생성
- `set_default_connector` - 기본 커넥터

#### ➕ 요소 생성
- `create_rectangle` - 사각형
- `create_frame` - 프레임
- `create_text` - 텍스트

#### 🖼️ 내보내기
- `export_node_as_image` - 이미지 내보내기 (PNG, JPG, SVG, PDF)

#### 🎯 선택/포커스
- `set_focus` - 단일 노드 포커스
- `set_selections` - 여러 노드 선택

---

### 시나리오별 명령어 조합

#### 시나리오 1: 모든 텍스트 찾아서 수정

```python
from figma_client import send_command

# 1. 모든 텍스트 노드 스캔
text_nodes = send_command('scan_text_nodes')

# 2. 특정 텍스트 포함 노드 필터링
target_nodes = [
    node for node in text_nodes['textNodes']
    if 'Button' in node['characters']
]

# 3. 여러 텍스트 수정
updates = [
    {'nodeId': node['id'], 'characters': 'New Button'}
    for node in target_nodes
]
send_command('set_multiple_text_contents', {'updates': updates})
```

---

#### 시나리오 2: 컴포넌트 인스턴스 대량 생성

```python
from figma_client import send_command

# 1. 컴포넌트 목록 가져오기
components = send_command('get_local_components')

# 2. 특정 컴포넌트 찾기
button_comp = next(
    c for c in components['components']
    if 'Button' in c['name']
)

# 3. 그리드로 인스턴스 생성
for row in range(5):
    for col in range(5):
        send_command('create_component_instance', {
            'componentId': button_comp['id'],
            'x': col * 150,
            'y': row * 100
        })
```

---

#### 시나리오 3: Frame 생성 및 Auto-layout 설정

```python
from figma_client import send_command

# 1. Frame 생성
frame_result = send_command('create_frame', {
    'x': 0,
    'y': 0,
    'width': 400,
    'height': 300,
    'name': 'Button Container'
})
frame_id = frame_result['nodeId']

# 2. Auto-layout 설정
send_command('set_layout_mode', {
    'nodeId': frame_id,
    'layoutMode': 'HORIZONTAL'
})

# 3. 패딩 및 간격 설정
send_command('set_padding', {'nodeId': frame_id, 'padding': 24})
send_command('set_item_spacing', {'nodeId': frame_id, 'itemSpacing': 16})

# 4. 정렬 설정
send_command('set_axis_align', {
    'nodeId': frame_id,
    'primaryAxisAlign': 'CENTER',
    'counterAxisAlign': 'CENTER'
})
```

---

#### 시나리오 4: 이미지 내보내기 (여러 포맷)

```python
from figma_client import send_command
import base64

node_id = '5:10'

# 1. PNG 내보내기 (2배 해상도)
png_result = send_command('export_node_as_image', {
    'nodeId': node_id,
    'format': 'PNG',
    'scale': 2
})
with open('output_2x.png', 'wb') as f:
    f.write(base64.b64decode(png_result['imageData']))

# 2. JPG 내보내기 (품질 80)
jpg_result = send_command('export_node_as_image', {
    'nodeId': node_id,
    'format': 'JPG',
    'quality': 80
})
with open('output.jpg', 'wb') as f:
    f.write(base64.b64decode(jpg_result['imageData']))

# 3. SVG 내보내기 (벡터)
svg_result = send_command('export_node_as_image', {
    'nodeId': node_id,
    'format': 'SVG'
})
with open('output.svg', 'wb') as f:
    f.write(base64.b64decode(svg_result['imageData']))
```

---

## 성능 최적화 팁

### 1. 대량 업데이트

**좋음**: 대량 업데이트용 명령 사용
```python
# ✅ 150개 텍스트를 자동 청킹으로 처리
send_command('set_multiple_text_contents', {'updates': updates})
```

**나쁨**: 루프로 단일 업데이트 반복
```python
# ❌ 150번 왕복 통신
for update in updates:
    send_command('set_text_content', update)
```

### 2. 타임아웃 조정

대용량 데이터 처리 시 타임아웃 증가:
```python
client = FigmaClient(timeout=60)  # 60초
```

### 3. 노드 ID 캐싱

반복 조회 시 결과 캐싱:
```python
# ✅ 한 번만 조회
nodes = send_command('get_nodes_info', {'nodeIds': [...]}
node_map = {node['id']: node for node in nodes['nodes']}

# 이후 캐시 사용
node = node_map.get('5:10')
```

---

## 문의 및 기여

- **GitHub**: [Figma MCP Integration Plugin Repository](#)
- **문서**: `README.md`, `FINAL_REPORT.md`
- **스킬 문서**: `skills/*/SKILL.md`

---

**작성일**: 2025-12-16
**버전**: 1.0.0
**문서 포함 명령어**: 39개
**스킬 개수**: 8개

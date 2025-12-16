# Figma MCP Integration Plugin - 사용자 가이드

## 📚 목차

1. [개요](#개요)
2. [8개 스킬 소개](#8개-스킬-소개)
3. [실전 워크플로우](#실전-워크플로우)
4. [코드 예제](#코드-예제)
5. [명령어 레퍼런스](#명령어-레퍼런스)
6. [팁과 최적화](#팁과-최적화)
7. [일반적인 작업](#일반적인-작업)
8. [문제 해결](#문제-해결)
9. [베스트 프랙티스](#베스트-프랙티스)
10. [다음 단계](#다음-단계)

---

## 개요

Figma MCP Integration Plugin은 Claude Code에서 Figma와 직접 통합하여 디자인 작업을 자동화할 수 있는 강력한 도구입니다. 8개의 독립적인 스킬로 구성되어 있으며, 39개의 Figma 명령어를 완전히 커버합니다.

### 핵심 특징

- **8개 독립 스킬**: 각 스킬은 특정 영역에 특화되어 있으며 모두 동일한 우선순위를 가집니다
- **39개 Figma 명령어**: 문서 읽기부터 이미지 내보내기까지 모든 작업 지원
- **WebSocket 기반 실시간 통신**: localhost:3055를 통한 직접 통신
- **공유 클라이언트**: figma_client.py를 통한 코드 재사용 및 일관성
- **상세한 문서화**: 각 스킬마다 SKILL.md, commands.md, examples.md, schema.md 제공

### 시스템 요구사항

- Python 3.9 이상
- WebSocket 서버 (bun socket 실행 필요)
- Figma 플러그인 활성화
- Claude Code 환경

---

## 8개 스킬 소개

### 1. figma-document - 문서 정보 읽기

#### 용도
Figma 문서의 구조, 선택 영역, 특정 노드의 상세 정보를 읽어옵니다. 디자인 수정 전 현재 상태를 파악하는데 필수적입니다.

#### 포함 명령어 (7개)

| 명령어 | 설명 | 입력 | 출력 |
|--------|------|------|------|
| `get_document_info` | 문서 전체 구조 및 메타데이터 | 없음 | 페이지 목록, 루트 노드 |
| `get_selection` | 현재 선택된 노드 정보 | 없음 | 선택된 노드 ID 및 상세 |
| `read_my_design` | 현재 선택 영역의 상세 디자인 정보 | 없음 | 스타일링 포함 상세 정보 |
| `get_node_info` | 특정 노드의 상세 정보 | nodeId | 노드 속성 전체 |
| `get_nodes_info` | 여러 노드의 정보 일괄 조회 | nodeIds[] | 노드 배열 |
| `set_focus` | 특정 노드 선택 및 포커스 | nodeId | 성공 여부 |
| `set_selections` | 여러 노드 선택 및 포커스 | nodeIds[] | 선택된 노드 ID 목록 |

#### 간단한 예제

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# 문서 구조 파악
doc_info = send_command('get_document_info', {})
print(f"페이지 목록: {[p['name'] for p in doc_info['pages']]}")

# 현재 선택된 노드 확인
selection = send_command('get_selection', {})
print(f"선택된 노드: {selection['selectedNodeIds']}")

# 특정 노드 상세 정보
node = send_command('get_node_info', {"nodeId": "5:10"})
print(f"노드 이름: {node['name']}, 크기: {node['width']}x{node['height']}")
```

---

### 2. figma-text - 텍스트 관리

#### 용도
Figma 문서의 텍스트 노드를 스캔하고, 단일 또는 대량의 텍스트 내용을 효율적으로 업데이트합니다. 자동 청킹 기능으로 대규모 텍스트 처리를 지원합니다.

#### 포함 명령어 (3개)

| 명령어 | 설명 | 입력 | 출력 |
|--------|------|------|------|
| `scan_text_nodes` | 문서의 모든 텍스트 노드 스캔 | 없음 | 텍스트 노드 배열 |
| `set_text_content` | 단일 텍스트 노드 내용 업데이트 | nodeId, characters | 성공 여부 |
| `set_multiple_text_contents` | 다중 텍스트 노드 일괄 업데이트 (자동 청킹) | updates[] | 업데이트 수, 청크 수 |

#### 예제: 대량 텍스트 교체

```python
# 1. 모든 텍스트 노드 스캔
text_nodes = send_command('scan_text_nodes', {})
print(f"총 {len(text_nodes['textNodes'])} 개의 텍스트 노드 발견")

# 2. 특정 텍스트 필터링 및 교체 목록 생성
updates = []
for node in text_nodes['textNodes']:
    if 'Hello' in node['characters']:
        updates.append({
            "nodeId": node['id'],
            "characters": node['characters'].replace('Hello', 'Hi')
        })

# 3. 일괄 업데이트 (자동 청킹: 50개씩 처리)
result = send_command('set_multiple_text_contents', {"updates": updates})
print(f"{result['updated']}개 텍스트 업데이트 완료, {result['chunks']}개 청크 사용")
```

**청킹 전략**:
- 50개 이상의 업데이트는 자동으로 청크 단위로 분할
- 타임아웃 방지 및 순차 처리 보장
- 대규모 번역/교체 작업에 최적화

---

### 3. figma-layout - 레이아웃 관리

#### 용도
노드의 위치, 크기, Auto-Layout 속성을 제어하고, 노드 복제 및 삭제를 처리합니다. 디자인 요소를 구조화하고 정렬하는데 필수적입니다.

#### 포함 명령어 (10개)

| 명령어 | 설명 | 주요 파라미터 |
|--------|------|---------------|
| `move_node` | 노드 위치 변경 | x, y |
| `resize_node` | 노드 크기 변경 | width, height |
| `delete_node` | 단일 노드 삭제 | nodeId |
| `delete_multiple_nodes` | 다중 노드 일괄 삭제 | nodeIds[] |
| `clone_node` | 노드 복제 | nodeId |
| `set_layout_mode` | Auto-Layout 모드 설정 | layoutMode (HORIZONTAL/VERTICAL/NONE) |
| `set_padding` | Auto-Layout 패딩 설정 | padding |
| `set_axis_align` | 축 정렬 설정 | primaryAxisAlign, counterAxisAlign |
| `set_layout_sizing` | 크기 조정 모드 설정 | primaryAxisSizing, counterAxisSizing |
| `set_item_spacing` | 항목 간 간격 설정 | itemSpacing |

#### 예제: Auto-Layout 완벽 설정

```python
# Auto-Layout 프레임 완전 설정
node_id = "5:10"

# 1단계: 수평 Auto-Layout 활성화
send_command('set_layout_mode', {
    "nodeId": node_id,
    "layoutMode": "HORIZONTAL"
})

# 2단계: 패딩 설정 (24px)
send_command('set_padding', {
    "nodeId": node_id,
    "padding": 24
})

# 3단계: 항목 간격 설정 (16px)
send_command('set_item_spacing', {
    "nodeId": node_id,
    "itemSpacing": 16
})

# 4단계: 정렬 설정 (중앙 정렬)
send_command('set_axis_align', {
    "nodeId": node_id,
    "primaryAxisAlign": "CENTER",
    "counterAxisAlign": "CENTER"
})

# 5단계: 크기 조정 모드 (자동 폭, 고정 높이)
send_command('set_layout_sizing', {
    "nodeId": node_id,
    "primaryAxisSizing": "AUTO",
    "counterAxisSizing": "FIXED"
})

print(f"Auto-Layout 설정 완료: {node_id}")
```

**정렬 옵션**:
- MIN, CENTER, MAX
- SPACE_BETWEEN, SPACE_AROUND (primary axis만)

**크기 조정 모드**:
- FIXED (고정 크기)
- AUTO (내용에 맞춤)
- FILL (컨테이너 채우기)

---

### 4. figma-styling - 스타일 적용

#### 용도
노드의 색상(Fill/Stroke), 테두리 두께, 모서리 반경 등 시각적 스타일을 적용합니다.

#### 포함 명령어 (3개)

| 명령어 | 설명 | 주요 파라미터 |
|--------|------|---------------|
| `set_fill_color` | 채우기 색상 설정 | r, g, b, opacity (0.0-1.0) |
| `set_stroke_color` | 테두리 색상 및 두께 설정 | r, g, b, strokeWeight |
| `set_corner_radius` | 모서리 반경 설정 | radius |

#### 예제: 버튼 스타일링

```python
button_id = "5:10"

# 1. 배경 색상 설정 (파란색)
send_command('set_fill_color', {
    "nodeId": button_id,
    "r": 0.0,
    "g": 0.5,
    "b": 1.0,
    "opacity": 1.0
})

# 2. 테두리 설정 (흰색, 2px)
send_command('set_stroke_color', {
    "nodeId": button_id,
    "r": 1.0,
    "g": 1.0,
    "b": 1.0,
    "strokeWeight": 2
})

# 3. 모서리 둥글게 (8px)
send_command('set_corner_radius', {
    "nodeId": button_id,
    "radius": 8
})

print("버튼 스타일링 완료")
```

**중요**: RGB 값은 0.0-1.0 범위입니다 (0-255가 아님).

**변환 공식**:
```python
# 0-255 값을 0.0-1.0으로 변환
r_normalized = r_value / 255.0
g_normalized = g_value / 255.0
b_normalized = b_value / 255.0
```

---

### 5. figma-components - 컴포넌트 작업

#### 용도
Figma의 스타일, 로컬 컴포넌트를 조회하고, 컴포넌트 인스턴스를 생성하며, 인스턴스 오버라이드를 관리합니다.

#### 포함 명령어 (5개)

| 명령어 | 설명 | 주요 파라미터 |
|--------|------|---------------|
| `get_styles` | 문서의 텍스트/컬러 스타일 조회 | 없음 |
| `get_local_components` | 로컬 컴포넌트 목록 조회 | 없음 |
| `create_component_instance` | 컴포넌트 인스턴스 생성 | componentId, x, y |
| `get_instance_overrides` | 인스턴스 오버라이드 속성 조회 | instanceId |
| `set_instance_overrides` | 인스턴스 오버라이드 수정 | instanceId, overrides{} |

#### 예제: 컴포넌트 인스턴스 대량 생성 및 커스터마이징

```python
# 1. 사용 가능한 컴포넌트 조회
components = send_command('get_local_components', {})
print(f"컴포넌트 목록: {[c['name'] for c in components['components']]}")

# 2. 특정 컴포넌트 찾기
button_component = next(c for c in components['components'] if 'Button' in c['name'])
component_id = button_component['id']

# 3. 그리드 형태로 인스턴스 생성 (3x3)
instances = []
for row in range(3):
    for col in range(3):
        instance = send_command('create_component_instance', {
            "componentId": component_id,
            "x": col * 200,
            "y": row * 150
        })
        instances.append(instance['instanceId'])
        print(f"인스턴스 생성: ({col}, {row}) -> {instance['instanceId']}")

# 4. 각 인스턴스 커스터마이징
for i, instance_id in enumerate(instances):
    send_command('set_instance_overrides', {
        "instanceId": instance_id,
        "overrides": {
            "text": f"버튼 {i+1}"
        }
    })

print(f"총 {len(instances)}개 인스턴스 생성 및 커스터마이징 완료")
```

---

### 6. figma-annotations - 주석 및 관계

#### 용도
노드에 주석을 추가/조회하고, 특정 타입의 노드를 검색하며, 프로토타입 Reaction을 확인하고, 노드 간 연결선(Connector)을 생성합니다.

#### 포함 명령어 (7개)

| 명령어 | 설명 | 주요 파라미터 |
|--------|------|---------------|
| `get_annotations` | 노드의 주석 읽기 | nodeId |
| `set_annotation` | 단일 노드 주석 추가 | nodeId, text |
| `set_multiple_annotations` | 다중 노드 주석 일괄 추가 | annotations[] |
| `scan_nodes_by_types` | 특정 타입 노드 검색 | types[] |
| `get_reactions` | 프로토타입 Reaction 조회 | nodeId |
| `set_default_connector` | 기본 연결선 속성 설정 | strokeWeight, stroke{} |
| `create_connections` | 노드 간 연결선 생성 | startNodeId, endNodeId |

#### 예제: 디자인 리뷰 주석 추가

```python
# 1. 모든 버튼 찾기
buttons = send_command('scan_nodes_by_types', {
    "types": ["COMPONENT", "INSTANCE"]
})

# 2. 버튼 필터링 (이름에 'Button' 포함)
button_nodes = [n for n in buttons['nodes'] if 'Button' in n['name']]

# 3. 리뷰 주석 일괄 추가
annotations = []
for btn in button_nodes:
    annotations.append({
        "nodeId": btn['id'],
        "text": f"[리뷰] {btn['name']} - 접근성 확인 필요"
    })

result = send_command('set_multiple_annotations', {
    "annotations": annotations
})
print(f"{result['annotated']}개 노드에 리뷰 주석 추가 완료")
```

#### 예제: 플로우 다이어그램 연결선 생성

```python
# 연결선 기본 스타일 설정
send_command('set_default_connector', {
    "strokeWeight": 2,
    "stroke": {"r": 0.0, "g": 0.0, "b": 0.0}
})

# 노드 간 연결 생성
connector = send_command('create_connections', {
    "startNodeId": "5:10",  # 시작 노드
    "endNodeId": "5:11"     # 끝 노드
})
print(f"연결선 생성: {connector['connectorId']}")
```

---

### 7. figma-elements - 요소 생성

#### 용도
새로운 디자인 요소(Rectangle, Frame, Text)를 프로그래밍 방식으로 생성합니다.

#### 포함 명령어 (3개)

| 명령어 | 설명 | 주요 파라미터 |
|--------|------|---------------|
| `create_rectangle` | 사각형 생성 | x, y, width, height, name(선택) |
| `create_frame` | 프레임 생성 | x, y, width, height, name(선택) |
| `create_text` | 텍스트 노드 생성 | x, y, characters, name(선택) |

#### 예제: 와이어프레임 자동 생성

```python
# 1. 컨테이너 프레임 생성
container = send_command('create_frame', {
    "x": 0,
    "y": 0,
    "width": 800,
    "height": 600,
    "name": "Wireframe Container"
})
container_id = container['nodeId']

# 2. 헤더 영역
header = send_command('create_rectangle', {
    "x": 0,
    "y": 0,
    "width": 800,
    "height": 80,
    "name": "Header"
})
# 헤더 스타일링
send_command('set_fill_color', {
    "nodeId": header['nodeId'],
    "r": 0.95, "g": 0.95, "b": 0.95, "opacity": 1.0
})

# 3. 타이틀 텍스트
title = send_command('create_text', {
    "x": 40,
    "y": 25,
    "characters": "My Application",
    "name": "Title"
})

# 4. 메인 콘텐츠 영역
content = send_command('create_rectangle', {
    "x": 0,
    "y": 80,
    "width": 800,
    "height": 520,
    "name": "Content Area"
})
send_command('set_fill_color', {
    "nodeId": content['nodeId'],
    "r": 1.0, "g": 1.0, "b": 1.0, "opacity": 1.0
})

print("와이어프레임 생성 완료")
```

---

### 8. figma-export - 이미지 내보내기

#### 용도
Figma 노드를 PNG, JPG, SVG, PDF 형식으로 내보냅니다. 해상도(scale) 및 품질 옵션을 지원합니다.

#### 포함 명령어 (1개)

| 명령어 | 설명 | 주요 파라미터 |
|--------|------|---------------|
| `export_node_as_image` | 노드를 이미지로 내보내기 | nodeId, format, scale, quality(JPG만) |

**지원 포맷**:
- **PNG**: 무손실, 투명도 지원, scale 1-3
- **JPG**: 손실, 투명도 없음, scale 1-3, quality 0-100
- **SVG**: 벡터, scale 무시
- **PDF**: 벡터, scale 무시

#### 예제: 다양한 포맷으로 내보내기

```python
import base64

node_id = "5:10"

# 1. PNG (2x Retina)
png_result = send_command('export_node_as_image', {
    "nodeId": node_id,
    "format": "PNG",
    "scale": 2
})
# Base64 디코딩 및 저장
with open(f"export_{node_id}.png", "wb") as f:
    f.write(base64.b64decode(png_result['imageData']))
print("PNG 내보내기 완료")

# 2. JPG (고품질)
jpg_result = send_command('export_node_as_image', {
    "nodeId": node_id,
    "format": "JPG",
    "scale": 2,
    "quality": 95
})
with open(f"export_{node_id}.jpg", "wb") as f:
    f.write(base64.b64decode(jpg_result['imageData']))
print("JPG 내보내기 완료")

# 3. SVG (벡터)
svg_result = send_command('export_node_as_image', {
    "nodeId": node_id,
    "format": "SVG"
})
with open(f"export_{node_id}.svg", "wb") as f:
    f.write(base64.b64decode(svg_result['imageData']))
print("SVG 내보내기 완료")
```

#### 예제: 컴포넌트 전체 일괄 내보내기

```python
# 1. 모든 컴포넌트 조회
components = send_command('get_local_components', {})

# 2. 각 컴포넌트 PNG로 내보내기
for component in components['components']:
    result = send_command('export_node_as_image', {
        "nodeId": component['id'],
        "format": "PNG",
        "scale": 2
    })

    filename = f"{component['name'].replace('/', '_')}.png"
    with open(filename, "wb") as f:
        f.write(base64.b64decode(result['imageData']))

    print(f"내보내기: {filename}")

print(f"총 {len(components['components'])}개 컴포넌트 내보내기 완료")
```

---

## 실전 워크플로우

### 시나리오 1: 문서 정보 읽고 분석

**목표**: Figma 파일의 전체 구조를 파악하고 주요 정보를 리포트로 작성

```python
from figma_client import send_command

# 1. 문서 정보 조회
doc_info = send_command('get_document_info', {})

# 2. 페이지별 분석
print("=== 문서 구조 분석 ===")
print(f"문서 이름: {doc_info['name']}")
print(f"문서 ID: {doc_info['id']}")
print(f"\n페이지 목록 ({len(doc_info['pages'])}개):")

for page in doc_info['pages']:
    print(f"  - {page['name']} (ID: {page['id']})")

# 3. 컴포넌트 분석
components = send_command('get_local_components', {})
print(f"\n로컬 컴포넌트 ({len(components['components'])}개):")
for comp in components['components']:
    print(f"  - {comp['name']}")

# 4. 스타일 분석
styles = send_command('get_styles', {})
print(f"\n텍스트 스타일 ({len(styles['textStyles'])}개):")
for style in styles['textStyles']:
    print(f"  - {style['name']}")

print(f"\n컬러 스타일 ({len(styles['colorStyles'])}개):")
for style in styles['colorStyles']:
    print(f"  - {style['name']}")

# 5. 텍스트 노드 분석
text_nodes = send_command('scan_text_nodes', {})
print(f"\n텍스트 노드 ({len(text_nodes['textNodes'])}개)")
```

---

### 시나리오 2: 텍스트 일괄 수정

**목표**: 영어 UI를 한글로 번역하여 일괄 적용

```python
# 번역 테이블
translations = {
    "Home": "홈",
    "Profile": "프로필",
    "Settings": "설정",
    "Login": "로그인",
    "Sign Up": "회원가입",
    "Search": "검색",
    "Submit": "제출",
    "Cancel": "취소"
}

# 1. 모든 텍스트 노드 스캔
text_nodes = send_command('scan_text_nodes', {})
print(f"총 {len(text_nodes['textNodes'])}개 텍스트 노드 발견")

# 2. 번역 대상 필터링 및 변환
updates = []
for node in text_nodes['textNodes']:
    original_text = node['characters']
    if original_text in translations:
        updates.append({
            "nodeId": node['id'],
            "characters": translations[original_text]
        })
        print(f"번역 예정: '{original_text}' -> '{translations[original_text]}'")

print(f"\n총 {len(updates)}개 텍스트 번역 예정")

# 3. 일괄 업데이트 (자동 청킹)
if updates:
    result = send_command('set_multiple_text_contents', {
        "updates": updates
    })
    print(f"\n✅ 번역 완료: {result['updated']}개 업데이트, {result['chunks']}개 청크 사용")
else:
    print("번역할 텍스트가 없습니다.")
```

---

### 시나리오 3: 레이아웃 자동 정렬

**목표**: 선택된 요소들을 그리드 형태로 자동 정렬

```python
import math

# 1. 현재 선택 영역 가져오기
selection = send_command('get_selection', {})
nodes = selection['nodes']

if not nodes:
    print("선택된 노드가 없습니다.")
    exit()

print(f"{len(nodes)}개 노드 선택됨, 그리드 정렬 시작...")

# 2. 그리드 설정
cols = 4  # 4열
spacing = 20  # 20px 간격
start_x = 100
start_y = 100

# 3. 각 노드를 그리드 위치로 이동
for i, node in enumerate(nodes):
    row = i // cols
    col = i % cols

    new_x = start_x + (col * (node['width'] + spacing))
    new_y = start_y + (row * (node['height'] + spacing))

    send_command('move_node', {
        "nodeId": node['id'],
        "x": new_x,
        "y": new_y
    })
    print(f"  - {node['name']}: ({new_x}, {new_y})")

print(f"\n✅ {len(nodes)}개 노드 그리드 정렬 완료")
```

---

### 시나리오 4: 컴포넌트 관리

**목표**: 버튼 컴포넌트를 찾아 다양한 상태(Primary, Secondary, Disabled)로 인스턴스 생성

```python
# 1. 버튼 컴포넌트 찾기
components = send_command('get_local_components', {})
button_comp = None

for comp in components['components']:
    if 'Button' in comp['name'] and 'Primary' in comp['name']:
        button_comp = comp
        break

if not button_comp:
    print("Button 컴포넌트를 찾을 수 없습니다.")
    exit()

print(f"컴포넌트 발견: {button_comp['name']}")

# 2. 다양한 상태의 버튼 생성
states = [
    {"label": "Primary Button", "x": 100, "y": 100},
    {"label": "Secondary Button", "x": 100, "y": 200},
    {"label": "Disabled Button", "x": 100, "y": 300}
]

instances = []
for state in states:
    # 인스턴스 생성
    instance = send_command('create_component_instance', {
        "componentId": button_comp['id'],
        "x": state['x'],
        "y": state['y']
    })

    # 텍스트 오버라이드
    send_command('set_instance_overrides', {
        "instanceId": instance['instanceId'],
        "overrides": {
            "text": state['label']
        }
    })

    instances.append(instance['instanceId'])
    print(f"  - {state['label']} 생성 완료")

print(f"\n✅ {len(instances)}개 버튼 인스턴스 생성 완료")
```

---

### 시나리오 5: 디자인 내보내기

**목표**: 현재 페이지의 모든 프레임을 PNG로 내보내고 로컬에 저장

```python
import base64
import os

# 1. 현재 페이지의 모든 프레임 찾기
frames = send_command('scan_nodes_by_types', {
    "types": ["FRAME"]
})

if not frames['nodes']:
    print("내보낼 프레임이 없습니다.")
    exit()

print(f"{len(frames['nodes'])}개 프레임 발견, 내보내기 시작...")

# 2. 내보내기 디렉토리 생성
export_dir = "figma_exports"
os.makedirs(export_dir, exist_ok=True)

# 3. 각 프레임 PNG로 내보내기
for frame in frames['nodes']:
    try:
        # 2x 해상도로 내보내기
        result = send_command('export_node_as_image', {
            "nodeId": frame['id'],
            "format": "PNG",
            "scale": 2
        })

        # 파일명 정리 (특수문자 제거)
        safe_name = frame['name'].replace('/', '_').replace('\\', '_')
        filename = f"{export_dir}/{safe_name}.png"

        # Base64 디코딩 및 저장
        with open(filename, "wb") as f:
            f.write(base64.b64decode(result['imageData']))

        print(f"  ✅ {safe_name}.png")

    except Exception as e:
        print(f"  ❌ {frame['name']}: {e}")

print(f"\n✅ 내보내기 완료: {export_dir}/ 디렉토리 확인")
```

---

## 코드 예제

### 기본 사용법

```python
import sys
sys.path.insert(0, '/path/to/figma-mcp-integration-plugin/scripts')
from figma_client import send_command, get_client

# 방법 1: 간편 함수 (권장)
result = send_command('get_document_info', {})

# 방법 2: 클라이언트 직접 사용
client = get_client()
result = client.send_command('get_document_info', {})
```

### 에러 처리

```python
from figma_client import send_command
from errors import (
    FigmaClientError,
    ConnectionError,
    CommandExecutionError,
    CommandTimeoutError
)

try:
    result = send_command('get_document_info', {})
    print(f"문서 이름: {result['name']}")

except ConnectionError as e:
    print(f"연결 실패: {e}")
    print("해결 방법: 'bun socket' 명령으로 WebSocket 서버를 시작하세요.")

except CommandTimeoutError as e:
    print(f"타임아웃: {e}")
    print("해결 방법: Figma 플러그인이 실행 중인지 확인하세요.")

except CommandExecutionError as e:
    print(f"명령 실행 실패: {e}")
    print("해결 방법: 명령 이름과 파라미터를 확인하세요.")

except FigmaClientError as e:
    print(f"예상치 못한 오류: {e}")
```

### 재시도 로직

```python
from figma_client import get_client

# 자동 재시도 (최대 3번, 지수 백오프)
client = get_client()
result = client.send_command_with_retry(
    'get_document_info',
    {},
    max_retries=3,
    timeout=30
)
```

**재시도 전략**:
- 1번째 실패: 1초 대기 후 재시도
- 2번째 실패: 2초 대기 후 재시도
- 3번째 실패: 4초 대기 후 재시도
- 이후: 예외 발생

### 커스텀 타임아웃

```python
# 타임아웃 60초로 설정 (대용량 내보내기용)
result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "PNG",
    "scale": 3
}, timeout=60)
```

### 배치 작업 최적화

```python
# 대량 노드 처리 시 효율적인 패턴
nodes_to_process = [...]  # 100개 노드

# ❌ 비효율적: 하나씩 처리
for node in nodes_to_process:
    send_command('move_node', {"nodeId": node['id'], "x": 100, "y": 200})

# ✅ 효율적: 배치 명령 사용
# (해당되는 경우에만)
send_command('delete_multiple_nodes', {
    "nodeIds": [n['id'] for n in nodes_to_process]
})

# 텍스트의 경우
updates = [{"nodeId": n['id'], "characters": "New"} for n in nodes_to_process]
send_command('set_multiple_text_contents', {"updates": updates})
```

---

## 명령어 레퍼런스

### 전체 명령어 요약 (39개)

| 스킬 | 명령어 수 | 명령어 목록 |
|------|-----------|------------|
| **figma-document** | 7 | get_document_info, get_selection, read_my_design, get_node_info, get_nodes_info, set_focus, set_selections |
| **figma-text** | 3 | scan_text_nodes, set_text_content, set_multiple_text_contents |
| **figma-layout** | 10 | move_node, resize_node, delete_node, delete_multiple_nodes, clone_node, set_layout_mode, set_padding, set_axis_align, set_layout_sizing, set_item_spacing |
| **figma-styling** | 3 | set_fill_color, set_stroke_color, set_corner_radius |
| **figma-components** | 5 | get_styles, get_local_components, create_component_instance, get_instance_overrides, set_instance_overrides |
| **figma-annotations** | 7 | get_annotations, set_annotation, set_multiple_annotations, scan_nodes_by_types, get_reactions, set_default_connector, create_connections |
| **figma-elements** | 3 | create_rectangle, create_frame, create_text |
| **figma-export** | 1 | export_node_as_image |

### 카테고리별 명령어

#### 읽기 전용 명령어 (9개)
- get_document_info
- get_selection
- read_my_design
- get_node_info
- get_nodes_info
- scan_text_nodes
- get_styles
- get_local_components
- scan_nodes_by_types

#### 수정 명령어 (24개)
- set_text_content, set_multiple_text_contents
- move_node, resize_node
- set_layout_mode, set_padding, set_axis_align, set_layout_sizing, set_item_spacing
- set_fill_color, set_stroke_color, set_corner_radius
- set_instance_overrides
- set_annotation, set_multiple_annotations
- set_focus, set_selections
- set_default_connector

#### 생성 명령어 (5개)
- create_rectangle, create_frame, create_text
- create_component_instance
- create_connections

#### 삭제 명령어 (2개)
- delete_node
- delete_multiple_nodes

#### 기타 (2개)
- clone_node
- export_node_as_image

---

## 팁과 최적화

### 1. 성능 최적화

**배치 명령 우선 사용**
```python
# ❌ 느림: 100번 개별 요청
for node_id in node_ids:
    send_command('set_text_content', {"nodeId": node_id, "characters": "New"})

# ✅ 빠름: 1-2번 배치 요청 (자동 청킹)
updates = [{"nodeId": nid, "characters": "New"} for nid in node_ids]
send_command('set_multiple_text_contents', {"updates": updates})
```

**get_nodes_info로 일괄 조회**
```python
# ❌ 느림: 10번 개별 요청
for node_id in node_ids:
    info = send_command('get_node_info', {"nodeId": node_id})

# ✅ 빠름: 1번 배치 요청
all_info = send_command('get_nodes_info', {"nodeIds": node_ids})
```

### 2. 메모리 관리

대량 노드 처리 시 청크 단위로 분할:

```python
def process_in_chunks(items, chunk_size=50):
    """항목을 청크로 분할하여 처리"""
    for i in range(0, len(items), chunk_size):
        chunk = items[i:i+chunk_size]
        yield chunk

# 1000개 텍스트 노드 처리
all_updates = [...]  # 1000개
for chunk in process_in_chunks(all_updates, 50):
    send_command('set_multiple_text_contents', {"updates": chunk})
    print(f"청크 처리 완료: {len(chunk)}개")
```

### 3. 타임아웃 조정

작업 복잡도에 따라 타임아웃 조정:

```python
# 간단한 작업: 기본 30초
send_command('get_document_info', {})

# 중간 작업: 60초
send_command('set_multiple_text_contents', {"updates": updates}, timeout=60)

# 무거운 작업: 120초 (대용량 내보내기)
send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "PDF"
}, timeout=120)
```

### 4. 로깅 활용

디버깅을 위한 로그 확인:

```python
import logging

# 로그 레벨 설정
logging.getLogger().setLevel(logging.DEBUG)

# 로그 파일 확인
# figma_client는 자동으로 YYYYMMDD_HHMMSS_figma_client.log 생성
```

---

## 일반적인 작업

### 자주 하는 일 10가지

#### 1. 문서 구조 파악
```python
doc = send_command('get_document_info', {})
for page in doc['pages']:
    print(f"페이지: {page['name']}")
```

#### 2. 선택 영역 확인
```python
selection = send_command('get_selection', {})
print(f"선택: {len(selection['selectedNodeIds'])}개")
```

#### 3. 텍스트 전체 검색
```python
texts = send_command('scan_text_nodes', {})
for node in texts['textNodes']:
    if 'search_term' in node['characters']:
        print(f"{node['name']}: {node['characters']}")
```

#### 4. 노드 이동
```python
send_command('move_node', {
    "nodeId": "5:10",
    "x": 100,
    "y": 200
})
```

#### 5. 노드 크기 조정
```python
send_command('resize_node', {
    "nodeId": "5:10",
    "width": 300,
    "height": 150
})
```

#### 6. 색상 변경
```python
send_command('set_fill_color', {
    "nodeId": "5:10",
    "r": 1.0, "g": 0.0, "b": 0.0, "opacity": 1.0
})
```

#### 7. 컴포넌트 인스턴스 생성
```python
instance = send_command('create_component_instance', {
    "componentId": "5:10",
    "x": 100,
    "y": 200
})
```

#### 8. 프레임 생성
```python
frame = send_command('create_frame', {
    "x": 0, "y": 0,
    "width": 800, "height": 600,
    "name": "New Container"
})
```

#### 9. 이미지 내보내기
```python
import base64
result = send_command('export_node_as_image', {
    "nodeId": "5:10",
    "format": "PNG",
    "scale": 2
})
with open("export.png", "wb") as f:
    f.write(base64.b64decode(result['imageData']))
```

#### 10. 노드 삭제
```python
send_command('delete_node', {"nodeId": "5:10"})
```

---

## 문제 해결

### 연결 오류

**문제**: `ConnectionError: Failed to connect to ws://localhost:3055`

**원인**: WebSocket 서버가 실행되지 않음

**해결**:
```bash
# WebSocket 서버 시작
cd /path/to/figma-plugin-server
bun socket
```

**확인**:
```bash
# 포트 3055 확인
lsof -i :3055
```

---

### 타임아웃 오류

**문제**: `CommandTimeoutError: Command 'get_document_info' timed out after 30s`

**원인 1**: Figma 플러그인이 실행되지 않음

**해결**:
1. Figma 열기
2. Plugins > Development > figma-mcp-integration 실행
3. "Join Channel" 버튼 클릭

**원인 2**: 작업이 너무 무거움

**해결**:
```python
# 타임아웃 늘리기
send_command('command_name', {}, timeout=60)

# 또는 재시도 로직 사용
client = get_client()
result = client.send_command_with_retry('command_name', {}, max_retries=3)
```

---

### 명령어 오류

**문제**: `CommandExecutionError: Command 'get_documnt_info' failed: Unknown command`

**원인**: 명령어 철자 오류

**해결**:
- 정확한 명령어 확인: references/commands.md 참조
- 대소문자 구분: `get_document_info` (올바름), `get_Document_info` (오류)

**문제**: `CommandExecutionError: Missing parameter 'nodeId'`

**원인**: 필수 파라미터 누락

**해결**:
```python
# ❌ 오류
send_command('move_node', {"x": 100, "y": 200})

# ✅ 올바름
send_command('move_node', {"nodeId": "5:10", "x": 100, "y": 200})
```

---

### 데이터 오류

**문제**: RGB 값이 예상과 다름

**원인**: RGB 범위 혼동 (0-255 vs 0.0-1.0)

**해결**:
```python
# Figma는 0.0-1.0 사용
# 255, 128, 64를 변환
send_command('set_fill_color', {
    "nodeId": "5:10",
    "r": 255/255.0,  # 1.0
    "g": 128/255.0,  # 0.502
    "b": 64/255.0,   # 0.251
    "opacity": 1.0
})
```

**문제**: 내보낸 이미지가 손상됨

**원인**: Base64 디코딩 오류

**해결**:
```python
import base64

result = send_command('export_node_as_image', {...})

# ❌ 오류: 문자열 그대로 저장
with open("image.png", "w") as f:
    f.write(result['imageData'])

# ✅ 올바름: Base64 디코딩
with open("image.png", "wb") as f:  # 'wb' 모드 중요
    f.write(base64.b64decode(result['imageData']))
```

---

## 베스트 프랙티스

### 1. 에러 처리

**항상 try-except 사용**:
```python
from errors import FigmaClientError

try:
    result = send_command('get_document_info', {})
    # 작업 수행
except FigmaClientError as e:
    print(f"오류 발생: {e}")
    # 복구 로직
```

**재시도 로직 활용**:
```python
client = get_client()
result = client.send_command_with_retry(
    'command_name',
    params,
    max_retries=3
)
```

### 2. 로깅

**로그 레벨 적절히 설정**:
```python
import logging

# 개발: DEBUG
logging.getLogger().setLevel(logging.DEBUG)

# 프로덕션: INFO
logging.getLogger().setLevel(logging.INFO)

# 오류만: ERROR
logging.getLogger().setLevel(logging.ERROR)
```

### 3. 테스트

**명령 실행 전 검증**:
```python
# 노드 존재 확인
def node_exists(node_id):
    try:
        send_command('get_node_info', {"nodeId": node_id})
        return True
    except:
        return False

if node_exists("5:10"):
    send_command('move_node', {"nodeId": "5:10", "x": 100, "y": 200})
else:
    print("노드를 찾을 수 없습니다.")
```

**단위 테스트 작성**:
```python
import pytest
from figma_client import send_command

def test_get_document_info():
    result = send_command('get_document_info', {})
    assert 'name' in result
    assert 'pages' in result
    assert len(result['pages']) > 0

def test_move_node():
    result = send_command('move_node', {
        "nodeId": "5:10",
        "x": 100,
        "y": 200
    })
    assert result['success'] == True
```

### 4. 코드 구조화

**재사용 가능한 함수 작성**:
```python
def style_button(node_id, color_rgb, border_radius=8):
    """버튼 스타일링 헬퍼 함수"""
    # 색상 설정
    send_command('set_fill_color', {
        "nodeId": node_id,
        "r": color_rgb[0] / 255.0,
        "g": color_rgb[1] / 255.0,
        "b": color_rgb[2] / 255.0,
        "opacity": 1.0
    })

    # 모서리 설정
    send_command('set_corner_radius', {
        "nodeId": node_id,
        "radius": border_radius
    })

# 사용
style_button("5:10", (0, 120, 255), 12)
```

### 5. 문서화

**코드에 주석 추가**:
```python
# 1. 문서 정보 조회
doc = send_command('get_document_info', {})

# 2. 첫 번째 페이지의 모든 프레임 찾기
frames = send_command('scan_nodes_by_types', {"types": ["FRAME"]})

# 3. 각 프레임에 주석 추가
for frame in frames['nodes']:
    send_command('set_annotation', {
        "nodeId": frame['id'],
        "text": f"리뷰 필요: {frame['name']}"
    })
```

---

## 다음 단계

### 추가 학습 자료

- **개발자 가이드**: 각 스킬의 `SKILL.md` 파일 참조
- **API 레퍼런스**: 각 스킬의 `references/commands.md` 파일 참조
- **스키마 문서**: 각 스킬의 `references/schema.md` 파일 참조
- **실전 예제**: 각 스킬의 `references/examples.md` 파일 참조

### 프로젝트에 기여하기

문제를 발견했거나 개선 사항이 있다면:

1. GitHub에서 이슈 생성
2. Pull Request 제출
3. 문서 개선 제안

### 고급 주제

- **커스텀 명령어 추가**: plugin 코드 수정하여 새로운 명령어 구현
- **배치 작업 최적화**: 대규모 디자인 자동화
- **CI/CD 통합**: Figma 디자인을 코드 워크플로우에 통합

---

## 요약

이 가이드는 Figma MCP Integration Plugin의 8개 스킬과 39개 명령어를 다루었습니다:

- ✅ **8개 스킬**: figma-document, figma-text, figma-layout, figma-styling, figma-components, figma-annotations, figma-elements, figma-export
- ✅ **5가지 실전 워크플로우**: 문서 분석, 텍스트 번역, 레이아웃 정렬, 컴포넌트 관리, 디자인 내보내기
- ✅ **15개 이상 코드 예제**: 기본 사용법부터 고급 패턴까지
- ✅ **명령어 레퍼런스**: 39개 전체 명령어 테이블
- ✅ **베스트 프랙티스**: 에러 처리, 로깅, 테스트, 코드 구조화

이제 Claude Code에서 Figma 디자인을 자동화할 준비가 되었습니다. 즐거운 코딩 되세요!

---

**문서 버전**: 1.0.0
**최종 업데이트**: 2024
**작성자**: Figma MCP Integration Plugin Team

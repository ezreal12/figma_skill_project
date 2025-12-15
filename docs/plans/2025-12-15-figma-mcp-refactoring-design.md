# Figma MCP 서버 → Claude Code 스킬 리팩토링 설계 문서

**작성일**: 2025-12-15
**프로젝트**: cursor-talk-to-figma-mcp
**목표**: MCP 프로토콜 완전 제거 → Claude Code 스킬 기반 개발

---

## 📋 Executive Summary

**기존 아키텍처**:
```
Claude (MCP) → MCP 서버 → WebSocket → Figma 플러그인 → Figma
```

**새 아키텍처**:
```
Claude (스킬) → WebSocket → Figma 플러그인 → Figma
```

**핵심 전략**:
- MCP 서버 제거
- 8개 독립적 Claude Code 스킬 개발
- Plugin으로 래핑하여 공유 figma_client.py 사용

---

## 🎯 Section 1: 전체 아키텍처 설계

### 목표 아키텍처

```
Claude (사용자)
  ├─ "Figma 문서 읽기" 요청
  │  ↓
  └─ figma-document 스킬 로드
     ├─ SKILL.md: get_document_info, get_selection 등 워크플로우
     └─ scripts/figma_client.py 실행
        ├─ WebSocket 연결 (ws://localhost:3055)
        ├─ join_channel("default") 명령 전송
        ├─ command 메시지 전송 (예: {"command": "get_document_info"})
        └─ 응답 대기 및 결과 반환
           ↓
        Figma 플러그인 (code.js)
           ↓
        Figma API
           ↓
        Figma
```

### 핵심 아이디어

**6개 기본 스킬**: 기존 MCP 도구의 카테고리 구조를 그대로 따름
- `figma-document` - 문서 정보, 선택, 노드 조회
- `figma-text` - 텍스트 읽기, 수정, 일괄 처리
- `figma-layout` - 레이아웃, 스페이싱, 정렬
- `figma-styling` - 색상, 테두리, 모서리 반경
- `figma-components` - 컴포넌트, 인스턴스, 스타일
- `figma-annotations` - 주석, 반응, 연결선

**2개 추가 스킬** (동일 우선순위):
- `figma-elements` - 새 요소 생성 (직사각형, 프레임, 텍스트)
- `figma-export` - 이미지 내보내기

**공통 인프라**: `figma_client.py`
- WebSocket 클라이언트 로직 (연결, 명령 전송, 응답 대기)
- 재사용 가능하므로 중복 코드 제거

**Discovery**: 명확한 이름으로 사용자가 필요한 스킬 자동 발견
- "텍스트 바꿔줄래" → `figma-text` 스킬 자동 추천
- "레이아웃 설정" → `figma-layout` 스킬 자동 추천

---

## 📐 Section 2: 8개 스킬 완전 분류

### 모든 도구를 포함한 최종 카테고리

**1️⃣ figma-document** (7개 도구)
- `get_document_info` - 현재 문서 정보 조회
- `get_selection` - 현재 선택 조회
- `read_my_design` - 선택 영역의 상세 정보
- `get_node_info` - 특정 노드 상세 정보
- `get_nodes_info` - 여러 노드 정보 일괄 조회
- `set_focus` - 특정 노드 선택 및 이동
- `set_selections` - 여러 노드 선택

**2️⃣ figma-text** (3개 도구)
- `scan_text_nodes` - 텍스트 노드 스캔 (대용량 설계용 청킹 지원)
- `set_text_content` - 단일 텍스트 노드 수정
- `set_multiple_text_contents` - 여러 텍스트 노드 일괄 수정

**3️⃣ figma-layout** (10개 도구)
- `move_node` - 노드 이동
- `resize_node` - 노드 크기 변경
- `delete_node` - 노드 삭제
- `delete_multiple_nodes` - 여러 노드 일괄 삭제
- `clone_node` - 노드 복사
- `set_layout_mode` - 레이아웃 모드 설정
- `set_padding` - 패딩 설정
- `set_axis_align` - 정렬 설정
- `set_layout_sizing` - 크기 모드 설정
- `set_item_spacing` - 항목 간격 설정

**4️⃣ figma-styling** (3개 도구)
- `set_fill_color` - 채우기 색상 설정 (RGBA)
- `set_stroke_color` - 테두리 색상 및 두께 설정
- `set_corner_radius` - 모서리 반경 설정

**5️⃣ figma-components** (5개 도구)
- `get_styles` - 로컬 스타일 정보 조회
- `get_local_components` - 로컬 컴포넌트 정보 조회
- `create_component_instance` - 컴포넌트 인스턴스 생성
- `get_instance_overrides` - 인스턴스 오버라이드 추출
- `set_instance_overrides` - 인스턴스 오버라이드 적용

**6️⃣ figma-annotations** (7개 도구)
- `get_annotations` - 주석 조회
- `set_annotation` - 주석 생성/수정
- `set_multiple_annotations` - 여러 주석 일괄 생성/수정
- `scan_nodes_by_types` - 타입별 노드 스캔
- `get_reactions` - 프로토타입 반응 조회
- `set_default_connector` - 기본 연결선 스타일 설정
- `create_connections` - FigJam 연결선 생성

**7️⃣ figma-elements** (3개 도구)
- `create_rectangle` - 새 직사각형 생성
- `create_frame` - 새 프레임 생성
- `create_text` - 새 텍스트 생성

**8️⃣ figma-export** (1개 도구)
- `export_node_as_image` - 노드를 이미지로 내보내기

**요약**: 총 8개 스킬, 39개 도구, 모두 동일 우선순위

---

## 📐 Section 3: Plugin 래핑 구조

### 최종 디렉토리 구조

```
figma-mcp-integration-plugin/
├── plugin.json                          # 플러그인 메타데이터
├── SKILL.md                             # 플러그인 상위 설명
├── skills/                              # 8개 스킬 디렉토리
│   ├── figma-document/
│   │   ├── SKILL.md                     # 각 스킬 명세
│   │   └── references/
│   │       ├── commands.md
│   │       ├── examples.md
│   │       └── schema.md
│   ├── figma-text/SKILL.md
│   ├── figma-layout/SKILL.md
│   ├── figma-styling/SKILL.md
│   ├── figma-components/SKILL.md
│   ├── figma-annotations/SKILL.md
│   ├── figma-elements/SKILL.md
│   └── figma-export/SKILL.md
└── scripts/                             # 🔑 공유 스크립트
    └── figma_client.py                  # 모든 스킬이 접근 가능!
```

### Plugin 작동 방식

**1️⃣ 사용자 설치**
```bash
# Claude Code에서 플러그인 설치
claude code install figma-mcp-integration-plugin
```

**2️⃣ 플러그인 로드**
- `.claude/plugins/figma-mcp-integration-plugin/` 에 설치
- 플러그인 내 모든 스킬과 스크립트 자동 로드

**3️⃣ 각 스킬에서 공유 스크립트 호출**
```python
# figma-document/SKILL.md에서
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

result = send_command("get_document_info")
```

### plugin.json 구조

```json
{
  "name": "figma-mcp-integration",
  "version": "1.0.0",
  "description": "MCP 서버 제거 후 직접 WebSocket 통신으로 Figma와 통합",
  "author": "Your Team",
  "skills": [
    "figma-document",
    "figma-text",
    "figma-layout",
    "figma-styling",
    "figma-components",
    "figma-annotations",
    "figma-elements",
    "figma-export"
  ]
}
```

### 장점

- ✅ **진정한 공유**: figma_client.py 1개 유지 (8개 스킬이 동일 파일 사용)
- ✅ **배포 간단**: 플러그인 1개 설치 (8개 스킬 + 공유 스크립트 함께)
- ✅ **유지보수 용이**: figma_client.py 수정 시 모든 스킬에 자동 반영
- ✅ **공식 지원**: Claude Code의 기본 Plugin 메커니즘 사용

---

## 📐 Section 4: 각 스킬의 내용 구조 (SKILL.md)

### 각 스킬의 기본 구조

```
figma-{category}/
├── SKILL.md                    # 필수: 스킬 명세
├── references/                 # 참조 문서
│   ├── commands.md             # 지원하는 명령 목록
│   ├── examples.md             # 실제 사용 예제
│   └── schema.md               # 입력/출력 스키마
└── assets/                     # 선택: 템플릿, 예제 파일
    └── example_payload.json    # 실제 응답 예제
```

### SKILL.md 템플릿

```markdown
---
name: figma-document
description: Read Figma document structure, selections, and detailed node information
---

## Purpose
Retrieve detailed information from Figma documents including...

## When to Use
- Understanding document structure before modifications
- Getting current selection
- Finding specific nodes by ID or type

## Supported Commands
- get_document_info
- get_selection
- read_my_design
- get_node_info
- get_nodes_info
- set_focus
- set_selections

## Quick Start
[figma_client.py 사용 예제]

## Examples
[실제 사용 사례 3-4개]

## Connection Requirements
- WebSocket server running on localhost:3055
- Figma plugin active

## Error Handling
[일반적인 에러 및 해결법]
```

### 8개 스킬의 메타데이터 (자동 발견용)

| 스킬 | 이름 | 설명 |
|------|------|------|
| 1 | figma-document | Read Figma document structure, selections, and detailed node information |
| 2 | figma-text | Scan, read, and update text content in Figma designs at scale |
| 3 | figma-layout | Manage auto-layout, spacing, alignment, and node positioning |
| 4 | figma-styling | Apply colors, strokes, corner radius, and visual styling |
| 5 | figma-components | Create and manage component instances, overrides, and local styles |
| 6 | figma-annotations | Create annotations, manage reactions, and visualize prototype flows |
| 7 | figma-elements | Create new rectangles, frames, and text elements |
| 8 | figma-export | Export design nodes as images in multiple formats |

### 핵심 설계 원칙

**모든 스킬이 공통으로 따르는 패턴**:
1. SKILL.md - 사용자 대면 문서
2. references/commands.md - 명령 상세 정보
3. references/examples.md - 실제 사용 사례
4. references/schema.md - 기술 명세
5. assets/example_payload.json - 실제 응답 예제

이 표준화로 모든 스킬이 **일관된 경험** 제공합니다.

---

## 📐 Section 5: WebSocket 통신 프로토콜

### figma_client.py의 통신 흐름

**1️⃣ 초기 연결 및 채널 참여**

```json
// 요청
{
  "type": "join",
  "channel": "default"
}

// 응답
{
  "type": "system",
  "message": "Joined channel: default",
  "channel": "default"
}
```

**2️⃣ 명령 전송 및 응답 대기**

```python
result = figma_client.send_command(
    command="get_document_info",
    params={},
    timeout=30
)
```

**내부 메시지 흐름**:
```json
// 요청
{
  "type": "message",
  "channel": "default",
  "id": "uuid-12345",
  "message": {
    "command": "get_document_info",
    "params": {}
  }
}

// 응답 (Figma 플러그인에서)
{
  "type": "broadcast",
  "id": "uuid-12345",
  "result": {
    "pages": [...],
    "root": {...}
  }
}
```

### figma_client.py API

모든 스킬이 사용하는 공용 인터페이스:

```python
# 초기화 (선택적 - 자동 연결)
client = FigmaClient(
    server_url="localhost:3055",
    channel="default",
    timeout=30
)

# 명령 실행 (가장 자주 사용)
result = client.send_command(
    command="get_document_info",
    params={}
)
# → dict 반환

# 연결 확인
is_connected = client.is_connected()

# 연결 해제
client.disconnect()

# 재연결
client.reconnect()
```

### 에러 처리

| 에러 상황 | 감지 방법 | 처리 |
|---------|---------|------|
| 연결 실패 | WebSocket 연결 예외 | 재시도 3회, 상세 에러 메시지 |
| 응답 타임아웃 | 30초 초과 응답 없음 | TimeoutError 발생, 명령 취소 |
| Figma 플러그인 에러 | response.error 필드 존재 | 플러그인 에러 메시지 반환 |
| 잘못된 명령 | 플러그인에서 예외 | "Unknown command" 에러 |
| 연결 끊김 | 응답 대기 중 연결 끊김 | ConnectionError 발생 |

---

## 📐 Section 6: 에러 처리 및 검증

### 일반적인 에러 시나리오 및 해결책

**시나리오 1: WebSocket 서버 미실행**
```
에러: "Connection refused: localhost:3055"

해결:
1. WebSocket 서버 시작: bun socket
2. 포트 3055 확인: lsof -i :3055
3. 방화벽 확인

Claude 지시: 사용자에게 WebSocket 서버 시작 메시지 표시
```

**시나리오 2: Figma 플러그인 미실행**
```
에러: "Timeout: No response from Figma plugin (30s)"

해결:
1. Figma 열기
2. Figma 플러그인 실행
3. 채널 참여 (join_channel)

Claude 지시: "Figma 플러그인을 실행해주세요" 메시지 표시
```

**시나리오 3: 잘못된 파라미터**
```
에러: "Invalid parameter: nodeId must be a string"

해결:
Claude 자동 수정:
1. 파라미터 검증
2. 타입 변환
3. 재시도
```

**시나리오 4: 대용량 데이터 (scan_text_nodes)**
```
경고: "Processing large design (5000+ text nodes)"

처리:
1. 청킹 파라미터 자동 설정
2. 진행 상황 표시 (10%, 20%, ...)
3. 메모리 모니터링
4. 예상 시간 표시
```

### 검증 체크리스트 (모든 스킬 실행 후)

```
✅ 연결 확인
  - WebSocket 연결 성공
  - Figma 플러그인 응답
  - 채널 참여 확인

✅ 명령 실행 확인
  - 정확한 명령명 전송
  - 파라미터 형식 정확
  - 응답 타입 확인

✅ 데이터 검증
  - 반환 데이터 구조 확인
  - 빈 응답 처리
  - 에러 응답 감지

✅ 리소스 정리
  - WebSocket 연결 해제
  - 로그 파일 기록
  - 임시 파일 정소
```

### 재시도 로직

**자동 재시도 정책**:

| 에러 | 재시도 횟수 | 대기 시간 | 정책 |
|------|-----------|---------|------|
| 연결 실패 | 3회 | 1초, 2초, 4초 (지수) | 자동 |
| 타임아웃 | 1회 | 30초 | 자동 (연장) |
| 잘못된 파라미터 | 0회 | - | 실패 (사용자 수정) |
| Figma 플러그인 에러 | 1회 | 2초 | 조건부 |

### 로깅 수준

```
DEBUG: WebSocket 메시지 전문, 파라미터 상세
INFO: 명령 시작, 완료, 진행 상황
WARN: 느린 응답, 부분 실패
ERROR: 연결 실패, 타임아웃, 크리티컬 에러
```

로그 위치: `~/.claude/figma_client.log`

---

## 🚀 다음 단계

### Phase 1: 상세 구현 계획 (writing-plans)
- 각 스킬별 상세 Task 정의
- figma_client.py 구현 명세
- 테스트 계획

### Phase 2: 스킬 개발 (writing-skills)
- figma_client.py 개발
- 8개 스킬 개발 (병렬 진행 가능)
- 각 스킬 테스트

### Phase 3: 통합 및 배포
- Plugin으로 패키징
- 전체 테스트
- 팀 배포

---

## 📝 설계 승인

- **설계자**: Claude (brainstorming 스킬)
- **검증 일자**: 2025-12-15
- **상태**: ✅ 완료 및 승인
- **다음 단계**: writing-plans로 상세 구현 계획 작성

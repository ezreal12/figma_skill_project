# 🎨 Figma MCP Integration Plugin

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/yourusername/figma-mcp-integration-plugin)
[![Python](https://img.shields.io/badge/python-3.9+-green.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-orange.svg)](./LICENSE)
[![WebSocket](https://img.shields.io/badge/websocket-ready-brightgreen.svg)](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)

Claude Code 스킬을 통해 Figma 디자인 도구와 직접 통합하는 강력한 플러그인입니다. WebSocket 기반 실시간 통신으로 39개의 Figma API를 완전히 커버하며, MCP 서버 없이 간단하고 빠르게 작동합니다.

---

## 📚 목차

- [주요 특징](#주요-특징)
- [빠른 시작](#빠른-시작)
- [필수 요구사항](#필수-요구사항)
- [설치](#설치)
- [기본 사용법](#기본-사용법)
- [8개 스킬 소개](#8개-스킬-소개)
- [프로젝트 구조](#프로젝트-구조)
- [아키텍처](#아키텍처)
- [문서](#문서)
- [예제](#예제)
- [문제 해결](#문제-해결)
- [기여하기](#기여하기)
- [라이선스](#라이선스)
- [로드맵](#로드맵)

---

## 🚀 주요 특징

### **✅ 8개 독립 스킬 (모든 스킬 동일 우선순위)**
각 스킬은 특정 Figma 작업 영역을 담당하며, 독립적으로 실행 가능합니다.

### **✅ 39개 Figma 도구 완전 커버**
Figma Plugin API의 핵심 기능을 모두 지원합니다:
- 문서 구조 읽기 (7개 명령어)
- 텍스트 수정 (5개 명령어)
- 레이아웃 관리 (6개 명령어)
- 스타일 적용 (5개 명령어)
- 컴포넌트 작업 (5개 명령어)
- 주석 관리 (3개 명령어)
- 요소 생성 (5개 명령어)
- 이미지 내보내기 (3개 명령어)

### **✅ WebSocket 기반 직접 통신**
MCP 서버 없이 WebSocket을 통해 Figma 플러그인과 직접 통신합니다.
- **빠른 응답 속도** (평균 < 100ms)
- **실시간 피드백**
- **간단한 아키텍처**

### **✅ 공유 figma_client.py (코드 재사용)**
모든 스킬이 하나의 공통 클라이언트를 사용하여 코드 중복을 최소화합니다.

### **✅ 상세한 문서화 및 예제**
각 스킬마다 SKILL.md 파일에 사용법, 예제, FAQ가 포함되어 있습니다.

### **✅ 강력한 에러 처리**
커스텀 예외 클래스로 명확한 에러 메시지와 디버깅 정보를 제공합니다.

### **✅ 로깅 및 디버깅 지원**
모든 작업이 자동으로 로그 파일에 기록되어 문제 추적이 용이합니다.

### **✅ Python 3.9+ 지원**
최신 Python 타입 힌트와 표준 라이브러리를 활용합니다.

### **✅ 확장 가능한 구조**
새로운 스킬이나 명령어를 쉽게 추가할 수 있는 모듈형 설계입니다.

---

## 📸 데모

### 설치 예시
```bash
$ claude code install figma-mcp-integration
✓ Plugin installed successfully
✓ 8 skills registered
✓ WebSocket client configured

$ bun socket
[INFO] WebSocket server started on localhost:3055
[INFO] Waiting for connections...
```

### 사용 예시
```python
# Figma에서 현재 선택된 요소의 텍스트를 "Hello, World!"로 변경
from scripts.figma_client import FigmaClient

client = FigmaClient()
client.connect()
client.join_channel("default")

result = client.send_command("update_text", {
    "nodeId": "123:456",
    "characters": "Hello, World!"
})

print(f"✓ Text updated: {result['message']}")
```

---

## ⚡ 빠른 시작

3단계로 Figma 자동화를 시작하세요:

### 1. 플러그인 설치
```bash
claude code install figma-mcp-integration
```

### 2. WebSocket 서버 시작
```bash
bun socket
```

### 3. Figma에서 플러그인 실행
- Figma 데스크톱 앱 열기
- Plugins → Development → Figma MCP Bridge 실행
- 채널 입력 (기본값: `default`)
- "Join Channel" 클릭

이제 Claude Code에서 Figma를 제어할 수 있습니다!

---

## 📋 필수 요구사항

### 소프트웨어
- **Python 3.9 이상**
- **Figma 데스크톱 앱** (플러그인 설치용)
- **Bun** (WebSocket 서버 실행용)
- **Claude Code CLI**

### Python 패키지
```bash
pip install websocket-client==1.6.4
```

### 네트워크
- **WebSocket 서버**: `localhost:3055`
- **방화벽**: 로컬 포트 3055 허용

---

## 📦 설치

### 자동 설치 (권장)
```bash
claude code install figma-mcp-integration
```

### 수동 설치
```bash
# 1. 저장소 클론
git clone https://github.com/yourusername/figma-mcp-integration-plugin.git
cd figma-mcp-integration-plugin

# 2. Python 의존성 설치
pip install -r requirements.txt

# 3. 플러그인 등록
claude code plugins register .

# 4. 스킬 활성화
claude code skills enable figma-document
claude code skills enable figma-text
# ... (나머지 6개 스킬도 동일하게 활성화)
```

### WebSocket 서버 설치
```bash
# Bun 설치 (macOS/Linux)
curl -fsSL https://bun.sh/install | bash

# Windows
powershell -c "irm bun.sh/install.ps1 | iex"

# 서버 실행
bun socket
```

---

## 🎯 기본 사용법

### Python 스크립트에서 사용
```python
#!/usr/bin/env python3
from scripts.figma_client import FigmaClient

# 1. 클라이언트 생성
client = FigmaClient(
    server_url="localhost:3055",
    channel="default",
    timeout=30
)

# 2. 연결 및 채널 참여
if not client.connect():
    print("❌ Connection failed")
    exit(1)

if not client.join_channel():
    print("❌ Channel join failed")
    exit(1)

# 3. 명령 실행
try:
    # 현재 선택된 요소 가져오기
    selection = client.send_command("get_selection")
    print(f"Selected nodes: {selection['data']}")

    # 텍스트 업데이트
    result = client.send_command("update_text", {
        "nodeId": "123:456",
        "characters": "New text content"
    })
    print(f"✓ {result['message']}")

except Exception as e:
    print(f"❌ Error: {e}")
finally:
    # 4. 연결 종료
    client.disconnect()
```

### Claude Code 스킬에서 사용
```bash
# 스킬 호출 예시
claude code skill run figma-document \
  --command get_selection \
  --channel default
```

---

## 🛠️ 8개 스킬 소개

각 스킬은 특정 Figma 작업 영역을 담당하며, 독립적으로 실행 가능합니다.

| 스킬 이름 | 담당 영역 | 주요 명령어 (개수) | 사용 사례 |
|----------|----------|------------------|----------|
| **figma-document** | 문서 구조 읽기 | 7개 | 문서 정보, 선택 요소 조회, 노드 정보 |
| **figma-text** | 텍스트 수정 | 5개 | 텍스트 변경, 폰트 설정, 스타일 적용 |
| **figma-layout** | 레이아웃 관리 | 6개 | 위치/크기 조정, Auto Layout, 정렬 |
| **figma-styling** | 스타일 적용 | 5개 | 색상, 테두리, 그림자, 효과 적용 |
| **figma-components** | 컴포넌트 작업 | 5개 | 컴포넌트 생성/복제, 인스턴스 관리 |
| **figma-annotations** | 주석 관리 | 3개 | 주석 생성, 수정, 삭제 |
| **figma-elements** | 요소 생성 | 5개 | 사각형, 원, 프레임, 텍스트 생성 |
| **figma-export** | 이미지 내보내기 | 3개 | PNG, JPG, SVG 내보내기 |

### 스킬 상세 문서
각 스킬의 자세한 사용법은 다음 파일을 참조하세요:
- [figma-document](./skills/figma-document/SKILL.md)
- [figma-text](./skills/figma-text/SKILL.md)
- [figma-layout](./skills/figma-layout/SKILL.md)
- [figma-styling](./skills/figma-styling/SKILL.md)
- [figma-components](./skills/figma-components/SKILL.md)
- [figma-annotations](./skills/figma-annotations/SKILL.md)
- [figma-elements](./skills/figma-elements/SKILL.md)
- [figma-export](./skills/figma-export/SKILL.md)

---

## 📁 프로젝트 구조

```
figma-mcp-integration-plugin/
├── plugin.json                    # 플러그인 메타데이터 (버전, 의존성)
├── README.md                      # 이 파일 (프로젝트 전체 개요)
├── LICENSE                        # MIT 라이선스
├── requirements.txt               # Python 의존성 목록
│
├── scripts/                       # 공유 Python 스크립트
│   ├── figma_client.py            # WebSocket 클라이언트 (핵심 로직)
│   ├── errors.py                  # 커스텀 예외 클래스
│   └── tests/
│       └── test_figma_client.py   # 단위 테스트
│
├── skills/                        # 8개 독립 스킬
│   ├── figma-document/
│   │   ├── SKILL.md               # 스킬 설명 및 사용법
│   │   └── skill.py               # 스킬 실행 스크립트
│   ├── figma-text/
│   │   ├── SKILL.md
│   │   └── skill.py
│   ├── figma-layout/
│   │   ├── SKILL.md
│   │   └── skill.py
│   ├── figma-styling/
│   │   ├── SKILL.md
│   │   └── skill.py
│   ├── figma-components/
│   │   ├── SKILL.md
│   │   └── skill.py
│   ├── figma-annotations/
│   │   ├── SKILL.md
│   │   └── skill.py
│   ├── figma-elements/
│   │   ├── SKILL.md
│   │   └── skill.py
│   └── figma-export/
│       ├── SKILL.md
│       └── skill.py
│
└── docs/                          # 추가 문서
    ├── INSTALLATION.md            # 설치 가이드 (상세)
    ├── API_REFERENCE.md           # API 레퍼런스
    ├── EXAMPLES.md                # 실전 예제 모음
    └── TROUBLESHOOTING.md         # 문제 해결 가이드
```

---

## 🏗️ 아키텍처

### 통신 흐름

```
┌─────────────────┐                  ┌──────────────────┐                  ┌─────────────────┐
│                 │                  │                  │                  │                 │
│  Claude Code    │  ─────(1)────▶  │  WebSocket       │  ─────(2)────▶  │  Figma Plugin   │
│  (Python Skill) │                  │  Server          │                  │  (JavaScript)   │
│                 │                  │  (Bun/Node.js)   │                  │                 │
│                 │  ◀────(4)─────   │                  │  ◀────(3)─────   │                 │
└─────────────────┘                  └──────────────────┘                  └─────────────────┘
       ▲                                      │                                      │
       │                                      │                                      │
       └──────────────────(5)─────────────────┘                                      │
                                                                                     │
                                                              ┌──────────────────────▼─┐
                                                              │  Figma Document        │
                                                              │  (Design File)         │
                                                              └────────────────────────┘
```

**단계별 설명:**
1. Claude Code 스킬이 `figma_client.py`를 통해 WebSocket 메시지 전송
2. WebSocket 서버가 채널을 통해 Figma 플러그인에 메시지 전달
3. Figma 플러그인이 Figma API를 호출하여 작업 수행
4. 결과를 WebSocket 서버로 반환
5. Claude Code 스킬이 결과를 받아 처리

### 핵심 컴포넌트

#### 1. **FigmaClient (figma_client.py)**
WebSocket 통신을 담당하는 핵심 클래스입니다.

**주요 메서드:**
- `connect()` - WebSocket 서버 연결
- `join_channel(channel)` - 특정 채널 참여
- `send_command(command, params)` - Figma 명령 실행
- `disconnect()` - 연결 종료

#### 2. **커스텀 예외 (errors.py)**
명확한 에러 처리를 위한 예외 클래스들입니다.

```python
FigmaClientError           # 기본 예외
├── ConnectionError        # WebSocket 연결 실패
├── ChannelJoinError       # 채널 참여 실패
├── CommandExecutionError  # 명령 실행 오류
└── CommandTimeoutError    # 타임아웃
```

#### 3. **스킬 (skills/*/skill.py)**
각 스킬은 독립적으로 실행 가능하며, `FigmaClient`를 임포트하여 사용합니다.

---

## 📖 문서

### 상세 가이드
- **[사용자 가이드](./USAGE_GUIDE.md)** - 완전한 사용자 가이드 (8개 스킬, 39개 명령어, 실전 예제)
- **[설치 가이드](./docs/INSTALLATION.md)** - 단계별 설치 방법
- **[API 레퍼런스](./docs/API_REFERENCE.md)** - 모든 명령어 상세 설명
- **[예제 모음](./docs/EXAMPLES.md)** - 실전 사용 예제
- **[문제 해결](./docs/TROUBLESHOOTING.md)** - FAQ 및 해결책

### 외부 자료
- [Figma Plugin API 공식 문서](https://www.figma.com/plugin-docs/)
- [WebSocket Protocol RFC 6455](https://datatracker.ietf.org/doc/html/rfc6455)
- [Claude Code 공식 문서](https://docs.anthropic.com/claude-code)

---

## 💡 예제

### 예제 1: 선택된 요소의 텍스트 일괄 변경
```python
from scripts.figma_client import FigmaClient

client = FigmaClient()
client.connect()
client.join_channel("default")

# 선택된 요소 가져오기
selection = client.send_command("get_selection")

# 각 텍스트 노드 변경
for node in selection['data']:
    if node['type'] == 'TEXT':
        client.send_command("update_text", {
            "nodeId": node['id'],
            "characters": f"Updated: {node['name']}"
        })

client.disconnect()
```

### 예제 2: 자동 컴포넌트 생성
```python
from scripts.figma_client import FigmaClient

client = FigmaClient()
client.connect()
client.join_channel("default")

# 버튼 컴포넌트 생성
button = client.send_command("create_rectangle", {
    "x": 0, "y": 0, "width": 120, "height": 40
})

# 스타일 적용
client.send_command("set_fills", {
    "nodeId": button['data']['id'],
    "fills": [{"type": "SOLID", "color": {"r": 0.2, "g": 0.5, "b": 1.0}}]
})

# 텍스트 추가
text = client.send_command("create_text", {
    "x": 10, "y": 10, "characters": "Click Me"
})

# 컴포넌트로 변환
client.send_command("create_component", {
    "nodeIds": [button['data']['id'], text['data']['id']]
})

client.disconnect()
```

### 예제 3: 디자인 자동 내보내기
```python
from scripts.figma_client import FigmaClient
import base64

client = FigmaClient()
client.connect()
client.join_channel("default")

# 선택된 요소를 PNG로 내보내기
result = client.send_command("export_png", {
    "nodeId": "123:456",
    "scale": 2.0
})

# Base64 디코딩 및 파일 저장
image_data = base64.b64decode(result['data']['bytes'])
with open("exported_design.png", "wb") as f:
    f.write(image_data)

print("✓ Design exported successfully")
client.disconnect()
```

더 많은 예제는 [EXAMPLES.md](./docs/EXAMPLES.md)를 참조하세요.

---

## 🔧 문제 해결

### 자주 발생하는 문제 (FAQ)

#### ❌ "Connection refused: localhost:3055"
**원인:** WebSocket 서버가 실행되지 않음

**해결:**
```bash
bun socket
```

#### ❌ "Timeout: No response from Figma plugin"
**원인:** Figma 플러그인이 실행되지 않았거나 채널이 일치하지 않음

**해결:**
1. Figma에서 플러그인 실행 확인
2. 채널 이름 일치 여부 확인 (기본값: `default`)
3. Figma 콘솔에서 에러 메시지 확인 (Plugins → Development → Open Console)

#### ❌ "Unknown command: xyz"
**원인:** 존재하지 않는 명령어 호출

**해결:**
- [API_REFERENCE.md](./docs/API_REFERENCE.md)에서 올바른 명령어 확인
- 명령어 철자 및 대소문자 확인

#### ❌ "Node not found: 123:456"
**원인:** 지정한 노드 ID가 존재하지 않음

**해결:**
```python
# 노드 ID 확인 방법
selection = client.send_command("get_selection")
print(selection['data'])  # 현재 선택된 노드의 ID 확인
```

#### ❌ "WebSocket connection closed unexpectedly"
**원인:** 네트워크 불안정 또는 서버 재시작

**해결:**
```python
# 자동 재연결 로직
def safe_connect(client, max_retries=3):
    for i in range(max_retries):
        if client.connect():
            return True
        time.sleep(2)
    return False
```

#### ⚠️ 성능 문제 (느린 응답)
**원인:** 대량의 데이터 처리 또는 복잡한 노드 구조

**해결:**
- `timeout` 값을 늘림 (기본 30초 → 60초)
- 명령어를 작은 단위로 분할
- `get_nodes_info` 대신 `get_node_info` 사용 (단일 노드만 조회)

더 많은 문제 해결 방법은 [TROUBLESHOOTING.md](./docs/TROUBLESHOOTING.md)를 참조하세요.

---

## 🤝 기여하기

이 프로젝트에 기여해주셔서 감사합니다!

### 버그 제보
GitHub Issues에서 버그를 제보해주세요:
- 예상 동작과 실제 동작 설명
- 재현 단계
- 에러 메시지 및 로그 파일 첨부
- 환경 정보 (OS, Python 버전, Figma 버전)

### Pull Request 환영
다음 영역에 기여할 수 있습니다:
- 새로운 스킬 추가
- 버그 수정
- 문서 개선
- 테스트 커버리지 향상
- 성능 최적화

### 기여 가이드라인
1. Fork 및 브랜치 생성 (`git checkout -b feature/amazing-feature`)
2. 변경 사항 커밋 (`git commit -m 'Add amazing feature'`)
3. 브랜치 푸시 (`git push origin feature/amazing-feature`)
4. Pull Request 생성

### 코드 스타일
- Python: PEP 8 준수
- 타입 힌트 사용 (Python 3.9+)
- Docstring 작성 (Google 스타일)
- 테스트 코드 포함 (pytest)

---

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 [LICENSE](./LICENSE) 파일을 참조하세요.

```
MIT License

Copyright (c) 2025 Your Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

---

## 🗺️ 로드맵

### 버전 1.1 (예정)
- [ ] 비동기 WebSocket 지원 (asyncio)
- [ ] 배치 명령 실행 (여러 명령을 한 번에)
- [ ] 캐싱 기능 (반복 조회 최적화)
- [ ] GUI 도구 (WebSocket 서버 관리)

### 버전 1.2 (예정)
- [ ] TypeScript 타입 정의 (.d.ts)
- [ ] REST API 엔드포인트 (WebSocket 대안)
- [ ] Docker 컨테이너 지원
- [ ] CI/CD 파이프라인

### 버전 2.0 (장기)
- [ ] Figma Variables API 지원
- [ ] Figma Dev Mode 통합
- [ ] 멀티 채널 동시 관리
- [ ] 플러그인 마켓플레이스 등록

---

## 📞 지원 및 연락처

- **이슈 트래커:** [GitHub Issues](https://github.com/yourusername/figma-mcp-integration-plugin/issues)
- **토론:** [GitHub Discussions](https://github.com/yourusername/figma-mcp-integration-plugin/discussions)
- **이메일:** support@yourteam.com
- **문서:** [온라인 문서](https://yourteam.github.io/figma-mcp-integration-plugin/)

---

## 🙏 감사의 말

이 프로젝트는 다음 기술들 덕분에 가능했습니다:
- [Figma Plugin API](https://www.figma.com/plugin-docs/)
- [WebSocket Protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [Claude Code](https://www.anthropic.com/claude)
- [Python websocket-client](https://github.com/websocket-client/websocket-client)
- [Bun Runtime](https://bun.sh/)

그리고 이 프로젝트에 기여해주신 모든 분들께 감사드립니다.

---

<div align="center">

**Made with ❤️ by Your Team**

[⬆ 맨 위로 돌아가기](#-figma-mcp-integration-plugin)

</div>

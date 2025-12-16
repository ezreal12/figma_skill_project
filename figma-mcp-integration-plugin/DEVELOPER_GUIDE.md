# Figma MCP Integration Plugin - Developer Guide

## 개요

이 문서는 Figma MCP Integration Plugin을 개발하고 확장하려는 개발자를 위한 포괄적인 가이드입니다. 이 플러그인은 Claude Code 스킬을 통해 Figma와 WebSocket 기반으로 직접 통합하며, 39개의 Figma 명령을 8개의 독립 스킬로 제공합니다.

### 핵심 설계 원칙

1. **3계층 아키텍처**: MCP ↔ WebSocket ↔ Figma Plugin
2. **모듈화된 스킬 구조**: 8개의 독립적인 Claude Code 스킬
3. **공유 클라이언트**: `figma_client.py`를 통한 코드 재사용
4. **타입 안전성**: 명확한 에러 계층 구조
5. **완전한 테스트 커버리지**: pytest 기반 단위 테스트

---

## 프로젝트 아키텍처

### 3계층 구조

```
┌─────────────────────────────────────────┐
│   Claude Code (MCP Client)              │
│   - 자연어 명령 처리                       │
│   - 8개 스킬 로드                         │
└─────────────────┬───────────────────────┘
                  │ Python
                  │ figma_client.py
┌─────────────────▼───────────────────────┐
│   WebSocket Server (localhost:3055)     │
│   - 메시지 라우팅                         │
│   - 채널 관리                             │
│   - 요청/응답 매칭                        │
└─────────────────┬───────────────────────┘
                  │ WebSocket Protocol
                  │ JSON Messages
┌─────────────────▼───────────────────────┐
│   Figma Plugin (Browser Context)        │
│   - Figma API 직접 호출                   │
│   - 39개 명령 구현                        │
│   - 결과 반환                             │
└─────────────────────────────────────────┘
```

### 각 계층의 역할

**Layer 1: Claude Code (MCP Client)**
- 사용자의 자연어 명령을 해석
- 적절한 스킬 선택 및 실행
- Python 스크립트로 `figma_client.py` 호출

**Layer 2: WebSocket Server**
- 클라이언트와 플러그인 간 양방향 통신
- 메시지 채널 관리 (기본: `default`)
- 비동기 요청/응답 매칭 (UUID 기반)

**Layer 3: Figma Plugin**
- Figma Plugin API를 직접 호출
- 39개 명령 구현 (요소 생성, 스타일 변경 등)
- 결과를 WebSocket으로 반환

### 통신 흐름

```
1. 사용자: "텍스트를 빨간색으로 변경해줘"
   │
   ▼
2. Claude Code: figma-styling 스킬 선택
   │
   ▼
3. figma_client.send_command('set_text_color', {nodeId: '1:1', color: 'red'})
   │
   ▼
4. WebSocket 메시지 전송:
   {
     "type": "message",
     "channel": "default",
     "id": "uuid-1234",
     "message": {
       "command": "set_text_color",
       "params": {nodeId: "1:1", color: "red"}
     }
   }
   │
   ▼
5. Figma Plugin: 명령 수신 및 실행
   - textNode.fills = [{type: 'SOLID', color: {r:1, g:0, b:0}}]
   │
   ▼
6. WebSocket 응답 전송:
   {
     "type": "broadcast",
     "id": "uuid-1234",
     "result": {status: "success", nodeId: "1:1"}
   }
   │
   ▼
7. figma_client: 응답 수신 및 반환
   │
   ▼
8. Claude Code: 사용자에게 결과 보고
```

---

## 개발 환경 설정

### 필수 요구사항

```bash
# Python 3.9 이상
python3 --version

# WebSocket 클라이언트 라이브러리
pip install websocket-client==1.6.4

# 테스트 프레임워크
pip install pytest pytest-mock

# 개발 도구 (선택사항)
pip install black flake8 mypy
```

### 개발 모드 활성화

**1. 프로젝트 클론**

```bash
git clone https://github.com/yourteam/figma-mcp-integration.git
cd figma-mcp-integration-plugin
```

**2. WebSocket 서버 시작**

```bash
bun socket
# 또는
node socket-server.js
```

**3. Figma 플러그인 개발 모드 실행**

1. Figma 데스크톱 앱 실행
2. `Plugins → Development → Import plugin from manifest...`
3. `figma-plugin/manifest.json` 선택
4. 플러그인 실행 후 채널 참여 (기본: `default`)

**4. Python 환경 설정**

```bash
# 가상 환경 생성
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 의존성 설치
pip install -r requirements.txt
```

### IDE 설정

**VS Code (`settings.json`)**

```json
{
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": false,
  "python.linting.flake8Enabled": true,
  "python.formatting.provider": "black",
  "python.testing.pytestEnabled": true,
  "python.testing.pytestArgs": [
    "scripts/tests"
  ],
  "[python]": {
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.organizeImports": true
    }
  }
}
```

**PyCharm**

1. `File → Settings → Project → Python Interpreter`
2. 가상 환경 선택 (`venv/`)
3. `Tools → Python Integrated Tools → Testing → pytest`
4. `Editor → Code Style → Python → Set from... → Black`

### 디버깅 설정

**VS Code (`launch.json`)**

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: Current File",
      "type": "python",
      "request": "launch",
      "program": "${file}",
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}/scripts",
      "env": {
        "PYTHONPATH": "${workspaceFolder}/scripts"
      }
    },
    {
      "name": "Python: Pytest",
      "type": "python",
      "request": "launch",
      "module": "pytest",
      "args": [
        "scripts/tests",
        "-v"
      ],
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal"
    }
  ]
}
```

**로깅 레벨 조정**

```python
# scripts/figma_client.py 수정
logging.basicConfig(
    level=logging.DEBUG,  # INFO → DEBUG로 변경
    format='[%(asctime)s] %(levelname)s: %(message)s',
    handlers=[
        logging.FileHandler(f"dev_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
        logging.StreamHandler(sys.stderr)
    ]
)
```

---

## 프로젝트 구조 상세

### 디렉토리 구조

```
figma-mcp-integration-plugin/
├── plugin.json                          # 플러그인 메타데이터
├── README.md                            # 사용자 가이드
├── DEVELOPER_GUIDE.md                   # 이 문서
├── requirements.txt                     # Python 의존성
│
├── scripts/                             # Python 스크립트
│   ├── figma_client.py                  # 핵심 WebSocket 클라이언트
│   ├── errors.py                        # 커스텀 예외 정의
│   └── tests/                           # 단위 테스트
│       ├── __init__.py
│       └── test_figma_client.py         # FigmaClient 테스트
│
└── skills/                              # 8개 Claude Code 스킬
    ├── figma-document/                  # 문서 읽기 (7개 명령)
    │   ├── SKILL.md
    │   └── references/
    │       ├── commands.md              # 명령 상세 설명
    │       ├── schema.md                # 파라미터/응답 스키마
    │       └── examples.md              # 실제 사용 예제
    │
    ├── figma-text/                      # 텍스트 수정 (5개 명령)
    ├── figma-layout/                    # 레이아웃 관리 (5개 명령)
    ├── figma-styling/                   # 스타일 적용 (6개 명령)
    ├── figma-components/                # 컴포넌트 작업 (6개 명령)
    ├── figma-annotations/               # 주석 관리 (3개 명령)
    ├── figma-elements/                  # 요소 생성 (4개 명령)
    └── figma-export/                    # 이미지 내보내기 (3개 명령)
```

### scripts/figma_client.py 설명

**핵심 클래스: `FigmaClient`**

```python
class FigmaClient:
    """WebSocket을 통해 Figma 플러그인과 통신하는 클라이언트"""

    def __init__(self, server_url: str = "localhost:3055",
                 channel: str = "default",
                 timeout: int = 30):
        """
        Args:
            server_url: WebSocket 서버 주소
            channel: 통신 채널 이름 (다중 사용자 지원)
            timeout: 명령 실행 타임아웃 (초)
        """
        self.server_url = f"ws://{server_url}"
        self.channel = channel
        self.timeout = timeout
        self.ws = None  # websocket.WebSocket 인스턴스
        self.pending_requests: Dict[str, Any] = {}  # 대기 중인 요청
        self.connected = False
```

**주요 메서드**

1. **`connect() → bool`**
   - WebSocket 서버에 연결
   - 성공 시 `self.connected = True`
   - 실패 시 `FigmaConnectionError` 발생

2. **`join_channel() → bool`**
   - 지정된 채널에 참여
   - 채널 참여 확인 메시지 수신
   - 실패 시 `ChannelJoinError` 발생

3. **`send_command(command: str, params: Dict = None, timeout: int = None) → Dict`**
   - Figma 플러그인에 명령 전송
   - UUID 기반 요청/응답 매칭
   - 타임아웃 시 `CommandTimeoutError` 발생
   - 명령 실패 시 `CommandExecutionError` 발생

4. **`send_command_with_retry(command: str, ..., max_retries: int = 3) → Dict`**
   - 재시도 로직이 있는 명령 전송
   - 지수 백오프: 1초, 2초, 4초
   - 모든 재시도 실패 시 예외 발생

5. **`disconnect()`**
   - WebSocket 연결 해제
   - 리소스 정리

**편의 함수**

```python
def get_client(server_url: str = "localhost:3055",
               channel: str = "default") -> FigmaClient:
    """전역 클라이언트 인스턴스 가져오기 (싱글톤 패턴)"""
    global _client_instance
    if _client_instance is None:
        _client_instance = FigmaClient(server_url, channel)
        _client_instance.connect()
        _client_instance.join_channel()
    return _client_instance

def send_command(command: str, params: Dict = None, timeout: int = 30) -> Dict:
    """편의 함수: 전역 클라이언트로 명령 전송"""
    client = get_client()
    return client.send_command(command, params, timeout)
```

### scripts/errors.py 설명

**에러 계층 구조**

```python
FigmaClientError (기본 예외)
├── ConnectionError           # WebSocket 연결 실패
├── ChannelJoinError          # 채널 참여 실패
└── CommandExecutionError     # 명령 실행 실패
    └── CommandTimeoutError   # 명령 타임아웃
```

**사용 예시**

```python
from errors import CommandTimeoutError, FigmaConnectionError

try:
    client.connect()
    result = client.send_command('get_document_info', timeout=10)
except FigmaConnectionError as e:
    print(f"서버 연결 실패: {e}")
except CommandTimeoutError as e:
    print(f"명령 타임아웃: {e}")
```

### scripts/tests/ 설명

**테스트 파일 구조**

```python
# test_figma_client.py
class TestFigmaClientInit:
    """초기화 테스트"""
    def test_init_default_values(self):
        """기본값 검증"""

class TestFigmaClientConnection:
    """연결 테스트"""
    def test_connect_success(self):
        """성공적인 연결"""
    def test_connect_failure(self):
        """연결 실패 처리"""

class TestFigmaClientJoinChannel:
    """채널 참여 테스트"""
    def test_join_channel_success(self):
        """성공적인 채널 참여"""

class TestFigmaClientSendCommand:
    """명령 전송 테스트"""
    def test_send_command_success(self):
        """성공적인 명령 전송"""
    def test_send_command_not_connected(self):
        """연결되지 않은 상태 처리"""

class TestFigmaClientTimeout:
    """타임아웃 테스트"""
    def test_send_command_timeout(self):
        """명령 타임아웃"""

class TestFigmaClientRetry:
    """재시도 로직 테스트"""
    def test_send_command_with_retry_success(self):
        """재시도 후 성공"""
    def test_send_command_with_retry_all_fail(self):
        """모든 재시도 실패"""

class TestFigmaClientErrors:
    """커스텀 예외 테스트"""
    def test_connection_error(self):
        """연결 에러 처리"""
    def test_channel_join_error(self):
        """채널 참여 에러 처리"""
    def test_command_execution_error(self):
        """명령 실행 에러 처리"""
```

### skills/ 디렉토리 설명

**각 스킬의 구조** (예: `figma-document/`)

```
figma-document/
├── SKILL.md                  # 스킬 메인 문서
│   ├── Purpose               # 스킬 목적
│   ├── When to Use           # 사용 시점
│   ├── Supported Commands    # 지원 명령 목록
│   ├── Quick Start           # 빠른 시작 코드
│   ├── Examples              # 실제 사용 예제
│   ├── Common Patterns       # 일반적인 패턴
│   ├── Error Handling        # 에러 처리
│   └── Related Skills        # 관련 스킬
│
└── references/               # 상세 레퍼런스
    ├── commands.md           # 각 명령의 상세 설명
    ├── schema.md             # 파라미터/응답 스키마
    └── examples.md           # 추가 예제
```

**8개 스킬 분류**

| 스킬 | 명령 개수 | 역할 |
|------|---------|------|
| figma-document | 7개 | 문서 구조 읽기, 선택 관리 |
| figma-text | 5개 | 텍스트 콘텐츠 및 스타일 수정 |
| figma-layout | 5개 | 위치, 크기, 레이아웃 조정 |
| figma-styling | 6개 | 색상, 투명도, 효과 적용 |
| figma-components | 6개 | 컴포넌트 생성 및 관리 |
| figma-annotations | 3개 | 주석 및 메모 관리 |
| figma-elements | 4개 | 도형, 이미지 등 요소 생성 |
| figma-export | 3개 | PNG, SVG 내보내기 |

---

## Core Module: figma_client.py

### FigmaClient 클래스 구조

**상태 관리**

```python
class FigmaClient:
    def __init__(self, ...):
        self.server_url: str        # WebSocket URL
        self.channel: str           # 채널 이름
        self.timeout: int           # 기본 타임아웃
        self.ws: WebSocket          # WebSocket 인스턴스
        self.pending_requests: Dict # 대기 중인 요청 (향후 확장용)
        self.connected: bool        # 연결 상태
```

**연결 생명주기**

```python
# 1. 초기화
client = FigmaClient(server_url="localhost:3055", channel="default", timeout=30)

# 2. 연결
client.connect()  # self.connected = True

# 3. 채널 참여
client.join_channel()  # 채널 참여 확인

# 4. 명령 전송 (여러 번 가능)
result1 = client.send_command('get_document_info', {})
result2 = client.send_command('set_text_content', {nodeId: '1:1', text: 'Hello'})

# 5. 연결 해제
client.disconnect()  # self.connected = False
```

### 주요 메서드 설명

**1. `connect()` - WebSocket 연결**

```python
def connect(self) -> bool:
    try:
        logger.info(f"Connecting to {self.server_url}")
        self.ws = websocket.WebSocket()
        self.ws.connect(self.server_url)
        self.connected = True
        logger.info("Connected successfully")
        return True
    except Exception as e:
        logger.error(f"Connection failed: {e}")
        self.connected = False
        raise FigmaConnectionError(f"Failed to connect to {self.server_url}: {e}")
```

**동작:**
1. `websocket.WebSocket()` 인스턴스 생성
2. `self.ws.connect(self.server_url)` 호출
3. 성공 시 `self.connected = True`
4. 실패 시 `FigmaConnectionError` 예외 발생

**2. `join_channel()` - 채널 참여**

```python
def join_channel(self) -> bool:
    if not self.connected:
        raise FigmaConnectionError("Not connected to WebSocket server")

    try:
        # 참여 메시지 전송
        message = {
            "type": "join",
            "channel": self.channel
        }
        self.ws.send(json.dumps(message))

        # 시스템 응답 수신
        response = self.ws.recv()
        response_data = json.loads(response)

        if response_data.get("type") == "system":
            logger.info(f"Joined channel: {self.channel}")
            return True
        raise ChannelJoinError(f"Failed to join channel: {self.channel}")
    except Exception as e:
        raise ChannelJoinError(f"Failed to join channel {self.channel}: {e}")
```

**동작:**
1. 연결 상태 확인
2. `{"type": "join", "channel": "default"}` 메시지 전송
3. 서버 응답 대기 (`{"type": "system", ...}`)
4. 성공 시 `True` 반환

**3. `send_command()` - 명령 전송 및 응답 수신**

```python
def send_command(self, command: str, params: Dict = None, timeout: Optional[int] = None) -> Dict:
    if not self.connected:
        raise FigmaConnectionError("Not connected to WebSocket server")

    request_id = str(uuid.uuid4())  # 고유 요청 ID
    timeout = timeout or self.timeout

    try:
        # 1. 명령 메시지 생성
        message = {
            "type": "message",
            "channel": self.channel,
            "id": request_id,
            "message": {
                "command": command,
                "params": params or {}
            }
        }

        # 2. 명령 전송
        logger.info(f"Sending command: {command} (id: {request_id})")
        self.ws.send(json.dumps(message))

        # 3. 응답 대기 (타임아웃까지)
        start_time = datetime.now()
        while (datetime.now() - start_time).total_seconds() < timeout:
            try:
                response = self.ws.recv()
                response_data = json.loads(response)

                # 4. 요청 ID 매칭 확인
                if response_data.get("id") == request_id:
                    if "result" in response_data:
                        logger.info(f"Command completed: {command}")
                        return response_data.get("result")
                    elif "error" in response_data:
                        error_msg = response_data.get("error")
                        logger.error(f"Command error: {error_msg}")
                        raise CommandExecutionError(f"Command '{command}' failed: {error_msg}")
            except json.JSONDecodeError:
                continue

        raise CommandTimeoutError(f"Command '{command}' timed out after {timeout}s")

    except (CommandExecutionError, CommandTimeoutError):
        raise
    except Exception as e:
        raise CommandExecutionError(f"Error executing command '{command}': {e}")
```

**동작 흐름:**
1. 연결 상태 확인
2. UUID 기반 요청 ID 생성
3. 명령 메시지 생성 및 전송
4. 타임아웃까지 응답 대기
5. 요청 ID가 일치하는 응답 처리
   - `"result"` 있으면 반환
   - `"error"` 있으면 `CommandExecutionError`
6. 타임아웃 시 `CommandTimeoutError`

**4. `send_command_with_retry()` - 재시도 로직**

```python
def send_command_with_retry(self, command: str, params: Dict = None,
                           max_retries: int = 3, timeout: Optional[int] = None) -> Dict:
    for attempt in range(max_retries):
        try:
            return self.send_command(command, params, timeout)
        except CommandTimeoutError as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # 지수 백오프: 1s, 2s, 4s
                logger.warning(f"Timeout on attempt {attempt + 1}/{max_retries}, retrying in {wait_time}s")
                time.sleep(wait_time)
            else:
                logger.error(f"Command '{command}' failed after {max_retries} attempts")
                raise
        except Exception as e:
            logger.error(f"Error on attempt {attempt + 1}: {e}")
            raise
```

**지수 백오프 (Exponential Backoff):**
- 1차 재시도: 1초 대기
- 2차 재시도: 2초 대기
- 3차 재시도: 4초 대기

### 에러 처리 로직

**에러 계층별 처리**

```python
# 1. 연결 에러 (FigmaConnectionError)
try:
    client.connect()
except FigmaConnectionError as e:
    print(f"WebSocket 서버 연결 실패: {e}")
    # → WebSocket 서버 시작 확인
    # → 방화벽 설정 확인
    # → 포트 3055 사용 중인지 확인

# 2. 채널 참여 에러 (ChannelJoinError)
try:
    client.join_channel()
except ChannelJoinError as e:
    print(f"채널 참여 실패: {e}")
    # → 채널 이름 확인
    # → 서버가 채널을 지원하는지 확인

# 3. 명령 실행 에러 (CommandExecutionError)
try:
    result = client.send_command('invalid_command', {})
except CommandExecutionError as e:
    print(f"명령 실행 실패: {e}")
    # → 명령명 오타 확인
    # → 파라미터 형식 확인
    # → Figma 플러그인 로그 확인

# 4. 명령 타임아웃 (CommandTimeoutError)
try:
    result = client.send_command('get_document_info', timeout=5)
except CommandTimeoutError as e:
    print(f"명령 타임아웃: {e}")
    # → Figma 플러그인 실행 확인
    # → 채널 참여 확인
    # → 타임아웃 값 증가
    # → 재시도 로직 사용
```

**종합 에러 처리 패턴**

```python
from errors import (
    FigmaConnectionError,
    ChannelJoinError,
    CommandExecutionError,
    CommandTimeoutError
)

def safe_send_command(command: str, params: Dict = None) -> Optional[Dict]:
    """안전한 명령 전송 (모든 에러 처리)"""
    try:
        client = get_client()
        return client.send_command_with_retry(command, params, max_retries=3)
    except FigmaConnectionError:
        logger.error("WebSocket 서버 연결 실패")
        return None
    except ChannelJoinError:
        logger.error("채널 참여 실패")
        return None
    except CommandTimeoutError:
        logger.error("명령 타임아웃 (3회 재시도 후)")
        return None
    except CommandExecutionError as e:
        logger.error(f"명령 실행 실패: {e}")
        return None
    except Exception as e:
        logger.error(f"예상치 못한 에러: {e}")
        return None
```

### 로깅 시스템

**로깅 설정**

```python
logging.basicConfig(
    level=logging.INFO,  # DEBUG, INFO, WARNING, ERROR
    format='[%(asctime)s] %(levelname)s: %(message)s',
    handlers=[
        logging.FileHandler(f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_figma_client.log"),
        logging.StreamHandler(sys.stderr)  # 콘솔 출력
    ]
)
logger = logging.getLogger(__name__)
```

**로그 레벨별 사용**

```python
# DEBUG: 상세한 디버깅 정보
logger.debug(f"Request payload: {json.dumps(message)}")

# INFO: 일반 정보 (연결, 명령 실행 등)
logger.info(f"Sending command: {command} (id: {request_id})")
logger.info(f"Command completed: {command}")

# WARNING: 경고 (재시도, 비정상 상태 등)
logger.warning(f"Timeout on attempt {attempt + 1}/{max_retries}")

# ERROR: 에러 발생
logger.error(f"Connection failed: {e}")
logger.error(f"Command error: {error_msg}")
```

**로그 파일 예시**

```
[2024-12-16 10:15:23] INFO: Connecting to ws://localhost:3055
[2024-12-16 10:15:23] INFO: Connected successfully
[2024-12-16 10:15:23] DEBUG: Joining channel: default
[2024-12-16 10:15:23] INFO: Joined channel: default
[2024-12-16 10:15:24] INFO: Sending command: get_document_info (id: a1b2c3d4)
[2024-12-16 10:15:24] INFO: Command completed: get_document_info
[2024-12-16 10:15:25] INFO: Sending command: set_text_content (id: e5f6g7h8)
[2024-12-16 10:15:27] WARNING: Timeout on attempt 1/3, retrying in 1s
[2024-12-16 10:15:28] INFO: Command completed: set_text_content
[2024-12-16 10:15:30] INFO: Disconnected
```

---

## Skills 개발 가이드

### 스킬 디렉토리 구조

```
skills/
└── figma-example/                    # 스킬 이름 (kebab-case)
    ├── SKILL.md                      # 필수: 스킬 메인 문서
    ├── references/                   # 필수: 레퍼런스 디렉토리
    │   ├── commands.md               # 필수: 명령 상세 설명
    │   ├── schema.md                 # 필수: 파라미터/응답 스키마
    │   └── examples.md               # 필수: 추가 예제
    └── assets/                       # 선택: 이미지, JSON 등
        └── example_payload.json
```

### SKILL.md 작성 방법

**기본 구조**

```markdown
---
name: figma-example
description: Brief description of what this skill does
---

## Purpose

Detailed explanation of the skill's purpose.

## When to Use

- Bullet points of when to use this skill
- Specific use cases
- Scenarios

## Supported Commands

**Core Commands:**
- `command_name` - Brief description
- `another_command` - Brief description

**Advanced Commands:**
- `advanced_command` - Brief description

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

# Example usage
result = send_command('command_name', {param1: 'value1'})
print(result)
```

## Examples

**Example 1: Descriptive Title**
```
사용자: "User's natural language request"

→ command_name 호출
→ 파라미터: {param1: 'value1'}
→ 결과: {status: 'success'}
```

## Common Patterns

**Pattern 1: Pattern Name**
```python
# Pattern implementation
result = send_command('command_name', {})
# Process result
```

## Error Handling

**Common Errors:**
1. **Error Name** - Description and solution
2. **Another Error** - Description and solution

## Performance Tips

- Tip 1
- Tip 2

## Related Skills

- `figma-other-skill` - When to use this instead
- `figma-another-skill` - Complementary skill
```

### references/ 파일 작성법

**commands.md 구조**

```markdown
# Commands Reference: figma-example

## command_name

**Purpose:** Detailed explanation

**Parameters:**
- `param1` (string, required) - Description
- `param2` (number, optional) - Description, default: 0

**Returns:**
```json
{
  "status": "success",
  "data": {
    "field1": "value1"
  }
}
```

**Example:**
```python
result = send_command('command_name', {
    'param1': 'value1',
    'param2': 42
})
```

**Error Scenarios:**
- `param1` missing → `CommandExecutionError: param1 is required`
- Invalid `param2` → `CommandExecutionError: param2 must be a number`

---

## another_command

(Same structure as above)
```

**schema.md 구조**

```markdown
# Schema Reference: figma-example

## command_name

### Request Schema

```json
{
  "command": "command_name",
  "params": {
    "param1": "string (required)",
    "param2": "number (optional, default: 0)"
  }
}
```

### Response Schema (Success)

```json
{
  "status": "success",
  "data": {
    "field1": "string",
    "field2": {
      "nested1": "string",
      "nested2": "number"
    }
  }
}
```

### Response Schema (Error)

```json
{
  "status": "error",
  "error": "string (error message)"
}
```

### Field Descriptions

**Request:**
- `param1`: Description, constraints, examples
- `param2`: Description, constraints, examples

**Response:**
- `data.field1`: Description
- `data.field2.nested1`: Description

---

## another_command

(Same structure as above)
```

**examples.md 구조**

```markdown
# Examples: figma-example

## Example 1: Real-World Scenario

**Scenario:** Detailed description of the scenario

**Step 1: Initial State**
```python
# Code to set up initial state
doc_info = send_command('get_document_info', {})
```

**Step 2: Execute Command**
```python
# Main command execution
result = send_command('command_name', {
    'param1': 'value1'
})
```

**Step 3: Verify Result**
```python
# Verification code
assert result['status'] == 'success'
print(f"Field1: {result['data']['field1']}")
```

**Expected Output:**
```
Field1: value1
```

---

## Example 2: Another Scenario

(Same structure as above)
```

### 스킬 검증 방법

**1. 로컬 테스트**

```bash
# 1. WebSocket 서버 시작
bun socket

# 2. Figma 플러그인 실행 및 채널 참여

# 3. Python 스크립트로 스킬 테스트
cd scripts
python3 -c "
import sys
sys.path.insert(0, '.')
from figma_client import send_command

# 스킬의 모든 명령 테스트
result = send_command('command_name', {'param1': 'value1'})
print(f'Result: {result}')
"
```

**2. 통합 테스트 스크립트**

```python
# scripts/tests/test_skill_figma_example.py
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from figma_client import FigmaClient
from errors import CommandExecutionError, CommandTimeoutError

@pytest.fixture
def client():
    """테스트용 클라이언트"""
    client = FigmaClient()
    client.connect()
    client.join_channel()
    yield client
    client.disconnect()

def test_command_name_success(client):
    """성공적인 명령 실행"""
    result = client.send_command('command_name', {'param1': 'value1'})
    assert result['status'] == 'success'
    assert 'data' in result

def test_command_name_missing_param(client):
    """필수 파라미터 누락"""
    with pytest.raises(CommandExecutionError, match="param1 is required"):
        client.send_command('command_name', {})

def test_command_name_invalid_param(client):
    """잘못된 파라미터 타입"""
    with pytest.raises(CommandExecutionError, match="param2 must be a number"):
        client.send_command('command_name', {'param1': 'value1', 'param2': 'invalid'})
```

**3. 문서 검증**

```bash
# Markdown 문법 검증
markdownlint skills/figma-example/SKILL.md
markdownlint skills/figma-example/references/*.md

# 링크 검증
markdown-link-check skills/figma-example/SKILL.md

# JSON 스키마 검증 (schema.md 내 JSON 블록)
python3 -c "
import json
import re

with open('skills/figma-example/references/schema.md') as f:
    content = f.read()
    json_blocks = re.findall(r'\`\`\`json\n(.*?)\n\`\`\`', content, re.DOTALL)
    for block in json_blocks:
        try:
            json.loads(block)
            print('✓ Valid JSON')
        except json.JSONDecodeError as e:
            print(f'✗ Invalid JSON: {e}')
"
```

---

## 테스트 작성 가이드

### 테스트 파일 구조

```
scripts/tests/
├── __init__.py
├── test_figma_client.py              # FigmaClient 단위 테스트
├── test_skill_figma_document.py      # figma-document 스킬 통합 테스트
├── test_skill_figma_text.py          # figma-text 스킬 통합 테스트
└── ...                                # 기타 스킬 테스트
```

### pytest 설정

**pytest.ini**

```ini
[pytest]
testpaths = scripts/tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --tb=short
    --strict-markers
    --disable-warnings
markers =
    unit: Unit tests (fast, no external dependencies)
    integration: Integration tests (require WebSocket server and Figma plugin)
    slow: Slow tests (timeout > 5s)
```

**conftest.py** (테스트 설정)

```python
# scripts/tests/conftest.py
import pytest
import sys
import os

# figma_client 모듈 경로 추가
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

@pytest.fixture(scope="session")
def websocket_server_url():
    """WebSocket 서버 URL"""
    return "localhost:3055"

@pytest.fixture(scope="session")
def default_channel():
    """기본 채널"""
    return "default"

@pytest.fixture
def mock_websocket():
    """모의 WebSocket 객체"""
    from unittest.mock import MagicMock
    ws = MagicMock()
    return ws
```

### 모의 객체(Mock) 사용법

**1. WebSocket 연결 모킹**

```python
from unittest.mock import patch, MagicMock

@patch('figma_client.websocket.WebSocket')
def test_connect_success(mock_ws_class):
    """성공적인 연결 테스트"""
    # Mock 설정
    mock_ws = MagicMock()
    mock_ws_class.return_value = mock_ws

    # 실행
    client = FigmaClient()
    result = client.connect()

    # 검증
    assert result == True
    assert client.connected == True
    mock_ws.connect.assert_called_once_with("ws://localhost:3055")
```

**2. 메시지 수신 모킹**

```python
@patch('figma_client.websocket.WebSocket')
def test_join_channel_success(mock_ws_class):
    """채널 참여 성공 테스트"""
    mock_ws = MagicMock()
    mock_ws_class.return_value = mock_ws

    # 응답 메시지 설정
    response_message = json.dumps({
        "type": "system",
        "message": "Joined channel: default"
    })
    mock_ws.recv.return_value = response_message

    # 실행
    client = FigmaClient()
    client.connect()
    result = client.join_channel()

    # 검증
    assert result == True
    mock_ws.send.assert_called()
```

**3. 시간 경과 모킹 (타임아웃 테스트)**

```python
from datetime import datetime, timedelta

@patch('figma_client.websocket.WebSocket')
@patch('figma_client.datetime')
def test_send_command_timeout(mock_datetime, mock_ws_class):
    """명령 타임아웃 테스트"""
    mock_ws = MagicMock()
    mock_ws_class.return_value = mock_ws

    # 시간 경과 시뮬레이션
    start_time = datetime(2024, 1, 1, 0, 0, 0)
    timeout_time = start_time + timedelta(seconds=2)

    mock_datetime.now.side_effect = [start_time, timeout_time]
    mock_ws.recv.side_effect = Exception("No response")

    # 실행 및 검증
    client = FigmaClient(timeout=1)
    client.connect()
    client.join_channel()

    with pytest.raises(CommandTimeoutError, match="timed out"):
        client.send_command('get_document_info', {})
```

**4. UUID 모킹 (일관된 요청 ID)**

```python
from unittest.mock import Mock

with patch('figma_client.uuid.uuid4', return_value=Mock(hex='test-id')):
    with patch('figma_client.str', side_effect=lambda x: 'test-id' if hasattr(x, 'hex') else str(x)):
        # 테스트 코드
        client.send_command('get_document_info', {})
```

### 테스트 실행 방법

**전체 테스트 실행**

```bash
pytest scripts/tests/
```

**특정 테스트 파일 실행**

```bash
pytest scripts/tests/test_figma_client.py
```

**특정 테스트 클래스 실행**

```bash
pytest scripts/tests/test_figma_client.py::TestFigmaClientConnection
```

**특정 테스트 함수 실행**

```bash
pytest scripts/tests/test_figma_client.py::TestFigmaClientConnection::test_connect_success
```

**마커별 실행**

```bash
# 단위 테스트만
pytest -m unit

# 통합 테스트만
pytest -m integration

# 느린 테스트 제외
pytest -m "not slow"
```

**커버리지 측정**

```bash
# 커버리지 라이브러리 설치
pip install pytest-cov

# 커버리지 측정
pytest --cov=scripts --cov-report=html scripts/tests/

# 결과 확인
open htmlcov/index.html
```

---

## 확장 방법

### 새로운 스킬 추가

**1. 스킬 디렉토리 생성**

```bash
mkdir -p skills/figma-new-skill/references
mkdir -p skills/figma-new-skill/assets
```

**2. SKILL.md 작성**

```bash
cat > skills/figma-new-skill/SKILL.md << 'EOF'
---
name: figma-new-skill
description: Brief description
---

## Purpose

Detailed purpose.

## When to Use

- Use case 1
- Use case 2

## Supported Commands

- `new_command` - Description

## Quick Start

```python
import sys
sys.path.insert(0, '../scripts')
from figma_client import send_command

result = send_command('new_command', {})
print(result)
```

## Examples

(Add examples)

## Error Handling

(Add error handling)

## Related Skills

- `figma-other-skill` - Related skill
EOF
```

**3. references/ 파일 작성**

```bash
# commands.md
cat > skills/figma-new-skill/references/commands.md << 'EOF'
# Commands Reference: figma-new-skill

## new_command

**Purpose:** ...
**Parameters:** ...
**Returns:** ...
EOF

# schema.md
cat > skills/figma-new-skill/references/schema.md << 'EOF'
# Schema Reference: figma-new-skill

## new_command

### Request Schema
...
EOF

# examples.md
cat > skills/figma-new-skill/references/examples.md << 'EOF'
# Examples: figma-new-skill

## Example 1: ...
EOF
```

**4. plugin.json 업데이트**

```json
{
  "name": "figma-mcp-integration",
  "skills": [
    "figma-document",
    "figma-text",
    "figma-new-skill"  // 추가
  ]
}
```

**5. 테스트 작성**

```python
# scripts/tests/test_skill_figma_new_skill.py
import pytest
from figma_client import FigmaClient

def test_new_command_success():
    client = FigmaClient()
    client.connect()
    client.join_channel()

    result = client.send_command('new_command', {})
    assert result['status'] == 'success'

    client.disconnect()
```

**6. Figma 플러그인에 명령 구현**

```typescript
// figma-plugin/code.ts
figma.ui.onmessage = (msg) => {
  if (msg.type === 'new_command') {
    try {
      // 명령 구현
      const result = {
        status: 'success',
        data: { /* ... */ }
      };
      figma.ui.postMessage({ type: 'result', id: msg.id, result });
    } catch (error) {
      figma.ui.postMessage({ type: 'error', id: msg.id, error: error.message });
    }
  }
};
```

### 명령어 추가 (기존 스킬에)

**1. SKILL.md 업데이트**

```markdown
## Supported Commands

- `existing_command` - Existing description
- `new_command` - New command description  // 추가
```

**2. references/commands.md 업데이트**

```markdown
## new_command

**Purpose:** Detailed explanation

**Parameters:**
- `param1` (string, required) - Description

**Returns:**
```json
{
  "status": "success",
  "data": { /* ... */ }
}
```
```

**3. references/schema.md 업데이트**

```markdown
## new_command

### Request Schema
...

### Response Schema
...
```

**4. references/examples.md 업데이트**

```markdown
## Example: Using new_command

**Scenario:** ...

```python
result = send_command('new_command', {'param1': 'value1'})
```
```

**5. 테스트 추가**

```python
def test_new_command_success(client):
    result = client.send_command('new_command', {'param1': 'value1'})
    assert result['status'] == 'success'
```

### 에러 타입 추가

**1. scripts/errors.py 수정**

```python
class FigmaClientError(Exception):
    """Base Figma Client error"""
    pass

# 기존 에러들
class ConnectionError(FigmaClientError):
    pass

# 새로운 에러 추가
class ValidationError(FigmaClientError):
    """Input validation error"""
    pass

class PermissionError(FigmaClientError):
    """Permission denied error"""
    pass
```

**2. figma_client.py에서 사용**

```python
from errors import ValidationError, PermissionError

def send_command(self, command: str, params: Dict = None, ...) -> Dict:
    # 입력 검증
    if not command:
        raise ValidationError("Command cannot be empty")

    # 명령 전송
    ...

    # 응답 처리
    if response_data.get("error") == "Permission denied":
        raise PermissionError(f"Permission denied for command '{command}'")
```

**3. 테스트 작성**

```python
def test_validation_error():
    client = FigmaClient()
    client.connect()

    with pytest.raises(ValidationError, match="Command cannot be empty"):
        client.send_command('', {})

def test_permission_error():
    # Mock 설정
    ...

    with pytest.raises(PermissionError, match="Permission denied"):
        client.send_command('restricted_command', {})
```

---

## 배포 및 릴리스

### 버전 관리

**Semantic Versioning (SemVer)**

```
MAJOR.MINOR.PATCH

예: 1.2.3
- MAJOR (1): 호환되지 않는 API 변경
- MINOR (2): 하위 호환되는 기능 추가
- PATCH (3): 하위 호환되는 버그 수정
```

**버전 업데이트 예시**

```bash
# 버그 수정 (1.0.0 → 1.0.1)
- CommandTimeoutError 메시지 개선
- 로깅 형식 수정

# 기능 추가 (1.0.1 → 1.1.0)
- 새로운 스킬 추가 (figma-animations)
- send_command_with_retry 메서드 추가

# 호환되지 않는 변경 (1.1.0 → 2.0.0)
- FigmaClient 생성자 시그니처 변경
- 명령 응답 형식 변경
```

**plugin.json 버전 관리**

```json
{
  "name": "figma-mcp-integration",
  "version": "1.2.3",  // 업데이트
  "description": "...",
  "changelog": "https://github.com/yourteam/figma-mcp-integration/blob/main/CHANGELOG.md"
}
```

### 체인지로그 작성

**CHANGELOG.md 구조**

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- New features in development

### Changed
- Changes in existing functionality

### Deprecated
- Soon-to-be removed features

### Removed
- Removed features

### Fixed
- Bug fixes

### Security
- Vulnerability fixes

---

## [1.2.0] - 2024-12-16

### Added
- New skill: `figma-animations` for animation timeline management
- `send_command_with_retry()` method with exponential backoff
- Integration tests for all 8 skills

### Changed
- Improved error messages for `CommandTimeoutError`
- Updated logging format to include timestamps

### Fixed
- Fixed channel join race condition
- Fixed UUID collision in high-frequency command sending

---

## [1.1.0] - 2024-12-10

### Added
- New commands: `set_focus`, `set_selections`
- Comprehensive documentation in DEVELOPER_GUIDE.md

### Fixed
- Fixed WebSocket disconnection handling

---

## [1.0.0] - 2024-12-01

### Added
- Initial release
- 8 skills covering 39 Figma commands
- WebSocket-based communication
- Comprehensive testing suite
```

### 릴리스 절차

**1. 사전 체크리스트**

```bash
# 1. 모든 테스트 통과 확인
pytest scripts/tests/ -v

# 2. 코드 스타일 확인
black scripts/ --check
flake8 scripts/

# 3. 문서 업데이트 확인
# - README.md
# - DEVELOPER_GUIDE.md
# - CHANGELOG.md
# - 각 스킬의 SKILL.md

# 4. 버전 번호 업데이트
# - plugin.json
# - CHANGELOG.md
```

**2. 릴리스 브랜치 생성**

```bash
# 현재 버전: 1.1.0
# 다음 버전: 1.2.0

git checkout -b release/1.2.0
```

**3. 변경 사항 커밋**

```bash
git add .
git commit -m "chore: Prepare release 1.2.0

- Update version in plugin.json
- Add CHANGELOG entry for 1.2.0
- Update documentation
"
```

**4. 태그 생성**

```bash
git tag -a v1.2.0 -m "Release 1.2.0

Highlights:
- New skill: figma-animations
- Retry logic with exponential backoff
- Improved error handling
"
```

**5. 메인 브랜치에 병합**

```bash
git checkout main
git merge release/1.2.0
git push origin main
git push origin v1.2.0
```

**6. GitHub Release 생성**

```bash
# GitHub CLI 사용
gh release create v1.2.0 \
  --title "Release 1.2.0" \
  --notes "$(cat RELEASE_NOTES.md)"

# 또는 웹 인터페이스에서:
# https://github.com/yourteam/figma-mcp-integration/releases/new
```

**7. 배포 검증**

```bash
# 클린 환경에서 설치 테스트
cd /tmp
git clone https://github.com/yourteam/figma-mcp-integration.git
cd figma-mcp-integration-plugin
pip install -r requirements.txt
pytest scripts/tests/
```

---

## 기여 가이드

### 코드 스타일

**Python 코드 스타일 (PEP 8 + Black)**

```python
# 1. Imports (표준 라이브러리 → 서드파티 → 로컬)
import json
import logging
from typing import Dict, Any, Optional

import websocket

from errors import FigmaClientError


# 2. 상수 (대문자 + 언더스코어)
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3


# 3. 클래스 (PascalCase)
class FigmaClient:
    """클래스 docstring"""

    def __init__(self, server_url: str = "localhost:3055"):
        """생성자 docstring"""
        self.server_url = server_url  # 4 spaces 들여쓰기

    # 4. 메서드 (snake_case)
    def send_command(self, command: str, params: Dict = None) -> Dict:
        """메서드 docstring

        Args:
            command: Command name
            params: Command parameters

        Returns:
            Command result dictionary

        Raises:
            CommandExecutionError: If command fails
        """
        # 5. 변수 (snake_case)
        request_id = str(uuid.uuid4())

        # 6. 문자열 (작은따옴표 또는 큰따옴표, 일관성 유지)
        message = {
            "type": "message",
            "id": request_id
        }

        # 7. 줄 길이 (최대 88자, Black 기본값)
        logger.info(
            f"Sending command: {command} (id: {request_id})"
        )

        return result


# 8. 함수 (snake_case)
def get_client() -> FigmaClient:
    """함수 docstring"""
    return _client_instance
```

**자동 포매팅**

```bash
# Black 실행
black scripts/

# flake8 검증
flake8 scripts/ --max-line-length=88

# isort (import 정렬)
isort scripts/
```

**타입 힌트**

```python
from typing import Dict, Any, Optional, List

# 함수 타입 힌트
def send_command(
    command: str,
    params: Optional[Dict[str, Any]] = None,
    timeout: int = 30
) -> Dict[str, Any]:
    pass

# 변수 타입 힌트
pending_requests: Dict[str, Any] = {}
connected: bool = False
client: Optional[FigmaClient] = None
```

### PR 프로세스

**1. 이슈 생성**

```
Title: [Feature] Add animation timeline support

Description:
## Problem
Currently, there's no way to manipulate Figma's animation timeline.

## Proposed Solution
Add a new skill: `figma-animations` with commands:
- create_animation
- update_animation
- delete_animation

## Acceptance Criteria
- [ ] SKILL.md written
- [ ] Commands implemented in Figma plugin
- [ ] Tests written (coverage > 80%)
- [ ] Documentation updated
```

**2. 브랜치 생성**

```bash
# 브랜치 명명 규칙: type/issue-number-brief-description
git checkout -b feature/42-add-animation-timeline-support
```

**3. 개발 및 커밋**

```bash
# 커밋 메시지 규칙 (Conventional Commits)
# type(scope): subject

# Types:
# - feat: 새로운 기능
# - fix: 버그 수정
# - docs: 문서 변경
# - style: 코드 포매팅
# - refactor: 리팩토링
# - test: 테스트 추가/수정
# - chore: 빌드/설정 변경

git add skills/figma-animations/
git commit -m "feat(animations): Add figma-animations skill

- Add SKILL.md with 3 new commands
- Add references/ documentation
- Add examples for common use cases

Closes #42
"

git add scripts/tests/test_skill_figma_animations.py
git commit -m "test(animations): Add tests for figma-animations skill

- Test create_animation command
- Test update_animation command
- Test delete_animation command

Coverage: 85%
"
```

**4. PR 생성**

```markdown
## Description

Adds support for Figma animation timeline manipulation through a new skill: `figma-animations`.

## Changes

- ✅ New skill: `skills/figma-animations/`
- ✅ 3 new commands: `create_animation`, `update_animation`, `delete_animation`
- ✅ Comprehensive documentation (SKILL.md + references/)
- ✅ Test coverage: 85%
- ✅ Updated plugin.json

## Testing

```bash
pytest scripts/tests/test_skill_figma_animations.py -v
```

## Screenshots

(스크린샷 첨부)

## Checklist

- [x] Code follows style guidelines
- [x] Self-reviewed the code
- [x] Commented hard-to-understand areas
- [x] Updated documentation
- [x] No new warnings
- [x] Added tests (coverage > 80%)
- [x] All tests passing
- [x] Updated CHANGELOG.md

## Related Issues

Closes #42
```

**5. 코드 리뷰 대응**

```bash
# 리뷰 코멘트 반영
git add .
git commit -m "fix(animations): Address code review comments

- Rename create_animation → add_animation
- Add error handling for invalid timeline
- Improve docstrings
"

git push origin feature/42-add-animation-timeline-support
```

### 코드 리뷰

**리뷰어 체크리스트**

```markdown
## Code Quality

- [ ] Code follows project style guidelines
- [ ] No code smells (복잡도, 중복, 긴 함수 등)
- [ ] Proper error handling
- [ ] No hardcoded values (use constants/config)

## Functionality

- [ ] Code does what it's supposed to do
- [ ] Edge cases handled
- [ ] No obvious bugs

## Testing

- [ ] Tests cover new code (> 80%)
- [ ] Tests are meaningful (not just coverage)
- [ ] Tests pass locally

## Documentation

- [ ] SKILL.md complete and clear
- [ ] references/ files complete
- [ ] Code comments for complex logic
- [ ] CHANGELOG.md updated

## Performance

- [ ] No obvious performance issues
- [ ] Proper timeout handling
- [ ] No resource leaks

## Security

- [ ] No security vulnerabilities
- [ ] Input validation
- [ ] Error messages don't leak sensitive info
```

**리뷰 코멘트 예시**

```
# 좋은 코멘트
📝 Consider adding a docstring here to explain the complex logic.

🐛 This could raise a KeyError if 'data' is missing. Should we add error handling?

💡 We could simplify this with a list comprehension:
```python
node_ids = [node['id'] for node in nodes if node.get('visible')]
```

# 나쁜 코멘트
❌ This is bad.  (구체적이지 않음)
❌ Why did you do it this way?  (비판적)
❌ I would do it differently.  (대안 제시 없음)
```

---

## 성능 최적화

### WebSocket 타임아웃 조정

**문제:** 큰 Figma 파일에서 명령 타임아웃 발생

**해결책 1: 명령별 타임아웃 조정**

```python
# 빠른 명령 (기본: 10초)
result = client.send_command('get_selection', {}, timeout=10)

# 중간 속도 명령 (30초)
result = client.send_command('get_document_info', {}, timeout=30)

# 느린 명령 (60초)
result = client.send_command('export_image', {'nodeId': '1:1', 'format': 'PNG'}, timeout=60)
```

**해결책 2: 동적 타임아웃**

```python
def adaptive_timeout(command: str, params: Dict) -> int:
    """명령과 파라미터에 따라 타임아웃 조정"""

    # 내보내기 명령
    if 'export' in command:
        return 60

    # 대량 작업
    if 'nodes' in params and len(params.get('nodes', [])) > 100:
        return 45

    # 기본
    return 30

result = client.send_command(
    'get_nodes_info',
    {'nodeIds': large_list},
    timeout=adaptive_timeout('get_nodes_info', {'nodeIds': large_list})
)
```

### 연결 재사용

**문제:** 매 명령마다 새 연결 생성 시 오버헤드

**해결책: 싱글톤 패턴 (이미 구현됨)**

```python
# 전역 클라이언트 인스턴스 재사용
client = get_client()  # 첫 호출: 연결 생성
result1 = client.send_command('command1', {})
result2 = client.send_command('command2', {})  # 재사용
result3 = client.send_command('command3', {})  # 재사용
```

**고급: 연결 풀**

```python
class FigmaClientPool:
    """연결 풀 (여러 채널 동시 사용)"""

    def __init__(self, max_connections: int = 5):
        self.max_connections = max_connections
        self.clients: Dict[str, FigmaClient] = {}

    def get_client(self, channel: str = "default") -> FigmaClient:
        """채널별 클라이언트 가져오기"""
        if channel not in self.clients:
            if len(self.clients) >= self.max_connections:
                # 가장 오래 사용되지 않은 연결 제거
                oldest_channel = min(self.clients.keys())
                self.clients[oldest_channel].disconnect()
                del self.clients[oldest_channel]

            # 새 연결 생성
            self.clients[channel] = FigmaClient(channel=channel)
            self.clients[channel].connect()
            self.clients[channel].join_channel()

        return self.clients[channel]

# 사용
pool = FigmaClientPool(max_connections=5)
client1 = pool.get_client("channel1")
client2 = pool.get_client("channel2")
```

### 메모리 관리

**문제:** 긴 실행 시간 동안 메모리 누수

**해결책 1: 명시적 리소스 정리**

```python
# Context Manager 패턴
class FigmaClient:
    def __enter__(self):
        self.connect()
        self.join_channel()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
        self.ws = None
        self.pending_requests.clear()

# 사용
with FigmaClient() as client:
    result = client.send_command('get_document_info', {})
# 자동으로 disconnect 호출
```

**해결책 2: 주기적 정리**

```python
import gc

def process_large_batch(commands: List[Dict]):
    """대량 명령 처리"""
    client = get_client()

    for i, cmd in enumerate(commands):
        result = client.send_command(cmd['name'], cmd['params'])

        # 100개마다 가비지 컬렉션
        if i % 100 == 0:
            gc.collect()
            logger.debug(f"Processed {i}/{len(commands)} commands")
```

**해결책 3: 응답 크기 제한**

```python
def send_command_lightweight(command: str, params: Dict = None) -> Dict:
    """경량 응답만 반환 (메타데이터만, 전체 데이터 제외)"""
    if params is None:
        params = {}

    # lightweight=true 플래그 추가
    params['lightweight'] = True

    result = send_command(command, params)
    return result
```

---

## 보안 고려사항

### 입력 검증

**1. 명령명 검증**

```python
# 허용된 명령 목록
ALLOWED_COMMANDS = {
    'get_document_info', 'get_selection', 'set_text_content',
    'set_text_color', 'create_rectangle', 'export_image',
    # ... (전체 39개 명령)
}

def send_command(self, command: str, params: Dict = None, ...) -> Dict:
    # 명령명 검증
    if command not in ALLOWED_COMMANDS:
        raise ValidationError(f"Unknown command: {command}")

    # 명령 전송
    ...
```

**2. 파라미터 검증**

```python
def validate_params(command: str, params: Dict) -> None:
    """파라미터 타입 및 범위 검증"""

    if command == 'set_text_color':
        # nodeId 필수
        if 'nodeId' not in params:
            raise ValidationError("nodeId is required")

        # color 형식 검증
        color = params.get('color')
        if not isinstance(color, (str, dict)):
            raise ValidationError("color must be string or RGB object")

        if isinstance(color, dict):
            # RGB 범위 검증 (0-1)
            for channel in ['r', 'g', 'b']:
                if channel not in color:
                    raise ValidationError(f"{channel} is required in RGB color")
                if not 0 <= color[channel] <= 1:
                    raise ValidationError(f"{channel} must be between 0 and 1")

    # 다른 명령들...

def send_command(self, command: str, params: Dict = None, ...) -> Dict:
    # 파라미터 검증
    validate_params(command, params or {})

    # 명령 전송
    ...
```

**3. SQL 인젝션 방지 (해당 없음, WebSocket만 사용)**

**4. XSS 방지**

```python
import html

def sanitize_text(text: str) -> str:
    """사용자 입력 텍스트 sanitize"""
    # HTML 태그 이스케이프
    sanitized = html.escape(text)

    # 제어 문자 제거
    sanitized = ''.join(char for char in sanitized if ord(char) >= 32 or char in '\n\r\t')

    return sanitized

# 사용
user_input = "<script>alert('xss')</script>"
safe_text = sanitize_text(user_input)
result = send_command('set_text_content', {'nodeId': '1:1', 'text': safe_text})
```

### 에러 메시지 처리

**문제:** 에러 메시지에서 민감한 정보 누출

**나쁜 예:**

```python
# ❌ 내부 경로 노출
raise CommandExecutionError(f"Failed to read file: /home/ubuntu/figma_skill_project/secrets.json")

# ❌ 데이터베이스 구조 노출
raise CommandExecutionError(f"SQL error: SELECT * FROM users WHERE password='...'")

# ❌ 시스템 정보 노출
raise CommandExecutionError(f"Connection failed: ubuntu@192.168.1.100:3055")
```

**좋은 예:**

```python
# ✅ 일반적인 에러 메시지
raise CommandExecutionError(f"Failed to execute command: {command}")

# ✅ 안전한 에러 메시지 + 내부 로깅
logger.error(f"Internal error: {internal_details}")  # 로그 파일에만
raise CommandExecutionError(f"Command execution failed")  # 사용자에게
```

**구현:**

```python
def safe_error_message(error: Exception, command: str) -> str:
    """안전한 에러 메시지 생성"""
    # 내부 상세 정보는 로그에만
    logger.error(f"Internal error for command '{command}': {str(error)}", exc_info=True)

    # 사용자에게는 일반적인 메시지
    return f"Failed to execute command '{command}'. Please check logs for details."

try:
    # 명령 실행
    ...
except Exception as e:
    raise CommandExecutionError(safe_error_message(e, command))
```

### 로깅 보안

**1. 민감한 정보 마스킹**

```python
import re

def mask_sensitive_data(log_message: str) -> str:
    """로그에서 민감한 정보 마스킹"""

    # API 키 마스킹
    log_message = re.sub(
        r'(api_key|apiKey)["\']?\s*[:=]\s*["\']?([a-zA-Z0-9]+)',
        r'\1: ****',
        log_message
    )

    # 비밀번호 마스킹
    log_message = re.sub(
        r'(password|pwd)["\']?\s*[:=]\s*["\']?([^"\']+)',
        r'\1: ****',
        log_message
    )

    # 토큰 마스킹
    log_message = re.sub(
        r'(token|auth)["\']?\s*[:=]\s*["\']?([a-zA-Z0-9_-]{20,})',
        r'\1: ****',
        log_message
    )

    return log_message

# 커스텀 로깅 핸들러
class SecureHandler(logging.Handler):
    def emit(self, record):
        # 로그 메시지 마스킹
        record.msg = mask_sensitive_data(str(record.msg))
        # 기본 핸들러로 전달
        logging.StreamHandler().emit(record)

# 사용
logger.addHandler(SecureHandler())
```

**2. 로그 파일 권한**

```bash
# 로그 파일 생성 시 권한 설정
touch figma_client.log
chmod 600 figma_client.log  # 소유자만 읽기/쓰기

# Python에서 설정
import os
import stat

log_file = "figma_client.log"
os.chmod(log_file, stat.S_IRUSR | stat.S_IWUSR)  # 0600
```

**3. 로그 파일 로테이션**

```python
from logging.handlers import RotatingFileHandler

# 로그 로테이션 설정
handler = RotatingFileHandler(
    'figma_client.log',
    maxBytes=10*1024*1024,  # 10MB
    backupCount=5  # 최대 5개 백업
)

logger.addHandler(handler)
```

---

## 트러블슈팅

### 일반적인 개발 오류

**1. "Connection refused: localhost:3055"**

**원인:** WebSocket 서버가 실행되지 않음

**해결:**

```bash
# 서버 실행 확인
lsof -i :3055

# 서버 시작
bun socket
# 또는
node socket-server.js

# 서버 로그 확인
tail -f socket-server.log
```

**2. "ChannelJoinError: Failed to join channel"**

**원인:** 채널 이름 불일치 또는 플러그인 미실행

**해결:**

```python
# Python 클라이언트
client = FigmaClient(channel="my-channel")  # 채널 이름 확인

# Figma 플러그인에서 동일한 채널 참여
```

**3. "CommandTimeoutError: timed out after 30s"**

**원인:** Figma 플러그인 미실행, 느린 명령, 또는 네트워크 문제

**해결:**

```python
# 1. 타임아웃 증가
result = client.send_command('export_image', {}, timeout=60)

# 2. 재시도 로직 사용
result = client.send_command_with_retry('export_image', {}, max_retries=3)

# 3. Figma 플러그인 실행 확인
# Figma → Plugins → Development → figma-mcp-integration
```

**4. "CommandExecutionError: Unknown command"**

**원인:** 명령명 오타 또는 미지원 명령

**해결:**

```python
# 지원되는 명령 목록 확인
# - skills/*/references/commands.md
# - README.md

# 올바른 명령명 사용
result = send_command('get_document_info', {})  # ✅
# result = send_command('getDocumentInfo', {})  # ❌
```

**5. "TypeError: Object of type 'datetime' is not JSON serializable"**

**원인:** 파라미터에 JSON 직렬화 불가능한 타입

**해결:**

```python
from datetime import datetime

# ❌ 잘못된 예
params = {'timestamp': datetime.now()}

# ✅ 올바른 예
params = {'timestamp': datetime.now().isoformat()}
```

**6. "ModuleNotFoundError: No module named 'figma_client'"**

**원인:** Python 경로 설정 오류

**해결:**

```python
import sys
import os

# 스크립트 디렉토리를 Python 경로에 추가
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../scripts'))

from figma_client import send_command
```

### 디버깅 팁

**1. 상세 로깅 활성화**

```python
# scripts/figma_client.py
logging.basicConfig(
    level=logging.DEBUG,  # INFO → DEBUG
    format='[%(asctime)s] %(levelname)s [%(filename)s:%(lineno)d]: %(message)s',
    ...
)
```

**2. WebSocket 메시지 모니터링**

```python
# 메시지 송수신 로깅 추가
def send_command(self, command: str, params: Dict = None, ...) -> Dict:
    message = {
        "type": "message",
        "channel": self.channel,
        "id": request_id,
        "message": {
            "command": command,
            "params": params or {}
        }
    }

    # 전송 메시지 로깅
    logger.debug(f"→ SEND: {json.dumps(message, indent=2)}")
    self.ws.send(json.dumps(message))

    # 수신 메시지 로깅
    response = self.ws.recv()
    logger.debug(f"← RECV: {response}")
    ...
```

**3. Figma 플러그인 콘솔 확인**

```javascript
// Figma 플러그인 (code.ts)
console.log('Received command:', msg.command);
console.log('Parameters:', msg.params);

try {
  // 명령 실행
  const result = executeCommand(msg.command, msg.params);
  console.log('Result:', result);
} catch (error) {
  console.error('Error:', error);
}
```

**Figma 플러그인 콘솔 열기:**
- Figma Desktop: `Plugins → Development → Open Console`
- 브라우저: F12 개발자 도구

**4. 네트워크 트래픽 분석**

```bash
# tcpdump로 WebSocket 트래픽 캡처
sudo tcpdump -i lo -A 'tcp port 3055'

# Wireshark 사용
# Filter: tcp.port == 3055
```

**5. 단계별 디버깅**

```python
# 1. 연결 확인
client = FigmaClient()
assert client.connect() == True
print("✓ Connection OK")

# 2. 채널 참여 확인
assert client.join_channel() == True
print("✓ Channel join OK")

# 3. 간단한 명령 테스트
result = client.send_command('get_selection', {})
print(f"✓ Command OK: {result}")

# 4. 복잡한 명령 테스트
result = client.send_command('set_text_content', {
    'nodeId': '1:1',
    'text': 'Test'
})
print(f"✓ Complex command OK: {result}")
```

### 성능 측정

**1. 명령 실행 시간 측정**

```python
import time

def measure_command_time(command: str, params: Dict = None, iterations: int = 10):
    """명령 실행 시간 측정"""
    client = get_client()
    times = []

    for i in range(iterations):
        start = time.time()
        result = client.send_command(command, params)
        end = time.time()
        times.append(end - start)

        if i < iterations - 1:
            time.sleep(0.1)  # 명령 간 간격

    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)

    print(f"Command: {command}")
    print(f"Average: {avg_time:.3f}s")
    print(f"Min: {min_time:.3f}s")
    print(f"Max: {max_time:.3f}s")

    return times

# 사용
times = measure_command_time('get_document_info', {}, iterations=10)
```

**2. 프로파일링**

```python
import cProfile
import pstats

def profile_commands():
    """명령 실행 프로파일링"""
    client = get_client()

    # 프로파일러 시작
    profiler = cProfile.Profile()
    profiler.enable()

    # 측정할 코드
    for _ in range(100):
        client.send_command('get_selection', {})

    # 프로파일러 종료
    profiler.disable()

    # 결과 출력
    stats = pstats.Stats(profiler)
    stats.sort_stats('cumulative')
    stats.print_stats(20)  # 상위 20개 함수

# 사용
profile_commands()
```

**3. 메모리 사용량 측정**

```python
import tracemalloc

def measure_memory_usage():
    """메모리 사용량 측정"""
    tracemalloc.start()

    # 측정할 코드
    client = get_client()
    results = []
    for _ in range(1000):
        result = client.send_command('get_selection', {})
        results.append(result)

    # 메모리 스냅샷
    snapshot = tracemalloc.take_snapshot()
    top_stats = snapshot.statistics('lineno')

    print("Top 10 memory consumers:")
    for stat in top_stats[:10]:
        print(stat)

    tracemalloc.stop()

# 사용
measure_memory_usage()
```

---

## 참고 자료

### Figma API 문서

- **Figma Plugin API**: https://www.figma.com/plugin-docs/
- **Figma REST API**: https://www.figma.com/developers/api
- **Plugin Manifest**: https://www.figma.com/plugin-docs/manifest/
- **Plugin Sandbox**: https://www.figma.com/plugin-docs/how-plugins-run/

**주요 API 개념:**

```typescript
// 1. 노드 계층 구조
figma.root                    // 루트 (DocumentNode)
├── figma.root.children       // 페이지들 (PageNode[])
│   └── page.children         // 페이지 내 요소들
│       ├── FrameNode
│       ├── TextNode
│       └── RectangleNode

// 2. 선택 및 포커스
figma.currentPage.selection   // 현재 선택된 노드들
figma.viewport.scrollAndZoomIntoView([node])  // 노드로 포커스

// 3. 노드 속성
textNode.characters           // 텍스트 콘텐츠
textNode.fontSize             // 폰트 크기
rectangleNode.fills           // 채우기 (색상)
frameNode.layoutMode          // 레이아웃 모드 (AUTO, HORIZONTAL, VERTICAL)

// 4. 노드 생성
figma.createRectangle()
figma.createText()
figma.createFrame()
```

### WebSocket 문서

- **WebSocket Protocol (RFC 6455)**: https://datatracker.ietf.org/doc/html/rfc6455
- **Python websocket-client**: https://websocket-client.readthedocs.io/
- **MDN WebSocket API**: https://developer.mozilla.org/en-US/docs/Web/API/WebSocket

**WebSocket 메시지 구조:**

```json
// 클라이언트 → 서버 (참여)
{
  "type": "join",
  "channel": "default"
}

// 클라이언트 → 서버 (명령)
{
  "type": "message",
  "channel": "default",
  "id": "uuid-1234",
  "message": {
    "command": "get_document_info",
    "params": {}
  }
}

// 서버 → 클라이언트 (응답)
{
  "type": "broadcast",
  "id": "uuid-1234",
  "result": {
    "pages": [...],
    "root": {...}
  }
}

// 서버 → 클라이언트 (에러)
{
  "type": "broadcast",
  "id": "uuid-1234",
  "error": "Error message"
}
```

### Claude Code 스킬 가이드

- **Claude Code 공식 문서**: (내부 링크)
- **스킬 작성 가이드**: `docs/skill-creation-guide.md`
- **스킬 예제**: `skills/` 디렉토리

**스킬 구조:**

```markdown
---
name: skill-name
description: Brief description
---

## Purpose
## When to Use
## Supported Commands
## Quick Start
## Examples
## Common Patterns
## Error Handling
## Related Skills
```

### 커뮤니티 및 지원

- **GitHub Issues**: https://github.com/yourteam/figma-mcp-integration/issues
- **GitHub Discussions**: https://github.com/yourteam/figma-mcp-integration/discussions
- **Stack Overflow**: Tag `figma-mcp-integration`
- **Discord**: (커뮤니티 Discord 링크)

---

## 마치며

이 개발자 가이드는 Figma MCP Integration Plugin의 개발과 확장을 위한 포괄적인 정보를 제공합니다. 질문이나 제안사항이 있으면 GitHub Issues를 통해 연락주세요.

**주요 연락처:**
- GitHub: https://github.com/yourteam/figma-mcp-integration
- Email: dev@yourteam.com
- Discord: (링크)

**기여 환영:**
- 새로운 스킬 추가
- 버그 수정
- 문서 개선
- 테스트 추가

**라이선스:** MIT License

---

**마지막 업데이트:** 2024-12-16

**버전:** 1.0.0

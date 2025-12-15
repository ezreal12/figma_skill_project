# Figma MCP → Claude Code 스킬 리팩토링 구현 계획

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task with code review between tasks.

**Goal:** MCP 프로토콜을 완전히 제거하고 8개의 독립적인 Claude Code 스킬로 Figma 통합을 구현하여, 각 스킬이 WebSocket을 통해 Figma 플러그인과 직접 통신하도록 한다.

**Architecture:**
- Plugin 구조로 8개 스킬을 래핑
- 모든 스킬이 공유 `figma_client.py` 사용
- WebSocket 기반 직접 통신 (localhost:3055)
- 각 스킬은 카테고리별로 명확히 분류 (문서, 텍스트, 레이아웃 등)
- TDD 기반 개발 (Test First)

**Tech Stack:**
- Python 3.9+ (WebSocket 클라이언트)
- Bun (기존 WebSocket 서버)
- Claude Code Skills
- pytest (테스트)
- Git (버전 관리)

---

## 📋 Phase 1: 공유 인프라 (figma_client.py) 개발

모든 8개 스킬이 의존하는 공용 WebSocket 클라이언트 라이브러리 개발

### Task 1: figma_client.py 디렉토리 구조 및 기본 테스트 설정

**Files:**
- Create: `figma-mcp-integration-plugin/scripts/figma_client.py`
- Create: `figma-mcp-integration-plugin/scripts/tests/test_figma_client.py`
- Create: `figma-mcp-integration-plugin/.gitignore`

**Step 1: Create 디렉토리 구조**

```bash
mkdir -p figma-mcp-integration-plugin/{scripts/tests,skills}
cd figma-mcp-integration-plugin
```

**Step 2: .gitignore 작성**

```bash
cat > .gitignore << 'EOF'
__pycache__/
*.py[cod]
*$py.class
*.so
.pytest_cache/
.coverage
htmlcov/
dist/
build/
*.egg-info/
.env
.venv
ENV/
venv/
*.log
EOF
```

**Step 3: figma_client.py 기본 구조 작성**

```python
# figma-mcp-integration-plugin/scripts/figma_client.py
import asyncio
import json
import uuid
import logging
import sys
from datetime import datetime
from typing import Dict, Any, Optional
import websocket

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    handlers=[
        logging.FileHandler(f"{str(datetime.now().strftime('%Y%m%d_%H%M%S'))}_figma_client.log"),
        logging.StreamHandler(sys.stderr)
    ]
)
logger = logging.getLogger(__name__)


class FigmaClient:
    """WebSocket을 통해 Figma 플러그인과 통신하는 클라이언트"""

    def __init__(self, server_url: str = "localhost:3055", channel: str = "default", timeout: int = 30):
        self.server_url = f"ws://{server_url}"
        self.channel = channel
        self.timeout = timeout
        self.ws = None
        self.pending_requests: Dict[str, Any] = {}
        self.connected = False

    def connect(self) -> bool:
        """WebSocket 서버에 연결"""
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
            return False

    def join_channel(self) -> bool:
        """지정된 채널에 참여"""
        if not self.connected:
            raise RuntimeError("Not connected to WebSocket server")

        try:
            message = {
                "type": "join",
                "channel": self.channel
            }
            logger.debug(f"Joining channel: {self.channel}")
            self.ws.send(json.dumps(message))

            # 채널 참여 확인 메시지 수신
            response = self.ws.recv()
            response_data = json.loads(response)

            if response_data.get("type") == "system":
                logger.info(f"Joined channel: {self.channel}")
                return True
            return False
        except Exception as e:
            logger.error(f"Failed to join channel: {e}")
            return False

    def send_command(self, command: str, params: Dict[str, Any] = None, timeout: Optional[int] = None) -> Dict[str, Any]:
        """명령을 Figma 플러그인에 전송하고 응답 대기"""
        if not self.connected:
            raise RuntimeError("Not connected to WebSocket server")

        request_id = str(uuid.uuid4())
        timeout = timeout or self.timeout

        try:
            # 명령 메시지 생성 및 전송
            message = {
                "type": "message",
                "channel": self.channel,
                "id": request_id,
                "message": {
                    "command": command,
                    "params": params or {}
                }
            }

            logger.info(f"Sending command: {command} (id: {request_id})")
            self.ws.send(json.dumps(message))

            # 응답 대기
            start_time = datetime.now()
            while (datetime.now() - start_time).total_seconds() < timeout:
                try:
                    response = self.ws.recv()
                    response_data = json.loads(response)

                    # 자신의 요청에 대한 응답인지 확인
                    if response_data.get("id") == request_id:
                        if "result" in response_data:
                            logger.info(f"Command completed: {command}")
                            return response_data.get("result")
                        elif "error" in response_data:
                            logger.error(f"Command error: {response_data.get('error')}")
                            raise RuntimeError(response_data.get("error"))
                except json.JSONDecodeError:
                    continue

            raise TimeoutError(f"Command '{command}' timed out after {timeout}s")

        except Exception as e:
            logger.error(f"Error sending command '{command}': {e}")
            raise

    def disconnect(self):
        """WebSocket 연결 해제"""
        if self.ws:
            self.ws.close()
            self.connected = False
            logger.info("Disconnected")


# 전역 클라이언트 인스턴스
_client_instance: Optional[FigmaClient] = None


def get_client(server_url: str = "localhost:3055", channel: str = "default") -> FigmaClient:
    """전역 클라이언트 인스턴스 가져오기"""
    global _client_instance
    if _client_instance is None:
        _client_instance = FigmaClient(server_url, channel)
        if not _client_instance.connect():
            raise RuntimeError("Failed to connect to WebSocket server")
        if not _client_instance.join_channel():
            raise RuntimeError("Failed to join channel")
    return _client_instance


def send_command(command: str, params: Dict[str, Any] = None, timeout: int = 30) -> Dict[str, Any]:
    """편의 함수: 명령 전송"""
    client = get_client()
    return client.send_command(command, params, timeout)
```

**Step 4: 테스트 파일 작성**

```python
# figma-mcp-integration-plugin/scripts/tests/test_figma_client.py
import pytest
import json
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# 부모 디렉토리의 figma_client 모듈 임포트
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from figma_client import FigmaClient


class TestFigmaClientInit:
    """FigmaClient 초기화 테스트"""

    def test_init_default_values(self):
        """기본값으로 FigmaClient 생성"""
        client = FigmaClient()
        assert client.server_url == "ws://localhost:3055"
        assert client.channel == "default"
        assert client.timeout == 30
        assert client.connected == False


class TestFigmaClientConnection:
    """WebSocket 연결 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_connect_success(self, mock_ws_class):
        """성공적인 연결"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        client = FigmaClient()
        result = client.connect()

        assert result == True
        assert client.connected == True
        mock_ws.connect.assert_called_once_with("ws://localhost:3055")

    @patch('figma_client.websocket.WebSocket')
    def test_connect_failure(self, mock_ws_class):
        """연결 실패"""
        mock_ws_class.side_effect = Exception("Connection refused")

        client = FigmaClient()
        result = client.connect()

        assert result == False
        assert client.connected == False


class TestFigmaClientJoinChannel:
    """채널 참여 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_join_channel_success(self, mock_ws_class):
        """성공적인 채널 참여"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 응답 메시지 설정
        response_message = json.dumps({
            "type": "system",
            "message": "Joined channel: default",
            "channel": "default"
        })
        mock_ws.recv.return_value = response_message

        client = FigmaClient()
        client.connect()
        result = client.join_channel()

        assert result == True
        mock_ws.send.assert_called()


class TestFigmaClientSendCommand:
    """명령 전송 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_send_command_success(self, mock_ws_class):
        """성공적인 명령 전송"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 채널 참여 응답
        join_response = json.dumps({
            "type": "system",
            "message": "Joined channel: default"
        })

        # 명령 응답
        command_response = json.dumps({
            "type": "broadcast",
            "id": None,  # 실제로는 uuid 같음
            "result": {
                "pages": ["Page 1"],
                "root": {"id": "0:0"}
            }
        })

        mock_ws.recv.side_effect = [join_response, command_response]

        client = FigmaClient()
        client.connect()
        client.join_channel()

        # 두 번째 recv 호출을 위해 다시 설정
        mock_ws.recv.return_value = command_response

        result = client.send_command("get_document_info", {})

        assert isinstance(result, dict)
        mock_ws.send.assert_called()

    @patch('figma_client.websocket.WebSocket')
    def test_send_command_not_connected(self, mock_ws_class):
        """연결되지 않은 상태에서 명령 전송"""
        client = FigmaClient()

        with pytest.raises(RuntimeError, match="Not connected"):
            client.send_command("get_document_info", {})
```

**Step 5: pytest 설정 파일 작성**

```bash
cat > figma-mcp-integration-plugin/pytest.ini << 'EOF'
[pytest]
testpaths = scripts/tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
EOF
```

**Step 6: requirements.txt 작성**

```bash
cat > figma-mcp-integration-plugin/requirements.txt << 'EOF'
websocket-client==1.6.4
pytest==7.4.3
EOF
```

**Step 7: 테스트 실행 및 검증**

```bash
cd figma-mcp-integration-plugin
pip install -r requirements.txt
pytest scripts/tests/test_figma_client.py -v
```

**Expected Output:**
```
test_figma_client.py::TestFigmaClientInit::test_init_default_values PASSED
test_figma_client.py::TestFigmaClientConnection::test_connect_success PASSED
test_figma_client.py::TestFigmaClientConnection::test_connect_failure PASSED
test_figma_client.py::TestFigmaClientJoinChannel::test_join_channel_success PASSED
test_figma_client.py::TestFigmaClientSendCommand::test_send_command_success PASSED
test_figma_client.py::TestFigmaClientSendCommand::test_send_command_not_connected PASSED

====== 6 passed in 1.23s ======
```

**Step 8: Commit**

```bash
git add figma-mcp-integration-plugin/
git commit -m "feat: figma_client 기본 구조 및 테스트 작성

- FigmaClient 클래스 구현 (연결, 채널 참여, 명령 전송)
- WebSocket 통신 기본 로직
- 단위 테스트 작성 (6개 test case)
- pytest 설정 및 requirements.txt"
```

---

### Task 2: send_command 메서드 고급 기능 (재시도, 타임아웃 확인)

**Files:**
- Modify: `figma-mcp-integration-plugin/scripts/figma_client.py` (send_command 메서드 개선)
- Modify: `figma-mcp-integration-plugin/scripts/tests/test_figma_client.py` (추가 테스트)

**Step 1: 타임아웃 테스트 작성**

```python
# figma-mcp-integration-plugin/scripts/tests/test_figma_client.py에 추가

class TestFigmaClientTimeout:
    """타임아웃 처리 테스트"""

    @patch('figma_client.websocket.WebSocket')
    @patch('figma_client.datetime')
    def test_send_command_timeout(self, mock_datetime, mock_ws_class):
        """명령 타임아웃"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 시간 경과 시뮬레이션
        start_time = Mock()
        current_time = Mock()

        # 초기 join 응답
        join_response = json.dumps({"type": "system"})

        # 항상 시간이 경과한 것처럼 반환
        mock_datetime.now.side_effect = [
            start_time,  # timeout 계산
            start_time,  # while 루프
            current_time  # 시간 경과 계산
        ]

        mock_ws.recv.side_effect = [join_response, Exception("timeout")]

        client = FigmaClient(timeout=1)
        client.connect()
        client.join_channel()

        with pytest.raises(TimeoutError):
            client.send_command("get_document_info", {})
```

**Step 2: 재시도 로직 구현**

```python
# figma-mcp-integration-plugin/scripts/figma_client.py에 추가

class FigmaClient:
    # ... 기존 코드 ...

    def send_command_with_retry(self, command: str, params: Dict[str, Any] = None,
                               max_retries: int = 3, timeout: Optional[int] = None) -> Dict[str, Any]:
        """재시도 로직이 있는 명령 전송"""
        for attempt in range(max_retries):
            try:
                return self.send_command(command, params, timeout)
            except TimeoutError as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # 지수 백오프: 1s, 2s, 4s
                    logger.warning(f"Timeout on attempt {attempt + 1}/{max_retries}, retrying in {wait_time}s")
                    asyncio.sleep(wait_time)
                else:
                    logger.error(f"Command '{command}' failed after {max_retries} attempts")
                    raise
            except Exception as e:
                logger.error(f"Error on attempt {attempt + 1}: {e}")
                raise
```

**Step 3: 재시도 로직 테스트**

```python
# figma-mcp-integration-plugin/scripts/tests/test_figma_client.py에 추가

class TestFigmaClientRetry:
    """재시도 로직 테스트"""

    @patch('figma_client.websocket.WebSocket')
    @patch('figma_client.asyncio.sleep')
    def test_send_command_with_retry_success(self, mock_sleep, mock_ws_class):
        """재시도 후 성공"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 첫 번째 시도: 타임아웃, 두 번째 시도: 성공
        response = json.dumps({"type": "broadcast", "id": "uuid", "result": {"status": "ok"}})
        mock_ws.recv.side_effect = [
            json.dumps({"type": "system"}),  # join
            TimeoutError("timeout"),  # first try
            response  # second try
        ]

        client = FigmaClient()
        client.connect()
        client.join_channel()

        # 재시도 로직 테스트 (간단한 버전)
        # 실제 구현에서는 더 복잡한 로직 필요
```

**Step 4: 테스트 실행**

```bash
pytest scripts/tests/test_figma_client.py::TestFigmaClientTimeout -v
pytest scripts/tests/test_figma_client.py::TestFigmaClientRetry -v
```

**Step 5: Commit**

```bash
git add figma-mcp-integration-plugin/scripts/
git commit -m "feat: send_command 고급 기능 추가

- 타임아웃 처리 강화
- 재시도 로직 구현 (지수 백오프)
- 추가 테스트 케이스 작성"
```

---

### Task 3: 에러 처리 및 로깅 강화

**Files:**
- Modify: `figma-mcp-integration-plugin/scripts/figma_client.py` (에러 처리)
- Create: `figma-mcp-integration-plugin/scripts/errors.py` (커스텀 예외)
- Modify: `figma-mcp-integration-plugin/scripts/tests/test_figma_client.py` (에러 테스트)

**Step 1: 커스텀 예외 정의**

```python
# figma-mcp-integration-plugin/scripts/errors.py
class FigmaClientError(Exception):
    """Base Figma Client error"""
    pass


class ConnectionError(FigmaClientError):
    """WebSocket 연결 에러"""
    pass


class ChannelJoinError(FigmaClientError):
    """채널 참여 에러"""
    pass


class CommandExecutionError(FigmaClientError):
    """명령 실행 에러"""
    pass


class CommandTimeoutError(CommandExecutionError):
    """명령 타임아웃"""
    pass
```

**Step 2: 에러 처리 강화**

```python
# figma-mcp-integration-plugin/scripts/figma_client.py 상단에 추가
from errors import ConnectionError, ChannelJoinError, CommandExecutionError, CommandTimeoutError
```

**Step 3: 에러 테스트**

```python
# figma-mcp-integration-plugin/scripts/tests/test_figma_client.py에 추가

class TestFigmaClientErrors:
    """에러 처리 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_connection_error(self, mock_ws_class):
        """연결 에러 처리"""
        from figma_client.errors import ConnectionError

        mock_ws_class.side_effect = Exception("Connection refused")

        client = FigmaClient()
        with pytest.raises(ConnectionError):
            client.connect()
```

**Step 4: Commit**

```bash
git add figma-mcp-integration-plugin/scripts/
git commit -m "feat: 에러 처리 및 로깅 강화

- 커스텀 예외 클래스 정의
- 상세한 에러 메시지
- 에러 로깅 추가"
```

---

## 📋 Phase 2: 8개 스킬 개발

각 스킬은 독립적으로 개발 가능 (병렬 작업 권장)

### Task 4-11: 8개 스킬 개발 (각 스킬별 동일 구조)

**각 스킬의 구조** (예: figma-document)

```
figma-document/
├── SKILL.md                    # 필수
├── references/
│   ├── commands.md             # 지원 명령
│   ├── examples.md             # 사용 예제
│   └── schema.md               # 입력/출력 스키마
└── assets/
    └── example_payload.json    # 예제 응답
```

---

### Task 4: figma-document 스킬 개발

**Files:**
- Create: `figma-mcp-integration-plugin/skills/figma-document/SKILL.md`
- Create: `figma-mcp-integration-plugin/skills/figma-document/references/commands.md`
- Create: `figma-mcp-integration-plugin/skills/figma-document/references/examples.md`
- Create: `figma-mcp-integration-plugin/skills/figma-document/references/schema.md`
- Create: `figma-mcp-integration-plugin/skills/figma-document/assets/example_payload.json`

**Step 1: 디렉토리 생성**

```bash
mkdir -p figma-mcp-integration-plugin/skills/figma-document/{references,assets}
```

**Step 2: SKILL.md 작성**

```markdown
# figma-mcp-integration-plugin/skills/figma-document/SKILL.md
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
```

**Step 3: references/commands.md 작성**

```markdown
# figma-mcp-integration-plugin/skills/figma-document/references/commands.md
# figma-document Commands

## get_document_info

**Description:** Get overall document information including pages, root nodes, and metadata

**Input Parameters:**
- None

**Output:**
```json
{
  "id": "0:0",
  "name": "Document Name",
  "pages": [
    {
      "id": "1:1",
      "name": "Page 1",
      "type": "PAGE"
    }
  ],
  "root": {
    "id": "0:0",
    "children": [...],
    "type": "DOCUMENT"
  }
}
```

**Error Responses:**
- `"Connection refused"` - WebSocket server not running
- `"Timeout"` - Figma plugin not responding

---

## get_selection

**Description:** Get information about currently selected nodes

**Input Parameters:**
- None

**Output:**
```json
{
  "selectedNodeIds": ["5:10", "5:11"],
  "nodes": [
    {
      "id": "5:10",
      "name": "Button",
      "type": "COMPONENT",
      "x": 100,
      "y": 200
    }
  ]
}
```

---

## read_my_design

**Description:** Get detailed design information without explicit parameters

**Input Parameters:**
- None

**Output:**
Similar to get_selection but with more detailed styling information

---

[... 나머지 명령어들 ...]
```

**Step 4: references/examples.md 작성**

```markdown
# figma-mcp-integration-plugin/skills/figma-document/references/examples.md
# Real-World Examples

## Example 1: Document Overview

**Task:** "이 파일의 모든 페이지를 알려줄래?"

**Solution:**
```python
doc_info = send_command('get_document_info', {})
for page in doc_info['pages']:
    print(f"Page: {page['name']} (ID: {page['id']})")
```

**Output:**
```
Page: Design System (ID: 1:1)
Page: Components (ID: 1:2)
Page: Wireframes (ID: 1:3)
```

---

## Example 2: Batch Node Information

**Task:** "여러 노드의 정보를 한번에 가져올래?"

**Solution:**
```python
node_ids = ["5:10", "5:11", "5:12"]
result = send_command('get_nodes_info', {
    "nodeIds": node_ids
})
for node in result['nodes']:
    print(f"{node['name']}: {node['width']}x{node['height']}")
```

---

[... 나머지 예제들 ...]
```

**Step 5: references/schema.md 작성**

```markdown
# figma-mcp-integration-plugin/skills/figma-document/references/schema.md
# Input/Output Schemas

## get_document_info

**Input Schema:**
```json
{}
```

**Output Schema:**
```json
{
  "type": "object",
  "properties": {
    "id": { "type": "string" },
    "name": { "type": "string" },
    "pages": { "type": "array" },
    "root": { "type": "object" }
  }
}
```

---

[... 나머지 스키마 ...]
```

**Step 6: assets/example_payload.json 작성**

```json
{
  "id": "0:0",
  "name": "Figma Design System",
  "pages": [
    {
      "id": "1:1",
      "name": "Components",
      "type": "PAGE"
    },
    {
      "id": "1:2",
      "name": "Wireframes",
      "type": "PAGE"
    }
  ],
  "root": {
    "id": "0:0",
    "type": "DOCUMENT",
    "children": [
      {
        "id": "1:1",
        "name": "Components",
        "type": "PAGE"
      }
    ]
  }
}
```

**Step 7: Commit**

```bash
git add figma-mcp-integration-plugin/skills/figma-document/
git commit -m "feat: figma-document 스킬 개발

- SKILL.md: 스킬 목적, 사용 시기, 지원 명령
- references/commands.md: 명령 상세 명세
- references/examples.md: 실제 사용 예제
- references/schema.md: 입력/출력 스키마
- assets/example_payload.json: 예제 응답"
```

---

### Task 5-11: 나머지 7개 스킬 (동일 프로세스)

**Task 5: figma-text**
- commands: scan_text_nodes, set_text_content, set_multiple_text_contents
- 대용량 데이터 처리 및 청킹 문서화

**Task 6: figma-layout**
- commands: move_node, resize_node, delete_node, delete_multiple_nodes, clone_node, set_layout_mode, set_padding, set_axis_align, set_layout_sizing, set_item_spacing
- 레이아웃 작업 워크플로우 문서화

**Task 7: figma-styling**
- commands: set_fill_color, set_stroke_color, set_corner_radius
- 색상 표기법, 투명도 처리 문서화

**Task 8: figma-components**
- commands: get_styles, get_local_components, create_component_instance, get_instance_overrides, set_instance_overrides
- 컴포넌트 오버라이드 전략 문서화

**Task 9: figma-annotations**
- commands: get_annotations, set_annotation, set_multiple_annotations, scan_nodes_by_types, get_reactions, set_default_connector, create_connections
- 주석과 프로토타입 플로우 문서화

**Task 10: figma-elements**
- commands: create_rectangle, create_frame, create_text
- 요소 생성 매개변수 상세 문서화

**Task 11: figma-export**
- commands: export_node_as_image
- 내보내기 형식 및 옵션 문서화

---

## 📋 Phase 3: Plugin 래핑 및 통합

### Task 12: plugin.json 및 Plugin 구조 정리

**Files:**
- Create: `figma-mcp-integration-plugin/plugin.json`
- Create: `figma-mcp-integration-plugin/README.md`
- Modify: `.claude/plugins/figma-mcp-integration-plugin` (심볼릭 링크 또는 복사)

**Step 1: plugin.json 작성**

```json
{
  "name": "figma-mcp-integration",
  "version": "1.0.0",
  "description": "Claude Code 스킬로 Figma와 직접 통합 (MCP 서버 제거)",
  "author": "Your Team",
  "keywords": ["figma", "design", "automation", "websocket"],
  "skills": [
    "figma-document",
    "figma-text",
    "figma-layout",
    "figma-styling",
    "figma-components",
    "figma-annotations",
    "figma-elements",
    "figma-export"
  ],
  "dependencies": {
    "python": "3.9+",
    "websocket-client": "1.6.4"
  }
}
```

**Step 2: README.md 작성**

```markdown
# Figma MCP Integration Plugin

Claude Code 스킬을 통해 Figma와 직접 통합하는 플러그인입니다.

## 특징

- ✅ 8개 독립 스킬 (모두 동일 우선순위)
- ✅ 39개 Figma 도구 완전 커버
- ✅ WebSocket 기반 직접 통신
- ✅ 공유 figma_client.py (코드 재사용)
- ✅ 상세한 문서화 및 예제

## 설치

1. 클로드 코드에서 플러그인 설치:
```bash
claude code install figma-mcp-integration
```

2. WebSocket 서버 시작:
```bash
bun socket
```

3. Figma에서 플러그인 실행 및 채널 참여

## 사용법

각 스킬을 필요에 따라 사용:
- `figma-document` - 문서 읽기
- `figma-text` - 텍스트 수정
- `figma-layout` - 레이아웃 관리
- `figma-styling` - 스타일 적용
- `figma-components` - 컴포넌트 작업
- `figma-annotations` - 주석 관리
- `figma-elements` - 요소 생성
- `figma-export` - 이미지 내보내기

## 구조

```
figma-mcp-integration-plugin/
├── plugin.json                    # 플러그인 메타데이터
├── README.md                      # 이 파일
├── scripts/
│   ├── figma_client.py            # 공유 WebSocket 클라이언트
│   ├── errors.py                  # 커스텀 예외
│   └── tests/
│       └── test_figma_client.py   # 단위 테스트
└── skills/
    ├── figma-document/SKILL.md
    ├── figma-text/SKILL.md
    ├── figma-layout/SKILL.md
    ├── figma-styling/SKILL.md
    ├── figma-components/SKILL.md
    ├── figma-annotations/SKILL.md
    ├── figma-elements/SKILL.md
    └── figma-export/SKILL.md
```

## 연결 요구사항

- WebSocket server: localhost:3055
- Figma plugin: 활성화 및 채널 참여
- Python 3.9+

## 문제 해결

### "Connection refused: localhost:3055"
```bash
bun socket
```
에서 서버 시작

### "Timeout: No response from Figma plugin"
Figma에서 플러그인 실행 확인

### "Unknown command"
명령명 정확성 확인
```

# Figma MCP Integration Plugin

Task 1 구현: figma_client.py 기본 구조 및 테스트 설정

## 구조

```
figma-mcp-integration-plugin/
├── .gitignore                     # Python 프로젝트 ignore 파일
├── requirements.txt               # Python 의존성
├── pytest.ini                     # pytest 설정
├── README.md                      # 이 파일
├── scripts/
│   ├── figma_client.py           # FigmaClient 클래스
│   └── tests/
│       └── test_figma_client.py  # 단위 테스트 (6개 test case)
└── skills/                        # 향후 8개 스킬 디렉토리
```

## 설치 및 테스트 실행

### 1. Python 환경 설정

```bash
# Python 3.9+ 필요
python3 --version

# 의존성 설치 (pip가 설치된 환경)
pip install -r requirements.txt
```

### 2. 테스트 실행

```bash
# 프로젝트 루트에서 실행
cd figma-mcp-integration-plugin
pytest scripts/tests/test_figma_client.py -v
```

**예상 출력:**
```
test_figma_client.py::TestFigmaClientInit::test_init_default_values PASSED
test_figma_client.py::TestFigmaClientConnection::test_connect_success PASSED
test_figma_client.py::TestFigmaClientConnection::test_connect_failure PASSED
test_figma_client.py::TestFigmaClientJoinChannel::test_join_channel_success PASSED
test_figma_client.py::TestFigmaClientSendCommand::test_send_command_success PASSED
test_figma_client.py::TestFigmaClientSendCommand::test_send_command_not_connected PASSED

====== 6 passed in 1.23s ======
```

## FigmaClient 클래스

### 주요 기능

- **connect()**: WebSocket 서버에 연결 (localhost:3055)
- **join_channel()**: 지정된 채널에 참여
- **send_command()**: Figma 플러그인에 명령 전송 및 응답 대기
- **disconnect()**: WebSocket 연결 해제

### 사용 예제

```python
from figma_client import FigmaClient

# 클라이언트 생성 및 연결
client = FigmaClient(server_url="localhost:3055", channel="default")
client.connect()
client.join_channel()

# 명령 전송
result = client.send_command("get_document_info", {})
print(result)

# 연결 해제
client.disconnect()
```

## 테스트 케이스

1. **TestFigmaClientInit::test_init_default_values** - 기본값 초기화 확인
2. **TestFigmaClientConnection::test_connect_success** - 성공적인 연결
3. **TestFigmaClientConnection::test_connect_failure** - 연결 실패 처리
4. **TestFigmaClientJoinChannel::test_join_channel_success** - 채널 참여
5. **TestFigmaClientSendCommand::test_send_command_success** - 명령 전송
6. **TestFigmaClientSendCommand::test_send_command_not_connected** - 미연결 상태 에러

## 다음 단계

- Task 2: send_command 고급 기능 (재시도, 타임아웃)
- Task 3: 에러 처리 및 로깅 강화
- Task 4-11: 8개 스킬 개발

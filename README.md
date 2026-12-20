# figma_skill_project

Last updated: 2026-12-20

Figma와 Claude Code/Cursor를 연결해 디자인 조회·수정·내보내기를 자동화하는 MCP 서버, Figma 플러그인, Claude Code 스킬 및 관련 조사·계획 문서를 모아 둔 저장소입니다.

## 주요 기능 및 용도

- **Figma ↔ AI 클라이언트 연결 (`cursor-talk-to-figma-mcp/`)**
  - TypeScript MCP 서버(`src/talk_to_figma_mcp/server.ts`), Figma 플러그인(`src/cursor_mcp_plugin/`), WebSocket 릴레이(`src/socket.ts`)를 포함합니다.
  - WebSocket 서버는 `3055` 포트를 사용하며, Figma 플러그인은 `http://localhost:3055`, `ws://localhost:3055` 개발 도메인을 허용합니다.
  - 문서·선택 조회, 텍스트·레이아웃·스타일·컴포넌트 수정, 주석·연결선, 요소 생성, 이미지 내보내기 등의 MCP 도구를 제공합니다. 전체 도구 목록과 설정은 `cursor-talk-to-figma-mcp/readme.md`를 참고하세요.
- **Claude Code 스킬 기반 Figma 연동 (`figma-mcp-integration-plugin/`)**
  - `plugin.json`에 8개 스킬(`figma-document`, `figma-text`, `figma-layout`, `figma-styling`, `figma-components`, `figma-annotations`, `figma-elements`, `figma-export`)이 등록되어 있습니다.
  - `scripts/figma_client.py`의 `FigmaClient`와 `send_command`가 WebSocket(`ws://localhost:3055`)으로 Figma 플러그인과 명령을 주고받습니다.
  - 각 스킬의 `SKILL.md`와 `references/`에 명령·예제·스키마 문서가 있습니다.
- **Claude Code 작업 환경 및 연구 문서**
  - `.claude/`에 Claude Code 스킬, 명령(`amplifier`, `speckit`), `amplifier` 보조 스크립트가 있습니다.
  - 루트의 `CLAUDE.md`는 저장소 작업 규칙이고, `claude_code_architecture_research.md`, `claude_skills_research_report.md` 및 기타 Claude Code 개발 방법 조사 보고서가 포함되어 있습니다.
  - `docs/plans/`에 `cursor-talk-to-figma-mcp`를 MCP 서버에서 Claude Code 스킬 구조로 리팩터링하기 위한 설계·구현 계획이 있습니다.

## 사용법

### 1. WebSocket 서버 실행 (`cursor-talk-to-figma-mcp`)

`cursor-talk-to-figma-mcp/package.json`의 `socket` 스크립트는 `src/socket.ts`를 실행합니다. Bun이 필요합니다.

```bash
cd cursor-talk-to-figma-mcp
bun install
bun socket
```

Figma 데스크톱 앱에서는 `Plugins > Development > New Plugin > Link existing plugin`으로 `cursor-talk-to-figma-mcp/src/cursor_mcp_plugin/manifest.json`을 선택해 플러그인을 로드할 수 있습니다. Cursor MCP 설정 예시는 `cursor-talk-to-figma-mcp/readme.md`의 `Manual Setup and Installation`을 참고하세요.

### 2. Python 클라이언트로 명령 실행 (`figma-mcp-integration-plugin`)

WebSocket 서버와 Figma 플러그인이 실행 중이고 같은 채널(기본값 `default`)에 참여한 상태에서 사용합니다.

```bash
pip install -r figma-mcp-integration-plugin/requirements.txt
```

```python
import sys
sys.path.insert(0, "figma-mcp-integration-plugin/scripts")
from figma_client import send_command

result = send_command("get_document_info", {})
print(result)
```

`send_command`는 첫 호출 시 `get_client()`로 `ws://localhost:3055`에 연결하고 `default` 채널에 참여합니다. 다른 서버나 채널을 사용하려면 `FigmaClient(server_url=..., channel=...)`를 직접 사용하세요.

## 저장소 구조

```text
.
├── .claude/                         # Claude Code 스킬, 명령, amplifier 도구
├── .serena/                         # Serena 프로젝트 설정
├── cursor-talk-to-figma-mcp/        # MCP 서버 + Figma 플러그인 + WebSocket 서버
├── docs/plans/                      # MCP → Claude Code 스킬 리팩터링 설계/구현 계획
├── figma-mcp-integration-plugin/    # 8개 Figma 스킬 + 공용 Python 클라이언트
├── CLAUDE.md                        # Claude Code 작업 규칙
├── claude_code_architecture_research.md
├── claude_skills_research_report.md
└── Claude_Code_*.md                 # Claude Code 개발 방법 조사 보고서
```

## 요구사항 및 주의사항

- `cursor-talk-to-figma-mcp` 실행에는 Bun이 필요하고, MCP 서버는 `@modelcontextprotocol/sdk`, `ws`, `zod` 등 `package.json`의 의존성을 사용합니다.
- `figma-mcp-integration-plugin`은 Python 3.9+와 `websocket-client==1.6.4`가 필요하며, 테스트에는 `pytest==7.4.3`이 사용됩니다.
- 실제 Figma 조작에는 Figma 데스크톱 앱에서 플러그인을 실행하고 WebSocket 채널에 참여해야 합니다. 서버는 `3055` 포트를 사용합니다.
- Windows + WSL 환경에서 연결이 필요하면 `cursor-talk-to-figma-mcp/readme.md`의 안내에 따라 `src/socket.ts`의 `hostname: "0.0.0.0"` 주석을 해제해야 합니다.
- `figma-mcp-integration-plugin`의 일부 문서에는 예시용 placeholder(`yourusername`, `your-org`)와 계획 단계의 설명이 포함되어 있습니다. 설치·실행 명령은 실제 저장소 스크립트와 매니페스트를 기준으로 확인하세요.
- 루트에는 별도 `LICENSE` 파일이 없습니다. `cursor-talk-to-figma-mcp/LICENSE`는 MIT 라이선스이며 원 프로젝트의 `readme.md`와 라이선스 고지를 포함합니다.

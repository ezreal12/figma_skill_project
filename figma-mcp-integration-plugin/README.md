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

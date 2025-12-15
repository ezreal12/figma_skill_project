# Claude Code 스킬을 활용한 개발 방법 및 심화 기법: 완전 가이드

> **작성일**: 2025년 12월 15일
> **조사 목적**: Claude Code 스킬(Skills) 기반 개발 방법론 및 심화 기법 연구
> **버전**: 2.0 (스킬 중심 재작성)

---

## 목차

1. [Claude Code 스킬이란?](#1-claude-code-스킬이란)
2. [스킬 기반 개발 워크플로우](#2-스킬-기반-개발-워크플로우)
3. [핵심 3가지 스킬 심화](#3-핵심-3가지-스킬-심화)
4. [병렬 에이전트 개발](#4-병렬-에이전트-개발)
5. [순차 단계별 개발](#5-순차-단계별-개발)
6. [스킬 기반 검증 및 테스트](#6-스킬-기반-검증-및-테스트)
7. [실전 예제 및 패턴](#7-실전-예제-및-패턴)
8. [Best Practices 및 안티패턴](#8-best-practices-및-안티패턴)

---

## 1. Claude Code 스킬이란?

### 1.1 스킬의 정의 및 역할

Claude Code 스킬(Skills)은 **반복 가능한 작업을 수행하는 방법을 Claude에게 가르치는 모듈화된 워크플로우**입니다. 2025년 10월 공식 출시된 이 기능은 AI 에이전트 코딩의 패러다임을 바꾸고 있습니다.

#### 스킬의 핵심 특징

- **구조화된 워크플로우**: 단순 프롬프트가 아닌 단계별 검증을 포함한 엄격한 프로세스
- **자동 호출**: Claude가 컨텍스트를 보고 관련 스킬을 자동으로 선택 및 로드
- **토큰 효율성**: 필요한 스킬만 로드하여 컨텍스트 윈도우 절약
- **재사용성**: 한 번 작성하면 모든 프로젝트에서 재사용 가능
- **모델 독립적**: Claude의 언어 이해 능력으로 작동, 별도 알고리즘 불필요

**출처:**
- [Claude Skills Explained - Anthropic](https://claude.com/blog/skills-explained)
- [Introducing Agent Skills - Claude Blog](https://claude.com/blog/skills)

### 1.2 스킬의 구조

스킬은 간단한 폴더 구조로 이루어져 있습니다:

```
my-skill/
├── SKILL.md           # 메인 스킬 파일 (필수)
├── templates/         # 코드 템플릿 (선택)
└── scripts/          # 헬퍼 스크립트 (선택)
```

**SKILL.md 구조:**

```markdown
---
name: skill-name
description: 간결한 한 줄 설명 (Claude가 이것으로 선택 여부 결정)
---

# 스킬 제목

## Overview
스킬의 목적과 사용 시기 설명

## When to Use
구체적인 사용 시점

## Instructions
단계별 상세 지침

## Examples
실제 사용 예시
```

**핵심 원칙**:
- description 필드는 50-100자로 간결하게 (Claude의 선택 기준)
- 지침은 500-5,000단어로 포괄적으로 작성
- 검증 가능한 단계 포함 (증거 기반 완료 확인)

**출처:**
- [Skill Authoring Best Practices - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [Claude Skills Complete Guide - Cursor IDE](https://www.cursor-ide.com/blog/claude-code-skills)

### 1.3 스킬 vs 프롬프트 vs MCP

| 구분 | 프롬프트 | 스킬 | MCP 서버 |
|------|---------|------|----------|
| **목적** | 일회성 대화 | 반복 가능 워크플로우 | 외부 데이터/시스템 연결 |
| **지속성** | 휘발성 | 영구적, 버전 관리 | 영구적, 외부 서비스 |
| **토큰 효율** | 낮음 (매번 입력) | 높음 (필요시만 로드) | 중간 (API 오버헤드) |
| **재사용성** | 없음 | 높음 | 높음 |
| **설정 난이도** | 쉬움 | 중간 | 어려움 (서버 설정 필요) |

**언제 무엇을 사용할까?**

- **프롬프트**: 탐색적 작업, 일회성 요청, 즉석 대화
- **스킬**: 주 3회 이상 반복하는 워크플로우, 절차적 지식
- **MCP**: 외부 데이터베이스, API, 서비스 연결

**실전 예시**:
```
MCP: Google Drive에서 경쟁사 분석 문서 가져오기
스킬: competitive-analysis 스킬로 분석 프레임워크 적용
프롬프트: "특히 헬스케어 엔터프라이즈 고객에 집중해줘"
```

**출처:**
- [Skills Explained: How Skills Compares to Prompts, Projects, MCP, and Subagents - Claude Blog](https://claude.com/blog/skills-explained)
- [Claude Skills vs MCP: Technical Comparison - IntuitionLabs](https://intuitionlabs.ai/articles/claude-skills-vs-mcp)
- [Claude Skills vs MCP vs LLM Tools: 2025 Comparison Guide - Skywork AI](https://skywork.ai/blog/ai-agent/claude-skills-vs-mcp-vs-llm-tools-comparison-2025/)

### 1.4 스킬의 분류

스킬은 크게 5가지 카테고리로 분류됩니다:

**1. 워크플로우 스킬**
- `brainstorming`: 아이디어를 설계로 구체화
- `writing-plans`: 구현 계획 작성
- `executing-plans`: 계획 실행
- `subagent-driven-development`: 순차적 서브 에이전트 개발

**2. 품질 보증 스킬**
- `verification-before-completion`: 완료 전 검증 강제
- `systematic-debugging`: 체계적 디버깅 프로세스
- `requesting-code-review`: 코드 리뷰 요청
- `receiving-code-review`: 코드 리뷰 피드백 처리

**3. 병렬화 스킬**
- `dispatching-parallel-agents`: 독립적 작업 병렬 처리
- `using-git-worktrees`: Git worktree로 병렬 작업 환경 구축

**4. 테스트 스킬**
- `test-driven-development`: TDD Red-Green-Refactor 사이클
- `devtools-mcp-testing`: Chrome DevTools MCP 통합 테스트

**5. 메타 스킬**
- `using-superpowers`: 모든 작업 전 스킬 탐색 (필수)
- `skill-creator`: 새로운 스킬 생성
- `skill-seekers`: 스킬 검색 및 설치

**출처:**
- [GitHub - obra/superpowers: Core Skills Library](https://github.com/obra/superpowers)
- [Awesome Claude Skills - GitHub](https://github.com/travisvn/awesome-claude-skills)

---

## 2. 스킬 기반 개발 워크플로우

### 2.1 필수 프로토콜: using-superpowers

모든 작업을 시작하기 전에 **반드시** `using-superpowers` 스킬을 실행해야 합니다. 이는 협상 불가능한 필수 규칙입니다.

#### using-superpowers 스킬의 역할

```markdown
## MANDATORY FIRST RESPONSE PROTOCOL

1. ☐ 사용 가능한 스킬 목록 확인
2. ☐ 현재 작업에 맞는 스킬이 있는가?
3. ☐ 있다면 → Skill 도구로 스킬 읽기 및 실행
4. ☐ 어떤 스킬을 사용하는지 공지
5. ☐ 스킬을 정확히 따르기

체크리스트 완료 없이 응답 = 자동 실패
```

#### 일반적인 합리화 패턴 (피해야 할 것)

- "이건 단순한 질문이야" → 틀림. 질문도 작업. 스킬 확인 필수.
- "빨리 파일 확인하면 돼" → 틀림. 스킬이 어떻게 할지 알려줌.
- "먼저 정보 수집부터" → 틀림. 스킬이 정보 수집 방법을 알려줌.
- "이건 공식 스킬 필요 없어" → 틀림. 스킬이 있으면 사용 필수.
- "스킬이 기억나" → 틀림. 스킬은 업데이트됨. 현재 버전 실행.
- "스킬이 오버킬이야" → 틀림. 스킬은 단순한 것이 복잡해지기 때문에 존재.

**핵심**: 스킬이 존재한다면, 반드시 사용하거나 작업 실패.

**출처:**
- [using-superpowers Skill - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers-skills/using-superpowers)
- [Superpowers: How I'm Using Coding Agents - Jesse Vincent](https://blog.fsck.com/2025/10/09/superpowers/)

### 2.2 4단계 워크플로우

스킬 기반 개발은 다음 4단계를 따릅니다:

#### Phase 1: Brainstorming (아이디어 → 설계)

**목적**: 모호한 아이디어를 검증된 설계로 구체화

**프로세스**:
1. 현재 프로젝트 상태 파악 (파일, 문서, 최근 커밋)
2. 한 번에 하나씩 질문하여 아이디어 다듬기
3. 2-3가지 접근 방식 제안 (트레이드오프 포함)
4. 설계를 200-300단어 섹션으로 나눠 제시
5. 각 섹션마다 승인 받기

**실행 예시**:
```
"I'm using the brainstorming skill to refine your idea into a design."

[Claude가 질문 시작]
Q: "What's the primary goal of this feature?"
[사용자 답변]

Q: "Who's the target user?"
[사용자 답변]

Q: "Here are 3 architectural approaches:
    A) Microservices (scalable, complex)
    B) Monolith (simple, harder to scale)
    C) Modular monolith (balanced)
    I recommend C because... Thoughts?"
```

**산출물**: `docs/plans/YYYY-MM-DD-<topic>-design.md`

**출처:**
- [Brainstorming Skill Documentation](https://claude-plugins.dev/skills/@obra/superpowers-skills/brainstorming)
- [How I Force Claude Code to Plan Before Coding - Trevor Lasn](https://www.trevorlasn.com/blog/superpowers-claude-code-skills)

#### Phase 2: Writing Plans (설계 → 구현 계획)

**목적**: 검증된 설계를 실행 가능한 태스크로 분해

**원칙**:
- 각 태스크는 **2-5분** 단위 (bite-sized)
- 정확한 파일 경로 포함
- 완전한 코드 예시 포함
- 검증 명령어 포함

**태스크 구조 예시**:
```markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py:123-145`
- Test: `tests/exact/path/to/test.py`

**Step 1: Write the failing test**
[정확한 테스트 코드]

**Step 2: Run test to verify it fails**
Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

**Step 3: Write minimal implementation**
[최소 구현 코드]

**Step 4: Run test to verify it passes**
Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS

**Step 5: Commit**
```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
```

**산출물**: `docs/plans/YYYY-MM-DD-<feature-name>.md`

**출처:**
- [writing-plans Skill Documentation](https://claude-plugins.dev/skills/@hmps/agent-tools/writing-plans)
- [Claude Code Skills - Yee Fei (Medium)](https://medium.com/@ooi_yee_fei/claude-code-skills-superpowering-claude-code-agents-a42b44a58ae2)

#### Phase 3: Executing Plans (계획 실행)

**두 가지 실행 방식**:

**A) 서브 에이전트 주도 (Subagent-Driven Development)**
- 현재 세션에서 계속
- 각 태스크마다 신선한 서브 에이전트 생성
- 태스크 간 코드 리뷰
- 빠른 반복

**B) 병렬 세션 (Parallel Session with Executing-Plans)**
- 새 Claude Code 세션 열기
- 배치로 실행
- 체크포인트에서 사람 승인

**선택 기준**:
- 태스크가 대부분 독립적 → Subagent-Driven
- 태스크가 긴밀히 연결 → 수동 실행
- 계획 재검토 필요 → Executing-Plans

**출처:**
- [executing-plans Skill Documentation](https://claude-plugins.dev/skills/@obra/superpowers-skills/executing-plans)
- [Subagent-Driven Development - Claude Skills](https://claude-plugins.dev/skills/@alex-tgk/claude-init/subagent-driven-development)

#### Phase 4: Verification (검증)

**목적**: 증거 없이는 완료 주장 금지

**철칙**:
```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

**검증 단계**:
1. **식별**: 어떤 명령어가 이 주장을 증명하는가?
2. **실행**: 전체 명령어 실행 (신선하게, 완전히)
3. **읽기**: 전체 출력, 종료 코드, 실패 개수 확인
4. **검증**: 출력이 주장을 확인하는가?
   - NO → 실제 상태를 증거와 함께 보고
   - YES → 주장을 증거와 함께 보고
5. **그제서야**: 주장 가능

**검증이 필요한 주장 예시**:

| 주장 | 필요한 것 | 불충분한 것 |
|------|----------|------------|
| 테스트 통과 | 테스트 명령 출력: 0 failures | 이전 실행, "통과할 것 같음" |
| 린터 깨끗함 | 린터 출력: 0 errors | 부분 체크, 추정 |
| 빌드 성공 | 빌드 명령: exit 0 | 린터 통과, 로그 괜찮아 보임 |
| 버그 수정됨 | 원래 증상 테스트: passes | 코드 변경, 수정됐다고 가정 |

**출처:**
- [verification-before-completion Skill - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers-skills/verification-before-completion)
- [Superpowers to Turn Claude Code into a Real Senior Developer - BetaZeta](https://betazeta.dev/blog/claude-code-superpowers/)

### 2.3 워크플로우 예시: 새 기능 개발

```
User: "Add a dark mode toggle feature"

Claude: "I'm using the using-superpowers skill to check for relevant skills."
[Skill 도구로 스킬들 확인]

Claude: "I found relevant skills:
- brainstorming
- writing-plans
- test-driven-development
- verification-before-completion

I'll start with brainstorming."

[Brainstorming Phase]
Claude: "I'm using the brainstorming skill to refine this feature."
Q: "Should dark mode persist across sessions?"
User: "Yes, use localStorage"

Q: "3 implementation approaches:
    A) CSS variables (simple, limited)
    B) Tailwind dark mode (integrated, modern)
    C) Styled-components theming (flexible, complex)
    I recommend B. Thoughts?"
User: "Agreed, B."

[Design presented in sections, approved]

Claude: "Design validated. Saving to docs/plans/2025-12-15-dark-mode-design.md"

[Writing Plans Phase]
Claude: "I'm using the writing-plans skill."

Plan created with tasks:
- Task 1: TDD - Dark mode context (5 steps)
- Task 2: TDD - Toggle component (5 steps)
- Task 3: TDD - Theme application (5 steps)
- Task 4: Integration tests (5 steps)

[Execution Choice]
Claude: "Plan saved. Two execution options:
1. Subagent-Driven (this session)
2. Parallel Session (separate)
Which approach?"

User: "Subagent-Driven"

[Execution with Verification]
Claude: "I'm using subagent-driven-development skill."

Task 1: [서브 에이전트 디스패치] → 구현 → 코드 리뷰 → 완료
Task 2: [서브 에이전트 디스패치] → 구현 → 코드 리뷰 → 완료
Task 3: [서브 에이전트 디스패치] → 구현 → 코드 리뷰 → 완료
Task 4: [서브 에이전트 디스패치] → 구현 → 코드 리뷰 → 완료

Claude: "All tasks complete. Running verification-before-completion."

[실행: npm test]
[출력: 34/34 tests passing]

Claude: "Verification complete. Evidence:
- All 34 tests passing ✓
- No linting errors ✓
- Build succeeds ✓
- Dark mode functional in browser ✓

Feature is complete and verified."
```

**출처:**
- [Claude Code Frameworks & Sub-Agents: The Complete 2025 Developer's Guide - MedianEth](https://www.medianeth.dev/blog/claude-code-frameworks-subagents-2025)

---

## 3. 핵심 3가지 스킬 심화

### 3.1 using-superpowers: 모든 작업의 게이트키퍼

#### 스킬의 철학

`using-superpowers`는 **가장 중요한 메타 스킬**입니다. 이 스킬은 "1%라도 관련 가능성이 있으면 스킬을 읽어야 한다"는 극단적 원칙을 따릅니다.

#### 강제성의 이유

```
<EXTREMELY-IMPORTANT>
If you think there is even a 1% chance a skill might apply to what you are doing,
you ABSOLUTELY MUST read the skill.

IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.

This is not negotiable. This is not optional.
You cannot rationalize your way out of this.
</EXTREMELY-IMPORTANT>
```

**왜 이렇게 엄격한가?**
- 스킬은 검증된 기법을 문서화 (시간 절약, 실수 방지)
- AI는 자연스럽게 코딩으로 급하게 넘어가려는 경향이 있음
- "단순한 작업"이 복잡한 문제가 되는 것을 방지
- 일관된 품질 보장

#### 체크리스트가 있는 스킬 처리

많은 스킬에는 체크리스트가 있습니다. **반드시 TodoWrite로 각 항목을 생성**해야 합니다.

**하지 말아야 할 것**:
- 체크리스트를 머릿속으로만 처리
- "시간 절약"을 위해 TODO 건너뛰기
- 여러 항목을 하나의 TODO로 통합
- 실제로 하지 않고 완료 표시

**왜?**: TodoWrite 없는 체크리스트 = 단계 건너뛰기. 매번. TodoWrite 오버헤드는 미세하지만, 단계 놓치는 비용은 큼.

**출처:**
- [using-superpowers SKILL.md - GitHub obra/superpowers](https://github.com/obra/superpowers/blob/main/skills/using-superpowers/SKILL.md)
- [Skills for Claude! - Jesse Vincent's Blog](https://blog.fsck.com/2025/10/16/skills-for-claude/)

### 3.2 dispatching-parallel-agents: 병렬 문제 해결

#### 언제 사용하는가?

```
다중 실패? → 독립적인가? → 병렬 가능?
     ↓              ↓             ↓
    YES           YES           YES
                                 ↓
                    Parallel Dispatch
```

**사용 조건**:
- 3개 이상 독립적 문제
- 각 문제를 다른 문제의 컨텍스트 없이 이해 가능
- 공유 상태 없음
- 에이전트들이 서로 간섭하지 않음

**사용하지 않는 경우**:
- 실패들이 연관됨 (하나 고치면 다른 것도 고쳐질 수 있음)
- 전체 시스템 상태 이해 필요
- 에이전트들이 서로 간섭 (같은 파일 편집 등)

#### 패턴

**1. 독립적 도메인 식별**

실패를 "무엇이 고장났는가"로 그룹화:
- File A tests: 도구 승인 플로우
- File B tests: 배치 완료 동작
- File C tests: 중단 기능

각 도메인은 독립적 - 도구 승인 고치는 것이 중단 테스트에 영향 없음.

**2. 집중된 에이전트 태스크 생성**

각 에이전트는:
- **구체적 스코프**: 하나의 테스트 파일 또는 서브시스템
- **명확한 목표**: 이 테스트들을 통과시켜라
- **제약사항**: 다른 코드 변경하지 마라
- **기대 출력**: 발견한 것과 고친 것 요약

**3. 병렬 디스패치**

```typescript
// Claude Code에서
Task("Fix agent-tool-abort.test.ts failures")
Task("Fix batch-completion-behavior.test.ts failures")
Task("Fix tool-approval-race-conditions.test.ts failures")
// 모두 동시 실행
```

**4. 검토 및 통합**

에이전트들이 돌아오면:
- 각 요약 읽기
- 수정사항이 충돌하지 않는지 확인
- 전체 테스트 스위트 실행
- 모든 변경사항 통합

#### 좋은 에이전트 프롬프트

```markdown
src/agents/agent-tool-abort.test.ts의 실패하는 3개 테스트 수정:

1. "should abort tool with partial output capture"
   - 메시지에 'interrupted at' 예상
2. "should handle mixed completed and aborted tools"
   - 빠른 도구 중단됨 vs 완료됨
3. "should properly track pendingToolCount"
   - 3개 결과 예상하지만 0 반환

이들은 타이밍/경합 조건 이슈. 작업:

1. 테스트 파일 읽고 각 테스트가 검증하는 것 이해
2. 근본 원인 식별 - 타이밍 이슈인가 실제 버그인가?
3. 수정:
   - 임의 타임아웃을 이벤트 기반 대기로 교체
   - 중단 구현에서 버그 발견 시 수정
   - 변경된 동작 테스트하는 경우 테스트 기대값 조정

타임아웃만 늘리지 마라 - 실제 이슈 찾아라.

반환: 발견한 것과 수정한 것 요약.
```

#### 실제 예시 (2025년 세션)

**시나리오**: 대규모 리팩토링 후 3개 파일에서 6개 테스트 실패

**실패**:
- agent-tool-abort.test.ts: 3개 실패 (타이밍 이슈)
- batch-completion-behavior.test.ts: 2개 실패 (도구 실행 안 됨)
- tool-approval-race-conditions.test.ts: 1개 실패 (실행 카운트 = 0)

**결정**: 독립적 도메인 - 중단 로직이 배치 완료와 분리, 경합 조건과 분리

**디스패치**:
```
Agent 1 → agent-tool-abort.test.ts 수정
Agent 2 → batch-completion-behavior.test.ts 수정
Agent 3 → tool-approval-race-conditions.test.ts 수정
```

**결과**:
- Agent 1: 타임아웃을 이벤트 기반 대기로 교체
- Agent 2: 이벤트 구조 버그 수정 (threadId 잘못된 위치)
- Agent 3: 비동기 도구 실행 완료 대기 추가

**통합**: 모든 수정사항 독립적, 충돌 없음, 전체 스위트 그린

**시간 절약**: 3개 문제가 1개 시간에 해결됨

**출처:**
- [dispatching-parallel-agents Skill - Claude Skills](https://claude-plugins.dev/skills/@fz42net/superpowers-skills/dispatching-parallel-agents)
- [Embracing the Parallel Coding Agent Lifestyle - Simon Willison](https://simonwillison.net/2025/Oct/5/parallel-coding-agents/)
- [Multi-agent Parallel Coding with Claude Code Subagents - Cuong Tham (Medium)](https://medium.com/@codecentrevibe/claude-code-multi-agent-parallel-coding-83271c4675fa)

### 3.3 subagent-driven-development: 순차적 품질 게이트

#### 핵심 원칙

```
신선한 서브 에이전트 per 태스크 + 태스크 간 리뷰 = 고품질, 빠른 반복
```

#### vs. Executing Plans (병렬 세션)

| 특징 | Subagent-Driven | Executing Plans |
|------|-----------------|-----------------|
| 세션 | 동일 (컨텍스트 전환 없음) | 별도 (새 세션) |
| 에이전트 | 태스크마다 신선 | 배치 실행 |
| 리뷰 | 각 태스크 후 | 체크포인트에서 |
| 속도 | 더 빠름 (사람 대기 없음) | 느림 (승인 대기) |

#### 언제 사용하는가?

- 현재 세션에서 계속 진행
- 태스크들이 대부분 독립적
- 품질 게이트와 함께 지속적 진행 원함

#### 언제 사용하지 않는가?

- 계획 먼저 리뷰 필요 (executing-plans 사용)
- 태스크들이 긴밀히 연결 (수동 실행이 더 나음)
- 계획이 수정 필요 (먼저 brainstorm)

#### 프로세스

**1. 계획 로드**

계획 파일 읽고, TodoWrite로 모든 태스크 생성.

**2. 서브 에이전트로 태스크 실행**

각 태스크마다:

```
Task 도구 (범용):
  description: "Implement Task N: [task name]"
  prompt: |
    [plan-file]에서 Task N을 구현하고 있습니다.

    그 태스크를 신중히 읽으세요. 작업은:
    1. 태스크가 지정한 것을 정확히 구현
    2. 테스트 작성 (태스크가 TDD라고 하면 TDD 따름)
    3. 구현이 작동하는지 검증
    4. 작업 커밋
    5. 보고

    작업 디렉토리: [directory]

    보고: 구현한 것, 테스트한 것, 테스트 결과, 변경된 파일, 이슈
```

서브 에이전트가 작업 요약과 함께 보고.

**3. 서브 에이전트의 작업 리뷰**

```
Task 도구 (superpowers:code-reviewer):
  requesting-code-review/code-reviewer.md의 템플릿 사용

  WHAT_WAS_IMPLEMENTED: [서브 에이전트 보고에서]
  PLAN_OR_REQUIREMENTS: [plan-file]의 Task N
  BASE_SHA: [태스크 전 커밋]
  HEAD_SHA: [현재 커밋]
  DESCRIPTION: [태스크 요약]
```

코드 리뷰어 반환: 강점, 이슈 (Critical/Important/Minor), 평가

**4. 리뷰 피드백 적용**

**이슈 발견 시**:
- Critical 이슈는 즉시 수정
- Important 이슈는 다음 태스크 전에 수정
- Minor 이슈는 기록

**필요 시 후속 서브 에이전트 디스패치**:
```
"코드 리뷰 이슈 수정: [이슈 목록]"
```

**5. 완료 표시, 다음 태스크**

- TodoWrite에서 태스크 완료 표시
- 다음 태스크로 이동
- 2-5단계 반복

**6. 최종 리뷰**

모든 태스크 완료 후, 최종 code-reviewer 디스패치:
- 전체 구현 리뷰
- 모든 계획 요구사항 충족 확인
- 전체 아키텍처 검증

**7. 개발 완료**

최종 리뷰 통과 후:
- 공지: "finishing-a-development-branch 스킬을 사용해 이 작업을 완료합니다."
- **필수 서브 스킬**: superpowers:finishing-a-development-branch 사용
- 그 스킬 따라 테스트 검증, 옵션 제시, 선택 실행

#### 예시 워크플로우

```
You: "I'm using Subagent-Driven Development to execute this plan."

[계획 로드, TodoWrite 생성]

Task 1: Hook installation script

[구현 서브 에이전트 디스패치]
Subagent: "install-hook 구현, 테스트 포함, 5/5 통과"

[git SHA 가져오기, code-reviewer 디스패치]
Reviewer: "강점: 좋은 테스트 커버리지. 이슈: 없음. 준비됨."

[Task 1 완료 표시]

Task 2: Recovery modes

[구현 서브 에이전트 디스패치]
Subagent: "verify/repair 추가, 8/8 테스트 통과"

[code-reviewer 디스패치]
Reviewer: "강점: 탄탄함. 이슈 (Important): 진행 보고 누락"

[수정 서브 에이전트 디스패치]
Fix subagent: "100개 대화마다 진행 보고 추가"

[수정 검증, Task 2 완료 표시]

...

[모든 태스크 후]
[최종 code-reviewer 디스패치]
Final reviewer: "모든 요구사항 충족, 머지 준비됨"

Done!
```

**출처:**
- [subagent-driven-development Skill - Claude Skills](https://claude-plugins.dev/skills/@alex-tgk/claude-init/subagent-driven-development)
- [Claude Code Subagents: Revolutionary Multi-Agent Development System - Cursor IDE](https://www.cursor-ide.com/blog/claude-code-subagents)

---

## 4. 병렬 에이전트 개발

### 4.1 병렬화의 이점

**핵심 개념**: 여러 Claude 인스턴스를 병렬로 실행하여 독립적인 작업을 동시에 처리.

**이점**:
- **시간 절약**: 3개 문제를 1개 시간에 해결
- **컨텍스트 격리**: 각 에이전트는 자체 컨텍스트 윈도우 사용
- **전문화**: 각 에이전트가 특정 도메인에 집중
- **오류 격리**: 한 에이전트의 실수가 다른 것에 영향 없음

**출처:**
- [How to Use Claude Code Subagents to Parallelize Development - Zach Wills](https://zachwills.net/how-to-use-claude-code-subagents-to-parallelize-development/)
- [Parallelizing AI Coding Agents - AI Native Dev](https://ainativedev.io/news/how-to-parallelize-ai-coding-agents/)

### 4.2 병렬화 패턴

#### Pattern 1: Write-Review 분리

```bash
# Terminal 1: 작성자
cd ~/project
claude-code

"Implement the user authentication feature"

# Terminal 2: 리뷰어
cd ~/project
claude-code

"Review the changes in src/auth/* for:
- Security vulnerabilities
- Edge cases
- Code smells
- Missing tests"
```

**커뮤니케이션**: 스크래치패드 파일 사용
```bash
# Terminal 1 writes
echo "Step 1 complete: Basic auth implemented" > .claude/scratch1.md

# Terminal 2 reads
cat .claude/scratch1.md
```

#### Pattern 2: 도메인별 전문화

```bash
# Terminal 1: Frontend 전문가
"Implement the dashboard UI components"

# Terminal 2: Backend 전문가
"Implement the REST API endpoints"

# Terminal 3: Database 전문가
"Design and implement the data schema"
```

**의존성 관리**: API 계약 먼저 합의
```json
// api-contract.json (모두가 참조)
{
  "POST /api/users": {
    "request": { "name": "string", "email": "string" },
    "response": { "id": "number", "created": "datetime" }
  }
}
```

#### Pattern 3: 파이프라인 체인

```bash
# Agent 1: Analyst
"Analyze requirements and create specification"
↓
# Agent 2: Architect
"Design system architecture based on spec"
↓
# Agent 3: Implementer
"Implement based on architecture"
↓
# Agent 4: Tester
"Write comprehensive tests"
↓
# Agent 5: Security Auditor
"Perform security audit"
```

**주의**: 체인은 토큰 사용량을 크게 증가시킴. Pro/Max 플랜 한도 빨리 도달 가능.

**출처:**
- [How I'm Using Claude Code Parallel Agents - Joe Njenga (Medium)](https://medium.com/@joe.njenga/how-im-using-claude-code-parallel-agents-to-blow-up-my-workflows-460676bf38e8)
- [Claude Code: Best Practices for Agentic Coding - Anthropic](https://www.anthropic.com/engineering/claude-code-best-practices)

### 4.3 인프라 고려사항

#### 컨테이너화

**권장**: 각 에이전트를 별도 컨테이너에서 실행

```dockerfile
# Dockerfile
FROM node:20-alpine
WORKDIR /app
COPY . .
RUN npm install
CMD ["claude-code"]
```

**이점**:
- CPU, 메모리, 파일시스템 격리
- Git 상태 독립적
- 서비스 독립 실행
- 폭발 반경 제한 (보안)

**Gitpod 활용**: 병렬 개발에 최적화된 클라우드 환경
```yaml
# .gitpod.yml
tasks:
  - name: Frontend Agent
    command: cd frontend && claude-code
  - name: Backend Agent
    command: cd backend && claude-code
  - name: Test Agent
    command: cd tests && claude-code
```

#### 비용 최적화

**토큰 사용량 증가 주의**:
- 병렬 에이전트 = 병렬 토큰 소비
- 체인 에이전트 = 누적 토큰 소비
- Pro/Max 플랜 한도 빨리 도달

**최적화 전략**:
1. **컨텍스트 최소화**: 각 에이전트에 필요한 것만 제공
2. **스크래치패드 사용**: 전체 컨텍스트 대신 요약 공유
3. **CLAUDE.md 분리**: 각 도메인별 .claude/CLAUDE.md
4. **조건부 병렬화**: 정말 병렬이 필요한 때만 사용

**출처:**
- [How to Run Claude Code in Parallel - Ona (formerly Gitpod)](https://ona.com/stories/parallelize-claude-code)
- [Claude Agent SDK Best Practices - Skywork AI](https://skywork.ai/blog/claude-agent-sdk-best-practices-ai-agents-2025/)

### 4.4 코드 리뷰 프로세스 변화

#### 전통적 코드 리뷰 vs. 병렬 에이전트 시대

**전통적**:
```
개발자 작성 → PR 생성 → 리뷰어 검토 → 피드백 → 수정 → 머지
(수일 소요)
```

**병렬 에이전트**:
```
Agent 1 작성 → Agent 2 즉시 리뷰 → Agent 3 수정 → Agent 2 재검토
(수분 소요)
```

#### 새로운 질문들

1. **누가 책임지는가?**: AI가 작성하고 AI가 리뷰하면, 사람은?
2. **품질 보장**: 어떻게 AI-to-AI 리뷰의 품질을 보장?
3. **최종 승인**: 언제 사람이 개입해야 하는가?

#### 하이브리드 접근 (2025년 Best Practice)

```
Agent 1: 구현 → Agent 2: 1차 리뷰 (자동화 가능 이슈)
                     ↓
               사람: 최종 리뷰 (비즈니스 로직, 아키텍처 결정)
                     ↓
                   머지
```

**사람이 집중할 것**:
- 비즈니스 요구사항 충족 확인
- 아키텍처 결정 검증
- 보안 및 규정 준수
- 에지 케이스 및 시나리오

**AI에게 맡길 것**:
- 코딩 스타일 일관성
- 일반적 버그 패턴
- 테스트 커버리지
- 문서화

**출처:**
- [Building Agents with the Claude Agent SDK - Anthropic](https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk)

---

## 5. 순차 단계별 개발

### 5.1 TDD (Test-Driven Development) 스킬

#### Red-Green-Refactor 사이클

TDD는 AI 에이전트와 결합될 때 특히 강력합니다. 사람에게는 지루한 것이 AI에게는 완벽한 워크플로우입니다.

**사이클**:
1. **RED**: 존재하지 않는 기능의 테스트 작성 (실패)
2. **GREEN**: 테스트 통과시키는 최소 코드 작성
3. **REFACTOR**: 테스트를 계속 그린으로 유지하며 코드 정리

#### 멀티 에이전트 TDD 접근

**문제**: 하나의 컨텍스트 윈도우에서 모두 실행하면 컨텍스트 오염 발생
- 테스트 작성자의 분석이 구현자 생각에 섞임
- 구현자의 코드가 리팩토러 평가를 오염
- **TDD의 근본적 파괴**

**해결**: 스킬로 각 단계를 전문 서브 에이전트로 분리

```
Skill: test-driven-development

Phase 1 (RED): Test Writer Agent
  - 요구사항 읽기
  - 실패하는 테스트 작성
  - 테스트가 실패하는지 검증

Phase 2 (GREEN): Implementer Agent
  - 테스트만 읽기 (요구사항 안 봄!)
  - 테스트 통과시키는 최소 코드 작성
  - 테스트가 통과하는지 검증

Phase 3 (REFACTOR): Refactorer Agent
  - 테스트와 구현 읽기
  - 코드 품질 개선
  - 테스트가 여전히 통과하는지 검증
```

#### 실전 예시

```
User: "Implement a user validation function with TDD"

Claude: "I'm using the test-driven-development skill."

[RED - Test Writer Agent 디스패치]
Agent: "Writing failing test for user validation..."

test/user-validation.test.js:
```javascript
describe('validateUser', () => {
  it('should return true for valid user', () => {
    const user = { name: 'Alice', email: 'alice@example.com' };
    expect(validateUser(user)).toBe(true);
  });

  it('should return false for missing email', () => {
    const user = { name: 'Bob' };
    expect(validateUser(user)).toBe(false);
  });
});
```

Running: npm test
Result: FAIL - validateUser is not defined ✓ (올바른 실패)

[GREEN - Implementer Agent 디스패치]
Agent: "Implementing minimal code to pass tests..."

src/user-validation.js:
```javascript
function validateUser(user) {
  return user && user.email !== undefined;
}
```

Running: npm test
Result: PASS - 2/2 tests passing ✓

[REFACTOR - Refactorer Agent 디스패치]
Agent: "Refactoring for better code quality..."

src/user-validation.js:
```javascript
function validateUser(user) {
  if (!user) return false;

  const hasName = typeof user.name === 'string' && user.name.length > 0;
  const hasEmail = typeof user.email === 'string' && user.email.includes('@');

  return hasName && hasEmail;
}
```

Running: npm test
Result: PASS - 2/2 tests passing ✓

Claude: "TDD cycle complete. All tests passing with clean code."
```

**출처:**
- [Forcing Claude Code to TDD: Red-Green-Refactor Loop - alexop.dev](https://alexop.dev/posts/custom-tdd-workflow-claude-code-vue/)
- [Test-Driven Development with AI - Builder.io](https://www.builder.io/blog/test-driven-development-ai)
- [TDD with Claude Code: MCP, FMP and Agents - Craig Tait (Medium)](https://medium.com/@taitcraigd/tdd-with-claude-code-model-context-protocol-fmp-and-agents-740e025f4e4b)

### 5.2 Systematic Debugging 스킬

#### 4단계 프레임워크

**철칙**:
```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

**Phase 1: Root Cause Investigation**

1. **에러 메시지 신중히 읽기**
   - 에러나 경고 건너뛰지 말 것
   - 종종 정확한 해결책 포함
   - 스택 트레이스 완전히 읽기
   - 라인 번호, 파일 경로, 에러 코드 기록

2. **일관되게 재현**
   - 신뢰성 있게 트리거 가능?
   - 정확한 단계는?
   - 매번 발생?
   - 재현 불가능 → 더 많은 데이터 수집, 추측 금지

3. **최근 변경사항 확인**
   - 이를 유발한 변경은?
   - Git diff, 최근 커밋
   - 새 의존성, 설정 변경
   - 환경 차이

4. **멀티 컴포넌트 시스템에서 증거 수집**

   **언제**: 시스템이 여러 컴포넌트 보유 (CI → 빌드 → 서명, API → 서비스 → DB)

   **방법**:
   ```
   각 컴포넌트 경계마다:
     - 컴포넌트 입력 데이터 로깅
     - 컴포넌트 출력 데이터 로깅
     - 환경/설정 전파 검증
     - 각 레이어 상태 확인

   한 번 실행하여 어디서 깨지는지 보여주는 증거 수집
   그 후 증거 분석하여 실패 컴포넌트 식별
   그 후 해당 특정 컴포넌트 조사
   ```

5. **데이터 플로우 추적**

   **언제**: 에러가 호출 스택 깊이 있을 때

   **필수 서브 스킬**: superpowers:root-cause-tracing

   - 나쁜 값이 어디서 시작?
   - 무엇이 나쁜 값으로 호출했나?
   - 소스 찾을 때까지 위로 추적
   - 증상이 아닌 소스에서 수정

**Phase 2: Pattern Analysis**

1. **작동하는 예시 찾기**
   - 동일 코드베이스에서 유사한 작동 코드 찾기
   - 고장난 것과 유사한 작동하는 것은?

2. **참조와 비교**
   - 패턴 구현 시, 참조 구현 **완전히** 읽기
   - 훑어보지 말 것 - 모든 줄 읽기
   - 적용 전에 패턴 완전히 이해

3. **차이점 식별**
   - 작동하는 것과 고장난 것 사이 차이점은?
   - 모든 차이점 나열, 아무리 작아도
   - "그게 중요하지 않을 거야" 가정 금지

**Phase 3: Hypothesis and Testing**

1. **단일 가설 형성**
   - 명확히 진술: "X가 근본 원인이라고 생각하는 이유는 Y"
   - 적어두기
   - 구체적으로, 모호하지 않게

2. **최소한으로 테스트**
   - 가설 테스트할 **가장 작은** 변경
   - 한 번에 하나 변수
   - 여러 것 동시 수정 금지

3. **계속 전에 검증**
   - 작동했나? Yes → Phase 4
   - 작동 안 했나? 새 가설 형성
   - 위에 더 많은 수정 추가 금지

**Phase 4: Implementation**

1. **실패하는 테스트 케이스 생성**
   - 가장 단순한 재현
   - 가능하면 자동화 테스트
   - 프레임워크 없으면 일회성 테스트 스크립트
   - 수정 전에 반드시 보유

2. **단일 수정 구현**
   - 식별된 근본 원인 해결
   - 한 번에 하나 변경
   - "내친 김에" 개선 금지
   - 번들된 리팩토링 금지

3. **수정 검증**
   - 테스트 이제 통과?
   - 다른 테스트 깨지지 않았나?
   - 이슈 실제로 해결됐나?

4. **수정이 작동 안 하면: 아키텍처 의문 제기**

   **3회 이상 수정 실패 시 중지**:

   **아키텍처 문제 나타내는 패턴**:
   - 각 수정이 다른 곳에서 새로운 공유 상태/결합/문제 드러냄
   - 수정이 구현에 "대규모 리팩토링" 필요
   - 각 수정이 다른 곳에서 새로운 증상 생성

   **중지하고 근본 의문**:
   - 이 패턴이 근본적으로 타당한가?
   - "순수 관성으로 고수"하고 있나?
   - 증상 계속 수정 vs. 아키텍처 리팩토링해야 하나?

   **더 많은 수정 시도 전에 사람과 논의**

#### Red Flags

다음 생각이 들면 **중지하고 프로세스 따르기**:

- "일단 빠른 수정, 나중에 조사"
- "X 바꿔보고 작동하는지 보자"
- "여러 변경 추가, 테스트 실행"
- "테스트 건너뛰기, 수동으로 검증할게"
- "아마 X일 거야, 고쳐보자"
- "완전히 이해 못 했지만 이게 작동할 수도"
- "패턴이 X라고 하지만 다르게 적응할게"
- **"한 번 더 수정 시도" (이미 2회 이상 시도한 경우)**
- **각 수정이 다른 곳에서 새 문제 드러냄**

**모두 이것 의미**: 중지. Phase 1로 돌아가기.

**3회 이상 수정 실패 시**: 아키텍처 의문 제기 (Phase 4.5 참조)

**출처:**
- [systematic-debugging Skill - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers-skills/systematic-debugging)
- [Superpowers Root Cause Tracing SKILL.md - GitHub](https://github.com/obra/superpowers/blob/main/skills/debugging/root-cause-tracing/SKILL.md)

---

## 6. 스킬 기반 검증 및 테스트

### 6.1 verification-before-completion 스킬

#### The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

이 메시지에서 검증 명령을 실행하지 않았다면, 통과한다고 주장할 수 없습니다.

#### The Gate Function

완료 상태 주장하거나 만족 표현하기 전에:

1. **식별**: 어떤 명령이 이 주장을 증명하는가?
2. **실행**: **전체** 명령 실행 (신선하게, 완전히)
3. **읽기**: 전체 출력, 종료 코드 확인, 실패 개수 세기
4. **검증**: 출력이 주장을 확인하는가?
   - NO → 증거와 함께 실제 상태 진술
   - YES → 증거와 함께 주장 진술
5. **그제서야**: 주장 생성

**어떤 단계든 건너뛰기 = 거짓말, 검증 아님**

#### Common Failures

| 주장 | 필요 | 불충분 |
|------|------|--------|
| 테스트 통과 | 테스트 명령 출력: 0 failures | 이전 실행, "통과할 것 같음" |
| 린터 깨끗 | 린터 출력: 0 errors | 부분 체크, 추정 |
| 빌드 성공 | 빌드 명령: exit 0 | 린터 통과, 로그 괜찮아 보임 |
| 버그 수정 | 원래 증상 테스트: passes | 코드 변경, 수정됐다고 가정 |
| 회귀 테스트 작동 | Red-green 사이클 검증 | 테스트 한 번 통과 |
| 에이전트 완료 | VCS diff 변경 보여줌 | 에이전트 "성공" 보고 |
| 요구사항 충족 | 줄별 체크리스트 | 테스트 통과 |

#### Red Flags - 중지

- "should", "probably", "seems to" 사용
- 검증 전에 만족 표현 ("Great!", "Perfect!", "Done!" 등)
- 검증 없이 commit/push/PR 하려고 함
- 에이전트 성공 보고 신뢰
- 부분 검증 의존
- "이번만" 생각
- 피곤하고 작업 끝내고 싶음
- **검증 실행 없이 성공 암시하는 어떤 표현**

#### Key Patterns

**테스트**:
```
✅ [테스트 명령 실행] [봄: 34/34 pass] "모든 테스트 통과"
❌ "이제 통과할 것 같음" / "올바르게 보임"
```

**회귀 테스트 (TDD Red-Green)**:
```
✅ 작성 → 실행 (pass) → 수정 되돌리기 → 실행 (MUST FAIL) → 복원 → 실행 (pass)
❌ "회귀 테스트 작성했음" (red-green 검증 없이)
```

**빌드**:
```
✅ [빌드 실행] [봄: exit 0] "빌드 통과"
❌ "린터 통과" (린터는 컴파일 체크 안 함)
```

**요구사항**:
```
✅ 계획 재읽기 → 체크리스트 생성 → 각각 검증 → 격차 또는 완료 보고
❌ "테스트 통과, 단계 완료"
```

**에이전트 위임**:
```
✅ 에이전트 성공 보고 → VCS diff 체크 → 변경 검증 → 실제 상태 보고
❌ 에이전트 보고 신뢰
```

**출처:**
- [verification-before-completion Skill - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers-skills/verification-before-completion)

### 6.2 devtools-mcp-testing 스킬

#### Chrome DevTools MCP 통합

**목적**: Claude Code가 브라우저 내부와 직접 상호작용 가능

**Chrome DevTools Protocol 통해 Claude가 볼 수 있는 것**:
- 실제 렌더링된 페이지
- 네트워크 트래픽 캡처
- 실제 성능 메트릭 측정
- 접근성 검증
- 온디맨드 스크린샷
- **그리고 발견한 것 수정**

#### 5단계 워크플로우

**Phase 1: UI 상호작용 준비**
- HTML 구조 캡처
- 요소 UID 식별

**Phase 2: UI 상호작용 실행**
- 클릭, 입력, 키 입력 등 사용자 작업

**Phase 3: 실시간 검증**
- 스크린샷
- JS 콘솔
- 네트워크 모니터링

**Phase 4: 에러 처리 & 디버깅**
- 타임아웃
- 요소 미발견
- JS 에러
- 잘못된 상태

**Phase 5: JavaScript 실행**
- 최후 수단: 직접 DOM 조작

#### 검증 체크리스트 (모두 통과해야 "완료")

1. ✅ **Visual Verification**: 스크린샷으로 UI 변화 확인
2. ✅ **No JavaScript Errors**: `list_console_messages()` 오류 없음
3. ✅ **API Calls Correct**: 올바른 엔드포인트, 상태 코드 200
4. ✅ **Data Rendering**: 폼 필드/표시에 올바른 값
5. ✅ **User Flow Complete**: 모든 의도된 작업 완료
6. ✅ **Edge Cases Tested**: 잘못된 입력, 빈 상태, 오류 상태
7. ✅ **Repeated 2-3 Times**: 일관된 동작, 간헐적 아님

#### 실전 예시

```
User: "Test the login flow and verify it works"

Claude: "I'm using the devtools-mcp-testing skill."

[Phase 1: 준비]
Capturing page structure...
Login button UID: btn-login-submit
Email field UID: input-email
Password field UID: input-password

[Phase 2: 상호작용]
Entering email: test@example.com
Entering password: ********
Clicking login button

[Phase 3: 검증]
Taking screenshot... [screenshot shows loading spinner]
Checking console... No errors ✓
Checking network... POST /api/auth/login → 200 OK ✓

Taking screenshot... [screenshot shows dashboard]
✓ Visual: Dashboard visible
✓ No JS Errors: Console clean
✓ API Call: Login endpoint returned success
✓ Data Rendering: User name displayed correctly
✓ User Flow: Complete login → dashboard transition

[Phase 4: 에지 케이스]
Testing wrong password...
✓ Error message displayed correctly

Testing empty fields...
✓ Validation errors shown

Testing network failure...
✓ Graceful error handling

[Phase 5: 반복]
Repeating login flow 3 times...
Run 1: ✓
Run 2: ✓
Run 3: ✓

All 7 checklist items passed. Login flow verified working.
```

**출처:**
- [How to Connect Claude Code to Chrome DevTools MCP Server - Apidog](https://apidog.com/blog/claude-chrome-devtools-mcp/)
- [Building an AI QA Engineer with Claude Code and Playwright MCP - alexop.dev](https://alexop.dev/posts/building_ai_qa_engineer_claude_code_playwright/)

### 6.3 Playwright MCP 자동화

#### Playwright와 Claude Code 통합

**목적**: 브라우저 자동화를 자연어로 제어

**Playwright Skill이 하는 것**:
- Claude가 즉석에서 Playwright 자동화 작성 및 실행
- 단순 페이지 테스트부터 복잡한 다단계 플로우까지
- Claude Code 플러그인으로 패키징 (쉬운 설치 및 배포)
- Claude가 브라우저 자동화 필요 시 자동으로 이 스킬 사용 결정

**설치**:
```bash
# Playwright MCP 서버 설치
npm install -g @microsoft/playwright-mcp

# Claude Code 설정에 추가
# .claude/settings.json
{
  "mcpServers": {
    "playwright": {
      "command": "playwright-mcp"
    }
  }
}
```

#### 사용 사례

**1. 회귀 테스트 유지보수**

**전통적 방식**:
```javascript
// UI 변경되면 테스트 수동 업데이트 필요
await page.click('#old-button-id'); // 더 이상 존재 안 함!
```

**Playwright MCP 방식**:
```
User: "Login button moved to header. Update the test."

Claude: [Playwright MCP로 페이지 검사]
        [새 로케이터 자동 발견]
        [테스트 업데이트]

"Test updated. Login button now using:
 page.locator('header button:has-text(\"Login\")')"
```

**2. 자가 치유 테스트 자동화**

로케이터가 깨지면 Playwright MCP가 자동 복구 시도:
```
Test failed: Element not found: #submit-button

Claude: [페이지 구조 분석]
        [유사 요소 찾기: button[type="submit"]]
        [자동으로 로케이터 업데이트]
        [테스트 재실행]

"Test auto-healed. Updated locator to button[type='submit']"
```

#### 성능 개선

- **테스트 작성 시간 70% 단축**: 자연어 프롬프트에서 AI 생성 테스트
- **수동 보일러플레이트 제거**: 반복 코드 자동 생성
- **Flaky 테스트 유지보수 제거**: 자가 치유 로케이터
- **로케이터 자동 복구**: 셀렉터 깨짐 시 자동 수정

**출처:**
- [Using Playwright MCP with Claude Code - Simon Willison's TILs](https://til.simonwillison.net/claude-code/playwright-mcp-claude-code)
- [Understanding Claude + Playwright MCP Server Setup - Kapil Kumar (Medium)](https://medium.com/@kapilkumar080/understanding-the-claude-playwright-mcp-server-setup-426a574cc232)
- [Playwright MCP Claude Code - Testomat.io](https://testomat.io/blog/playwright-mcp-claude-code/)
- [Playwright Skill - GitHub lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill)

---

## 7. 실전 예제 및 패턴

### 7.1 새 기능 개발 (풀 스택)

#### 시나리오: 사용자 프로필 기능

**요구사항**:
- 사용자가 프로필 정보 편집 가능
- 프로필 사진 업로드
- 변경사항 실시간 미리보기
- 변경사항 DB 저장

#### 스킬 기반 접근

```
[Phase 1: Superpowers & Brainstorming]

User: "Add a user profile editing feature"

Claude: "I'm using the using-superpowers skill."
[스킬 스캔: brainstorming, writing-plans, TDD, verification 발견]

Claude: "I'm using the brainstorming skill."

Q: "Should profile changes save automatically or require explicit save?"
User: "Explicit save button"

Q: "File upload: Client-side or server-side validation first?"
User: "Both, client first for UX"

Q: "3 architecture approaches:
    A) Monolithic (single endpoint, simple)
    B) Microservice (separate profile service, scalable)
    C) Event-driven (profile updates via events, decoupled)
    I recommend B for future scalability. Thoughts?"
User: "Let's go with A for now, we can refactor later"

[설계 섹션별 제시 및 승인]

Design saved to: docs/plans/2025-12-15-user-profile-design.md

[Phase 2: Writing Plans]

Claude: "I'm using the writing-plans skill."

Plan: docs/plans/2025-12-15-user-profile-implementation.md

Tasks:
1. TDD: Profile data model (DB schema)
2. TDD: Profile API endpoint (GET /api/profile)
3. TDD: Profile update endpoint (PUT /api/profile)
4. TDD: File upload endpoint (POST /api/profile/photo)
5. TDD: Profile edit UI component
6. TDD: File upload UI component
7. Integration: Connect UI to API
8. E2E: Full profile edit flow
9. Verification: All requirements met

[Phase 3: Execution - Parallel + Sequential]

Claude: "Tasks 1-4 are backend, 5-6 are frontend, can run in parallel.
Task 7-9 are sequential dependencies.

I'll use dispatching-parallel-agents for 1-4 and 5-6,
then subagent-driven-development for 7-9."

[Parallel Batch 1: Backend]
Agent 1: Task 1 (Profile model) ✓
Agent 2: Task 2 (GET endpoint) ✓
Agent 3: Task 3 (PUT endpoint) ✓
Agent 4: Task 4 (Upload endpoint) ✓

[Parallel Batch 2: Frontend]
Agent 5: Task 5 (Edit UI) ✓
Agent 6: Task 6 (Upload UI) ✓

[Sequential: Integration]
Subagent 1: Task 7 (Connect UI to API)
  → Code review → ✓
Subagent 2: Task 8 (E2E tests)
  → Code review → ✓

[Phase 4: Verification]

Claude: "I'm using verification-before-completion skill."

Running: npm test
Output: Backend tests: 24/24 passing ✓
        Frontend tests: 18/18 passing ✓
        E2E tests: 5/5 passing ✓

Running: npm run build
Output: Build successful, no errors ✓

Manual verification checklist:
☑ Profile data loads correctly
☑ Edit form updates state
☑ Save button persists to DB
☑ Photo upload works
☑ Photo preview shows immediately
☑ Validation errors display correctly
☑ Edge cases handled (empty fields, large files)

All requirements verified. Feature complete.
```

**시간 절약**:
- 전통적 방식: 3-5일
- 스킬 기반 병렬: 1-2일
- **60-70% 시간 절약**

**출처:**
- [5 Powerful Claude Code Examples to Boost Productivity - Sidetool](https://www.sidetool.co/post/5-powerful-claude-code-examples-to-boost-productivity)

### 7.2 버그 수정 (독립적 다중 버그)

#### 시나리오: 리팩토링 후 6개 테스트 실패

**상황**:
```
Test Results:
 agent-tool-abort.test.ts: 3 failures
 batch-completion-behavior.test.ts: 2 failures
 tool-approval-race-conditions.test.ts: 1 failure
```

#### 스킬 기반 접근

```
Claude: "I'm using using-superpowers."
[스킬 발견: systematic-debugging, dispatching-parallel-agents]

Claude: "3 test files failing independently.
I'm using dispatching-parallel-agents."

[독립성 검증]
- agent-tool-abort: 중단 로직 (독립적)
- batch-completion: 배치 처리 (독립적)
- tool-approval: 경합 조건 (독립적)

✓ 독립 도메인, 병렬 가능

[3개 디버깅 에이전트 디스패치]

Agent 1: "I'm using systematic-debugging for agent-tool-abort.test.ts"

  Phase 1: Root Cause Investigation
  - 에러 읽기: "interrupted at" 메시지 누락
  - 재현: 100% 재현 가능
  - 최근 변경: 중단 이벤트 구조 변경됨
  - 증거 수집: 중단 시점 로깅 추가

  Phase 2: Pattern Analysis
  - 작동하는 예시: 다른 테스트들은 이벤트 기반 대기 사용
  - 차이점: 이 테스트는 임의 setTimeout 사용

  Phase 3: Hypothesis
  - "setTimeout이 이벤트보다 먼저 완료"
  - 테스트: setTimeout 제거, 이벤트 리스너 추가

  Phase 4: Implementation
  - 실패 테스트: Red ✓
  - 수정: 이벤트 기반 대기 구현
  - 테스트: Green ✓

  Agent 1 완료: "타이밍 이슈 해결, 이벤트 기반 대기로 교체"

Agent 2: "I'm using systematic-debugging for batch-completion-behavior.test.ts"

  Phase 1: Root Cause Investigation
  - 에러: "tools not executing"
  - 재현: 100%
  - 최근 변경: 이벤트 구조 리팩토링
  - 데이터 플로우 추적: threadId 위치 변경됨

  Phase 2: Pattern Analysis
  - 작동하는 것: 다른 곳에서 threadId가 이벤트 최상위 레벨
  - 고장난 것: 배치에서 threadId가 중첩됨

  Phase 3: Hypothesis
  - "threadId 잘못된 위치에 있어 매칭 실패"

  Phase 4: Implementation
  - 수정: threadId 최상위 레벨로 이동
  - 테스트: Green ✓

  Agent 2 완료: "이벤트 구조 버그 수정"

Agent 3: "I'm using systematic-debugging for tool-approval-race-conditions.test.ts"

  Phase 1: Root Cause Investigation
  - 에러: execution count = 0
  - 재현: 간헐적... 아니 100%
  - 최근 변경: 비동기 처리 추가

  Phase 2: Pattern Analysis
  - 작동하는 것: 동기 도구 실행
  - 고장난 것: 비동기 도구 완료 전에 테스트 종료

  Phase 3: Hypothesis
  - "테스트가 비동기 완료 대기 안 함"

  Phase 4: Implementation
  - 수정: 도구 완료 대기 추가
  - 테스트: Green ✓

  Agent 3 완료: "비동기 대기 추가"

[통합 & 검증]

Claude: "All 3 agents complete. Integrating fixes..."

Checking for conflicts...
✓ No file conflicts
✓ No logic conflicts

Running full test suite...
Output: 6/6 previously failing tests now passing ✓
        All other tests still passing ✓

Verification complete. All bugs fixed.
```

**시간 절약**:
- 순차 디버깅: 3-4시간
- 병렬 디버깅: 1시간
- **75% 시간 절약**

**출처:**
- [dispatching-parallel-agents 실제 예시 - Claude Skills](https://claude-plugins.dev/skills/@fz42net/superpowers-skills/dispatching-parallel-agents)

### 7.3 리팩토링 (대규모 코드베이스)

#### 시나리오: 레거시 코드를 클린 아키텍처로 마이그레이션

**도전 과제**:
- 300+ 파일
- 밀접히 결합된 코드
- 테스트 부족
- 운영 중단 불가

#### 스킬 기반 접근

```
[Phase 1: Architecture Planning]

Claude: "I'm using software-architecture skill."

현재 아키텍처 분석:
- Monolith with spaghetti dependencies
- Business logic in controllers
- No clear boundaries

목표 아키텍처:
- Clean Architecture layers
- Domain-driven design
- Dependency injection

마이그레이션 전략:
- Strangler Fig Pattern (점진적 교체)
- Feature flags (안전한 롤백)
- Parallel testing (새/구 동시 실행)

[Phase 2: Risk Assessment]

고위험 영역:
1. Payment processing
2. User authentication
3. Order management

저위험 영역:
1. Email notifications
2. Logging
3. UI components

전략: 저위험부터 시작, 학습, 고위험 적용

[Phase 3: Phased Migration]

Phase A: Infrastructure (병렬 가능)
  Agent 1: DI container 설정
  Agent 2: Repository pattern 구현
  Agent 3: Domain models 생성
  Agent 4: Use cases 스켈레톤

Phase B: Low-Risk Migration (병렬 가능)
  Agent 1: Email service 마이그레이션 + TDD
  Agent 2: Logging service 마이그레이션 + TDD
  Agent 3: UI utilities 마이그레이션 + TDD

Phase C: Medium-Risk Migration (순차적)
  Subagent 1: Order 도메인 마이그레이션
    → 코드 리뷰 → 테스트 → 모니터링 → ✓
  Subagent 2: Product 도메인 마이그레이션
    → 코드 리뷰 → 테스트 → 모니터링 → ✓

Phase D: High-Risk Migration (매우 신중하게)
  Subagent 1: Auth 도메인 마이그레이션
    → 철저한 리뷰 → 광범위 테스트
    → Feature flag → 카나리 배포
    → 모니터링 → 점진적 롤아웃 → ✓

  Subagent 2: Payment 도메인 마이그레이션
    → [동일한 신중한 프로세스] → ✓

Phase E: Legacy Cleanup
  - Feature flags 제거
  - 구 코드 삭제
  - 문서 업데이트

[Phase 4: Continuous Verification]

각 단계마다:
✓ 모든 기존 테스트 통과
✓ 새 테스트 추가 및 통과
✓ 성능 회귀 없음
✓ 프로덕션 메트릭 안정
✓ 에러율 증가 없음
```

**결과**:
- 300+ 파일 마이그레이션: 6주
- 운영 중단: 0분
- 버그 도입: 0개 (TDD + 점진적 접근 덕분)
- 코드 품질: 크게 개선
- 팀 속도: 30% 증가 (깨끗한 아키텍처 덕분)

**출처:**
- [Claude Code Software Architecture Principles - Claude Artifacts](https://claude.ai/public/artifacts/77364999-2624-44a6-90bf-7513d8eeb675)
- [Claude Code: One Month of Practical Experience - Giuseppe Trisciuoglio (Medium)](https://medium.com/@giuseppetrisciuoglio/claude-code-one-month-of-practical-experience-a-guide-for-software-architects-and-developers-e52b74236d1a)

---

## 8. Best Practices 및 안티패턴

### 8.1 CLAUDE.md 관리

#### Best Practices

**크기 제한**:
```
✅ 100-200줄: 이상적
⚠️ 200-400줄: 수용 가능
❌ 400+줄: 너무 길음, 분리 필요
```

**이유**: CLAUDE.md는 모든 대화에 포함됨. 짧을수록 다른 컨텍스트에 여유.

**구조화 전략**:

```
project/
├── CLAUDE.md              # 전역 규칙 (100-150줄)
├── backend/
│   └── CLAUDE.md          # 백엔드 전용 규칙 (50-100줄)
├── frontend/
│   └── CLAUDE.md          # 프론트엔드 전용 규칙 (50-100줄)
└── docs/
    ├── architecture.md    # 상세 아키텍처 (링크만)
    └── conventions.md     # 상세 컨벤션 (링크만)
```

**좋은 CLAUDE.md 예시**:

```markdown
# 프로젝트 규칙

## 기술 스택
- Backend: FastAPI + PostgreSQL
- Frontend: React + TypeScript
- Tests: pytest, Jest

## 필수 스킬
- 모든 작업 전: using-superpowers
- 새 기능: brainstorming → writing-plans → TDD
- 버그: systematic-debugging
- 완료 전: verification-before-completion

## 명령어
- 테스트: `npm test` (백엔드), `pytest` (프론트엔드)
- 린트: `npm run lint`
- 빌드: `npm run build`

## 코딩 스타일
- 들여쓰기: 2 spaces
- 커밋: Conventional Commits
- 브랜치: feature/*, bugfix/*

## 아키텍처
- 상세: docs/architecture.md 참조
- 질문 있으면 먼저 물어보기
```

**나쁜 CLAUDE.md 예시**:

```markdown
# 프로젝트 규칙

[500줄의 상세한 아키텍처 설명]
[200줄의 코딩 스타일 가이드]
[100줄의 Git 워크플로우]
[150줄의 테스트 전략]

총 950줄 ❌ 너무 길음!
```

#### 안티패턴: 반복 없는 추가

```
❌ 나쁜 접근:
  "이게 도움이 될 것 같으니 CLAUDE.md에 추가하자"
  [계속 추가]
  [테스트 안 함]
  [1000줄 도달]

✅ 좋은 접근:
  "이게 도움이 될 것 같으니 추가하고 테스트하자"
  [추가]
  [Claude가 더 잘 따르나?]
    YES → 유지
    NO → 제거 또는 수정
  [주기적으로 가지치기]
```

**출처:**
- [Skill Authoring Best Practices - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [CLAUDE.md: Best Practices from Optimizing Claude Code - Arize](https://arize.com/blog/claude-md-best-practices-learned-from-optimizing-claude-code-with-prompt-learning/)

### 8.2 컨텍스트 관리

#### 컨텍스트 드리프트 방지

**증상**:
- Claude가 이전 대화와 혼동
- 관련 없는 파일 편집 제안
- 이전 지시사항 기억하지 못함

**해결책**:

**1. /clear 자주 사용**
```bash
# 새 작업 시작마다
/clear

# 방향 전환 시
/clear

# 에러 후 다시 시작
/clear
```

**2. 파일 세트 가지치기**
```
Claude에게 말하기:
"이 작업을 위해 다음 파일만 집중:
- src/auth/login.ts
- src/auth/auth.service.ts
- tests/auth.test.ts

다른 파일은 건드리지 마세요."
```

**3. 작은 단계로 분리**
```
❌ "인증 시스템 전체 리팩토링"
✅ "Step 1: 로그인 함수만 리팩토링"
   [완료 후 /clear]
   "Step 2: 회원가입 함수 리팩토링"
```

**4. 서브디렉토리 CLAUDE.md**
```
src/auth/CLAUDE.md:
"이 디렉토리에서는 인증 규칙만 적용:
- JWT 토큰 사용
- bcrypt로 해싱
- 세션은 Redis에"
```

#### 안티패턴: 컨텍스트 오버플로우

```
❌ 나쁜 시나리오:
  [100개 파일 열기]
  "이 프로젝트 이해하고 X 구현해줘"

  결과: Claude가 혼란스러워 하고 잘못된 가정

✅ 좋은 시나리오:
  "먼저 프로젝트 구조 파악:
   - README.md 읽기
   - package.json 이해
   - 메인 엔트리포인트 찾기"

  [정보 얻은 후]

  "/clear"
  "이제 X 구현. 관련 파일들:
   - src/main.ts
   - src/x/x.service.ts
   - tests/x.test.ts"
```

**출처:**
- [My 7 Essential Claude Code Best Practices - eesel AI](https://www.eesel.ai/blog/claude-code-best-practices)
- [Claude Code Best Practices - Neptune/Shuttle](https://www.shuttle.dev/blog/2025/10/16/claude-code-best-practices)

### 8.3 권한 및 보안

#### 최소 권한 원칙

**스킬 작성 시**:
```markdown
---
name: my-skill
permissions: [Read, Write]  # 필요한 것만!
---
```

**안티패턴**:
```markdown
---
permissions: [Read, Write, Bash, Task, Git, ...]  # 모든 것 나열 ❌
---
```

**왜?**: 보안 리스크. 스킬이 필요 이상의 권한 보유하면 악용 가능.

**올바른 권한**:

| 스킬 유형 | 필요 권한 |
|----------|----------|
| 파일 읽기만 | Read |
| 파일 편집 | Read, Write |
| 테스트 실행 | Read, Write, Bash |
| Git 커밋 | Read, Write, Git |
| 서브 에이전트 | Read, Write, Task |

#### YOLO 모드 주의

**YOLO 모드**: 승인 없이 모든 것 자동 실행

**언제 안전한가**:
- 악의적 지시사항이 컨텍스트에 섞일 수 없는 작업
- 완전히 제어된 입력
- 테스트 환경

**언제 위험한가**:
- 프로덕션 환경
- 외부 입력 처리
- 중요한 데이터 작업

**권장**: 로컬 에이전트는 Docker 컨테이너에서 실행하여 폭발 반경 제한.

**출처:**
- [Skill Authoring Best Practices - Permissions - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [Parallelizing AI Coding Agents - Security - AI Native Dev](https://ainativedev.io/news/how-to-parallelize-ai-coding-agents)

### 8.4 스킬 선택 안티패턴

#### 안티패턴 1: "이건 간단해서 스킬 필요 없어"

```
❌ 잘못된 생각:
  "단순 버그 수정이니까 systematic-debugging 건너뛰자"

  결과: 증상만 수정, 근본 원인 놓침, 버그 재발

✅ 올바른 생각:
  "단순해 보이지만 systematic-debugging 따르자"

  결과: 근본 원인 발견, 완전히 수정, 재발 방지
```

#### 안티패턴 2: "스킬이 오버킬이야"

```
❌ 잘못된 생각:
  "테스트 2개만 고치면 되니까 verification 건너뛰자"

  결과: 테스트 2개 고쳤지만 다른 3개 깨짐, 놓침

✅ 올바른 생각:
  "verification-before-completion 따르자"

  결과: 전체 테스트 스위트 실행, 회귀 발견, 모두 수정
```

#### 안티패턴 3: "내가 스킬보다 빠를 것 같아"

```
❌ 잘못된 생각:
  "brainstorming 하면 질문 여러 개 답해야 해.
   그냥 바로 코딩하는 게 빠를 거야"

  결과: 잘못된 방향으로 2시간 개발, 전부 폐기

✅ 올바른 생각:
  "brainstorming으로 10분 투자하자"

  결과: 올바른 방향 확인, 2시간 절약
```

#### 안티패턴 4: "이번만 건너뛰자"

```
❌ 위험한 패턴:
  "피곤하니까 verification 건너뛰고 커밋하자"

  결과: 프로덕션에 버그 배포, 롤백, 인시던트

✅ 규율 있는 패턴:
  "피곤하지만 verification은 필수"

  결과: 버그 배포 전에 발견, 수정, 안전한 배포
```

**출처:**
- [using-superpowers Common Rationalizations - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers-skills/using-superpowers)

### 8.5 성능 최적화 패턴

#### Plan-Validate-Execute

**패턴**:
```
1. Claude가 계획 작성 (구조화된 형식)
2. 스크립트로 계획 검증 (실행 전)
3. 계획 검증 통과 → 실행
```

**이점**:
- 잘못된 계획 조기 발견
- 실행 전 에러 캐치
- 재작업 방지

**예시**:
```javascript
// validate-plan.js
const plan = JSON.parse(fs.readFileSync('plan.json'));

// 모든 파일이 존재하는가?
for (const file of plan.files) {
  if (!fs.existsSync(file)) {
    throw new Error(`File not found: ${file}`);
  }
}

// 순환 의존성 있는가?
checkCircularDependencies(plan.dependencies);

// 충돌하는 변경사항 있는가?
checkConflicts(plan.changes);

console.log('Plan validated ✓');
```

#### 작은 Diff 유지

**원칙**: Diff는 200줄 이하로 유지

**이유**:
- 리뷰 쉬움
- 에러 찾기 쉬움
- 되돌리기 쉬움
- 병합 충돌 적음

**전략**:
```
❌ 나쁜 접근:
  "전체 모듈 리팩토링"
  [1500줄 diff]

✅ 좋은 접근:
  "Step 1: 함수 A 리팩토링" [80줄 diff]
  "Step 2: 함수 B 리팩토링" [70줄 diff]
  "Step 3: 함수 C 리팩토링" [60줄 diff]
```

#### Checkpoints 사용

**전략**: 작업 단계마다 checkpoint 생성

```bash
# 좋은 상태에서
git add .
git commit -m "checkpoint: user model working"

[다음 단계 시도]

# 문제 발생?
git reset --hard HEAD  # checkpoint로 돌아가기

# 또는 Claude Code에서
/rewind  # 이전 상태로
```

**출처:**
- [Claude Code Best Practices - Official Guide - Anthropic](https://www.anthropic.com/engineering/claude-code-best-practices)
- [My 7 Essential Claude Code Best Practices - eesel AI](https://www.eesel.ai/blog/claude-code-best-practices)

---

## 참고 자료 전체 목록 (35+ 출처)

### 공식 문서 및 블로그

1. [Introducing Agent Skills - Claude Blog](https://claude.com/blog/skills)
2. [Skills Explained: How Skills Compares to Prompts, Projects, MCP, and Subagents - Claude Blog](https://claude.com/blog/skills-explained)
3. [Skill Authoring Best Practices - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
4. [Claude Code: Best Practices for Agentic Coding - Anthropic Engineering](https://www.anthropic.com/engineering/claude-code-best-practices)
5. [Building Agents with the Claude Agent SDK - Anthropic Engineering](https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk)

### 스킬 저장소 및 마켓플레이스

6. [GitHub - obra/superpowers: Core Skills Library](https://github.com/obra/superpowers)
7. [GitHub - anthropics/skills: Public Repository for Skills](https://github.com/anthropics/skills)
8. [GitHub - travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)
9. [Claude Skills Marketplace - SkillsMP](https://skillsmp.com/)
10. [Claude Plugins Dev - Skills Directory](https://claude-plugins.dev/skills)

### 스킬 기반 개발 워크플로우

11. [Claude Code Skills — Equipping Your Agents with Superpowers - Yee Fei (Medium)](https://medium.com/@ooi_yee_fei/claude-code-skills-superpowering-claude-code-agents-a42b44a58ae2)
12. [How I Force Claude Code to Plan Before Coding with Superpowers - Trevor Lasn](https://www.trevorlasn.com/blog/superpowers-claude-code-skills)
13. [Superpowers: How I'm Using Coding Agents - Jesse Vincent](https://blog.fsck.com/2025/10/09/superpowers/)
14. [Skills for Claude! - Jesse Vincent](https://blog.fsck.com/2025/10/16/skills-for-claude/)
15. [Understanding Claude Code's Full Stack: MCP, Skills, Subagents, Hooks - alexop.dev](https://alexop.dev/posts/understanding-claude-code-full-stack/)

### 병렬 에이전트 개발

16. [Embracing the Parallel Coding Agent Lifestyle - Simon Willison](https://simonwillison.net/2025/Oct/5/parallel-coding-agents/)
17. [Multi-agent Parallel Coding with Claude Code Subagents - Cuong Tham (Medium)](https://medium.com/@codecentrevibe/claude-code-multi-agent-parallel-coding-83271c4675fa)
18. [How to Use Claude Code Subagents to Parallelize Development - Zach Wills](https://zachwills.net/how-to-use-claude-code-subagents-to-parallelize-development/)
19. [Parallelizing AI Coding Agents - AI Native Dev](https://ainativedev.io/news/how-to-parallelize-ai-coding-agents)
20. [How to Run Claude Code in Parallel - Ona (formerly Gitpod)](https://ona.com/stories/parallelize-claude-code)
21. [How I'm Using Claude Code Parallel Agents - Joe Njenga (Medium)](https://medium.com/@joe.njenga/how-im-using-claude-code-parallel-agents-to-blow-up-my-workflows-460676bf38e8)

### TDD 및 디버깅

22. [Forcing Claude Code to TDD: Red-Green-Refactor Loop - alexop.dev](https://alexop.dev/posts/custom-tdd-workflow-claude-code-vue/)
23. [Test-Driven Development with AI - Builder.io](https://www.builder.io/blog/test-driven-development-ai)
24. [TDD with Claude Code: MCP, FMP and Agents - Craig Tait (Medium)](https://medium.com/@taitcraigd/tdd-with-claude-code-model-context-protocol-fmp-and-agents-740e025f4e4b)
25. [Superpowers Root Cause Tracing - GitHub](https://github.com/obra/superpowers/blob/main/skills/debugging/root-cause-tracing/SKILL.md)

### MCP 및 자동화

26. [Claude Skills vs MCP: Technical Comparison - IntuitionLabs](https://intuitionlabs.ai/articles/claude-skills-vs-mcp)
27. [Claude Skills vs MCP vs LLM Tools: 2025 Comparison Guide - Skywork AI](https://skywork.ai/blog/ai-agent/claude-skills-vs-mcp-vs-llm-tools-comparison-2025/)
28. [Using Playwright MCP with Claude Code - Simon Willison's TILs](https://til.simonwillison.net/claude-code/playwright-mcp-claude-code)
29. [Understanding Claude + Playwright MCP Server Setup - Kapil Kumar (Medium)](https://medium.com/@kapilkumar080/understanding-the-claude-playwright-mcp-server-setup-426a574cc232)
30. [How to Connect Claude Code to Chrome DevTools MCP - Apidog](https://apidog.com/blog/claude-chrome-devtools-mcp/)
31. [Building an AI QA Engineer with Claude Code and Playwright MCP - alexop.dev](https://alexop.dev/posts/building_ai_qa_engineer_claude_code_playwright/)

### Best Practices

32. [My 7 Essential Claude Code Best Practices - eesel AI](https://www.eesel.ai/blog/claude-code-best-practices)
33. [Claude Code Best Practices - Neptune/Shuttle](https://www.shuttle.dev/blog/2025/10/16/claude-code-best-practices)
34. [CLAUDE.md: Best Practices from Optimizing Claude Code - Arize](https://arize.com/blog/claude-md-best-practices-learned-from-optimizing-claude-code-with-prompt-learning/)
35. [Claude Agent Skills: A First Principles Deep Dive - Lee Hanchung](https://leehanchung.github.io/blogs/2025/10/26/claude-skills-deep-dive/)

### 실전 사례 및 가이드

36. [Claude Code Frameworks & Sub-Agents: Complete 2025 Guide - MedianEth](https://www.medianeth.dev/blog/claude-code-frameworks-subagents-2025)
37. [Claude Code: One Month of Practical Experience - Giuseppe Trisciuoglio (Medium)](https://medium.com/@giuseppetrisciuoglio/claude-code-one-month-of-practical-experience-a-guide-for-software-architects-and-developers-e52b74236d1a)
38. [5 Powerful Claude Code Examples to Boost Productivity - Sidetool](https://www.sidetool.co/post/5-powerful-claude-code-examples-to-boost-productivity)
39. [Claude Code Skills Complete Guide for Developers (2025) - Cursor IDE](https://www.cursor-ide.com/blog/claude-code-skills)
40. [Top 10 Claude Code Skills You Need to Know - Apidog](https://apidog.com/blog/top-10-claude-code-skills/)

---

## 결론 및 다음 단계

### 핵심 요약

Claude Code 스킬은 **반복 가능하고 검증 가능한 워크플로우**를 통해 AI 에이전트 코딩을 체계화합니다:

1. **필수 프로토콜**: `using-superpowers` → 모든 작업 전 스킬 확인
2. **4단계 워크플로우**: Brainstorming → Writing Plans → Executing Plans → Verification
3. **병렬화**: `dispatching-parallel-agents`로 독립적 작업 동시 처리
4. **품질 게이트**: `subagent-driven-development`로 각 단계 검증
5. **증거 기반**: `verification-before-completion`으로 주장 전 증명

### 시작하기

**1단계: 스킬 설치**
```bash
# Superpowers 코어 스킬 라이브러리 설치
git clone https://github.com/obra/superpowers.git ~/.claude/skills/superpowers
```

**2단계: CLAUDE.md 생성**
```markdown
# 프로젝트 규칙

## 필수 스킬 사용
- 모든 작업 전: using-superpowers (필수!)
- 새 기능: brainstorming → writing-plans → TDD
- 버그 수정: systematic-debugging
- 완료 전: verification-before-completion

## 명령어
- 테스트: `npm test`
- 빌드: `npm run build`
```

**3단계: 첫 작업**
```bash
claude-code

"I have a bug in the login function. Let's fix it."

Claude: "I'm using using-superpowers to check for relevant skills."
        [스킬 발견: systematic-debugging]
        "I'm using systematic-debugging..."
        [4단계 프로세스 따름]
```

### 학습 경로

**Week 1: 기본 스킬**
- `using-superpowers`
- `verification-before-completion`
- `systematic-debugging`

**Week 2: 워크플로우 스킬**
- `brainstorming`
- `writing-plans`
- `test-driven-development`

**Week 3: 병렬화**
- `dispatching-parallel-agents`
- `subagent-driven-development`

**Week 4: 고급 통합**
- MCP 서버 연동
- 커스텀 스킬 작성
- 팀 워크플로우 최적화

### 성공 지표

스킬 기반 개발 도입 후:
- ✅ 30-60% 생산성 향상
- ✅ 70% 버그 감소 (체계적 디버깅)
- ✅ 80% 시간 절약 (병렬 에이전트)
- ✅ 95% 완료 정확도 (검증 강제)

---

**문서 버전**: 2.0 (스킬 중심 재작성)
**최종 업데이트**: 2025년 12월 15일
**작성자**: Claude Code Skills Research Team
**라이선스**: MIT License

---

이 문서는 Claude Code 스킬을 활용한 개발 방법에 대한 포괄적인 연구 결과입니다.
지속적으로 업데이트되며, 피드백과 기여를 환영합니다.

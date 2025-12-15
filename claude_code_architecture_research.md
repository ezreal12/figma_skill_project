# Claude Code 스킬 아키텍처 및 개발 원리 상세 조사 보고서

> **작성일**: 2025-12-15
> **조사 대상**: Claude Code Skills의 아키텍처, 개발 원리, 생명주기, MCP 통합
> **조사 방법**: 웹 검색 기반 리서치 및 공식 문서 분석

---

## 목차

1. [스킬의 정의 및 개념](#1-스킬의-정의-및-개념)
2. [스킬 아키텍처](#2-스킬-아키텍처)
3. [스킬 생성 프레임워크](#3-스킬-생성-프레임워크)
4. [스킬 생명주기](#4-스킬-생명주기)
5. [내장 스킬 라이브러리](#5-내장-스킬-라이브러리)
6. [MCP 통합](#6-mcp-통합)
7. [고급 스킬 개발](#7-고급-스킬-개발)
8. [스킬 모범 사례](#8-스킬-모범-사례)

---

## 1. 스킬의 정의 및 개념

### 1.1 스킬이란?

**Claude Code Skills**는 AI 에이전트의 능력을 확장하기 위한 **모듈화된 전문 지식 패키지**입니다. 스킬은 특정 도메인, 작업 또는 도구에 대한 전문 지식을 담고 있으며, Claude가 필요할 때 자동으로 로드하여 사용할 수 있습니다.

스킬은 다음과 같은 요소로 구성됩니다:
- **전문 워크플로우**: 특정 도메인에 대한 다단계 절차
- **도구 통합**: 특정 파일 형식 또는 API 작업 지침
- **도메인 전문성**: 회사 특화 지식, 스키마, 비즈니스 로직
- **번들 리소스**: 복잡하고 반복적인 작업을 위한 스크립트, 참조 자료, 에셋

**핵심 철학**:
> "스킬을 AI의 'USB-C 포트'처럼 생각하라. 표준화된 인터페이스를 통해 무한한 전문 지식을 연결할 수 있다."

### 1.2 SKILL.md 포맷

모든 스킬은 **SKILL.md** 파일로 시작하며, 다음 구조를 따릅니다:

```markdown
---
name: skill-name-with-hyphens
description: Use when [triggering conditions] - [what the skill does]
version: "1.0.0"
disable-model-invocation: false
mode: false
allowed-tools: ["Bash", "Read", "Write"]
---

# Skill Name

## Overview
핵심 원리 1-2문장

## When to Use
- 사용 시점 (증상 및 유즈케이스)
- 사용하지 말아야 할 때

## Instructions
구체적인 실행 지침

## Examples
실제 예제 코드 또는 워크플로우
```

#### 1.2.1 YAML Frontmatter 필드

| 필드 | 필수 여부 | 설명 | 제약사항 |
|------|----------|------|---------|
| **name** | 필수 | 스킬 이름 | 최대 64자, 소문자/숫자/하이픈만 사용 |
| **description** | 필수 | 스킬 설명 | 최대 1024자, 3인칭으로 작성, "Use when..." 시작 권장 |
| **version** | 선택 | 버전 정보 | 예: "1.0.0" |
| **disable-model-invocation** | 선택 | 자동 호출 비활성화 | true 시 수동 호출만 가능 |
| **mode** | 선택 | 모드 명령 여부 | true 시 상단 "Mode Commands" 섹션에 표시 |
| **allowed-tools** | 선택 | 허용된 도구 목록 | Claude Code CLI에서만 지원 |

#### 1.2.2 Description 작성 Best Practice

**❌ 잘못된 예시**:
```yaml
description: For async testing
description: I can help you with async tests when they're flaky
description: Use when tests use setTimeout/sleep and are flaky
```

**✅ 올바른 예시**:
```yaml
description: Use when tests have race conditions, timing dependencies, or pass/fail inconsistently - replaces arbitrary timeouts with condition polling for reliable async tests
description: Use when starting any conversation - establishes mandatory workflows for finding and using skills
description: Use when implementing any feature or bugfix, before writing implementation code
```

**핵심 원칙**:
1. "Use when..."으로 시작하여 **트리거 조건** 명시
2. **문제 상황**(race conditions, flaky tests)을 기술하고 **해결책** 제시
3. 기술 중립적 표현 사용 (언어/도구 특정 언급 최소화)
4. 3인칭 시점 유지 (시스템 프롬프트에 주입되므로)

### 1.3 디렉토리 구조

```
skill-name/
├── SKILL.md              # 필수: 메타데이터 + 지침
├── scripts/              # 선택: 실행 가능한 코드 (Python/Bash)
│   └── rotate_pdf.py
├── references/           # 선택: 필요 시 로드할 문서
│   └── api_docs.md
└── assets/               # 선택: 출력에 사용할 파일
    └── template.pptx
```

#### 1.3.1 번들 리소스 분류

| 디렉토리 | 목적 | 언제 사용하는가 | 예시 |
|---------|------|---------------|------|
| **scripts/** | 실행 가능한 코드 | 반복적으로 재작성되는 코드, 결정론적 신뢰성 필요 | `rotate_pdf.py` |
| **references/** | 참조 문서 | Claude가 필요 시 컨텍스트에 로드할 문서 | `finance.md`, `api_docs.md` |
| **assets/** | 출력 리소스 | 최종 결과물에 사용되는 파일 | `logo.png`, `slides.pptx` |

**출처**:
- [Agent Skills - Claude Code Docs](https://code.claude.com/docs/en/skills)
- [Skill authoring best practices - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [Claude Agent Skills: A First Principles Deep Dive](https://leehanchung.github.io/blogs/2025/10/26/claude-skills-deep-dive/)
- [Inside Claude Code Skills: Structure, prompts, invocation | Mikhail Shilkov](https://mikhail.io/2025/10/claude-code-skills/)

---

## 2. 스킬 아키텍처

### 2.1 Progressive Disclosure 아키텍처

Claude Skills의 핵심 설계 원칙은 **Progressive Disclosure (점진적 공개)**입니다. 이는 필요한 정보만 필요한 시점에 로드하는 3단계 구조입니다.

```
┌─────────────────────────────────────────────────┐
│ Stage 1: Metadata Loading (~30-100 tokens)    │
│ - 모든 스킬의 name + description 스캔          │
│ - 현재 작업과 관련성 판단                       │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ Stage 2: Full Instructions (<5k tokens)       │
│ - 스킬이 관련 있다고 판단되면 SKILL.md 전체 로드│
│ - 구체적인 지침 및 예제 접근                    │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ Stage 3: Bundled Resources (Unlimited*)       │
│ - Claude가 필요하다고 판단한 리소스만 로드       │
│ - scripts/ references/ assets/ 파일           │
│ *스크립트는 컨텍스트에 로드 없이 실행 가능       │
└─────────────────────────────────────────────────┘
```

#### 2.1.1 토큰 효율성

**MCP vs Skills 비교**:

| 항목 | MCP | Skills |
|------|-----|--------|
| 초기 로드 | 14K+ 토큰 (Linear MCP 서버 1개) | 30-100 토큰 (스킬 1개 메타데이터) |
| 전체 구성 | 82K 토큰 (41% of 200K 컨텍스트) | ~3K 토큰 (100개 스킬 메타데이터) |
| 실제 사용 | 항상 컨텍스트 점유 | 필요시만 로드 |

**실제 사례**:
- 30-50 토큰/스킬 메타데이터 → **100개 스킬을 3,000-5,000 토큰에 관리 가능**
- 커스텀 분석기 스킬로 **토큰 90-95% 절감** 사례 보고

#### 2.1.2 스킬 발견 및 호출 메커니즘

Claude Code는 **선언적(declarative), 프롬프트 기반** 스킬 발견 시스템을 사용합니다:

```
1. 세션 시작 시:
   → ~/.config/claude/skills/ (사용자 전역)
   → .claude/skills/ (프로젝트 로컬)
   → 플러그인 제공 스킬
   → 내장 스킬
   모두 스캔하여 스킬 목록 구축

2. 사용자 요청 시:
   → Claude가 시스템 프롬프트에서 모든 스킬 description 확인
   → LLM 추론을 통해 관련 스킬 식별
   → Skill 도구를 통해 SKILL.md 로드

3. 스킬 실행:
   → SKILL.md 지침을 새로운 사용자 메시지로 주입
   → 실행 컨텍스트 수정 (allowed-tools, model 설정)
   → 대화 계속 진행
```

**핵심**: 외부 인덱싱 시스템이나 벡터 데이터베이스 없음 - **순수 LLM 추론**으로 스킬 매칭

### 2.2 모듈 구조

#### 2.2.1 스킬의 구성 요소

```
Claude Skills 아키텍처
│
├─ Core Metadata (YAML frontmatter)
│  ├─ name: 스킬 식별자
│  ├─ description: 발견 가능성의 핵심
│  ├─ version: 버전 관리
│  └─ Optional flags: mode, disable-model-invocation, allowed-tools
│
├─ Instructions (Markdown body)
│  ├─ Overview: 핵심 원리
│  ├─ When to Use: 트리거 조건
│  ├─ Implementation: 구체적 지침
│  └─ Examples: 실제 예제
│
└─ Bundled Resources
   ├─ scripts/: 실행 가능한 코드
   ├─ references/: 문서 및 참조 자료
   └─ assets/: 출력 리소스
```

#### 2.2.2 의존성 관리

**Cross-Referencing 규칙**:

**✅ 권장**:
```markdown
**REQUIRED SUB-SKILL:** Use superpowers:test-driven-development
**REQUIRED BACKGROUND:** You MUST understand superpowers:systematic-debugging
```

**❌ 금지**:
```markdown
@skills/testing/test-driven-development/SKILL.md  # 강제 로드, 컨텍스트 소모
See skills/testing/test-driven-development        # 모호함
```

**이유**: `@` 문법은 파일을 즉시 로드하여 200k+ 토큰을 소모함. 스킬 이름만 참조하면 Claude가 필요 시 자동 로드.

### 2.3 레지스트리 및 저장소

#### 2.3.1 공식 스킬 저장소

**anthropics/skills** (GitHub):
- Anthropic 공식 스킬 저장소
- 창작 응용(art, music, design), 기술 작업(웹 테스팅, MCP 서버 생성), 엔터프라이즈 워크플로우 포함
- 커뮤니티 기여 환영

#### 2.3.2 커뮤니티 생태계

| 저장소 | 설명 | 링크 |
|--------|------|------|
| **travisvn/awesome-claude-skills** | 큐레이션된 스킬 모음집 | [GitHub](https://github.com/travisvn/awesome-claude-skills) |
| **ComposioHQ/awesome-claude-skills** | 카테고리별 스킬 정리 | [GitHub](https://github.com/ComposioHQ/awesome-claude-skills) |
| **SkillsMP** | 스킬 마켓플레이스 | [SkillsMP](https://skillsmp.com/) |
| **obra/superpowers** | 핵심 개발 스킬 라이브러리 | [GitHub](https://github.com/obra/superpowers) |

#### 2.3.3 스킬 설치 위치

| 위치 | 범위 | 사용 시점 |
|------|------|---------|
| **~/.claude/skills/** | 사용자 전역 | 모든 프로젝트에서 사용 |
| **.claude/skills/** | 프로젝트 로컬 | 팀 공유, 프로젝트 특화 |
| **플러그인 번들** | 플러그인 제공 | 플러그인 설치 시 자동 |
| **내장 스킬** | Anthropic 제공 | 항상 사용 가능 |

**출처**:
- [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- [Claude Skills Solve the Context Window Problem](https://tylerfolkman.substack.com/p/the-complete-guide-to-claude-skills)
- [Understanding Claude Skills: Token Economics](https://medium.com/@schwicht/understanding-claude-skills-what-they-are-how-they-work-and-the-token-economics-d2d92369b6e3)
- [GitHub - anthropics/skills](https://github.com/anthropics/skills)

---

## 3. 스킬 생성 프레임워크

### 3.1 Writing-Skills: TDD 기반 스킬 개발

**핵심 원칙**:
> "스킬 작성은 프로세스 문서에 적용한 TDD(Test-Driven Development)이다."

#### 3.1.1 TDD 매핑

| TDD 개념 | 스킬 생성 |
|----------|---------|
| **Test case** | 서브에이전트를 사용한 압력 시나리오 |
| **Production code** | SKILL.md 문서 |
| **Test fails (RED)** | 스킬 없이 에이전트가 규칙 위반 (베이스라인) |
| **Test passes (GREEN)** | 스킬이 있으면 에이전트가 준수 |
| **Refactor** | 허점 발견 → 명시적 반박 추가 → 재검증 |

#### 3.1.2 The Iron Law (철칙)

```
NO SKILL WITHOUT A FAILING TEST FIRST
(실패하는 테스트 없이는 스킬도 없다)
```

**적용 범위**:
- 새 스킬 작성
- 기존 스킬 수정
- 문서 업데이트

**예외 없음**:
- "간단한 추가"라도 테스트 필요
- "단지 섹션 추가"라도 테스트 필요
- 테스트 없이 작성했다면? → **삭제하고 다시 시작**

#### 3.1.3 RED-GREEN-REFACTOR 사이클

**RED Phase (실패 테스트 작성)**:
1. 압력 시나리오 생성 (3+ 압력 조합: 시간 압박, 매몰 비용, 권위, 피로)
2. 스킬 **없이** 시나리오 실행
3. 베이스라인 동작 기록 (정확한 합리화 문구 그대로 기록)

**GREEN Phase (최소 스킬 작성)**:
1. 베이스라인 실패를 해결하는 스킬 작성
2. 가설적 사례 추가하지 않음 (실제 발견한 문제만 다룸)
3. 동일 시나리오를 스킬과 함께 실행 → 에이전트가 준수하는지 확인

**REFACTOR Phase (허점 제거)**:
1. 새로운 합리화 발견 시 명시적 반박 추가
2. 재테스트하여 방탄성 확인
3. 합리화 테이블 구축

```markdown
## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests passing immediately prove nothing. |
| "This is different because..." | No, it's not. Delete and start over. |
```

### 3.2 Skill-Creator 도구

**skill-creator**는 대화형 스킬 생성 가이드입니다.

#### 3.2.1 6단계 프로세스

**Step 1: 구체적 예시로 스킬 이해**
- "이 스킬은 어떤 기능을 지원해야 하는가?"
- "사용자가 어떻게 요청할 것인가?"
- "이 스킬을 트리거하는 말은 무엇인가?"

**Step 2: 재사용 가능한 콘텐츠 계획**
- 각 예시를 처음부터 실행한다면?
- 어떤 스크립트, 참조 자료, 에셋이 도움이 되는가?

**예시**:
- PDF 회전 → `scripts/rotate_pdf.py` 필요
- 프론트엔드 웹앱 구축 → `assets/hello-world/` 보일러플레이트 필요
- BigQuery 쿼리 → `references/schema.md` 필요

**Step 3: 스킬 초기화**

```bash
scripts/init_skill.py <skill-name> --path <output-directory>
```

생성되는 것:
- 스킬 디렉토리 생성
- 올바른 frontmatter가 있는 SKILL.md 템플릿
- `scripts/`, `references/`, `assets/` 예시 디렉토리

**Step 4: 스킬 편집**

**작성 스타일**: **명령형/부정사형** (verb-first instructions)
- ✅ "To accomplish X, do Y"
- ❌ "You should do X" or "If you need to do X"

**포함 내용**:
1. 스킬의 목적 (몇 문장)
2. 언제 사용해야 하는가?
3. 실제로 Claude가 어떻게 사용하는가? (리소스 참조 포함)

**Step 5: 패키징**

```bash
scripts/package_skill.py <path/to/skill-folder>
```

**자동 검증**:
- YAML frontmatter 형식 및 필수 필드
- 스킬 이름 규칙 및 디렉토리 구조
- Description 완성도 및 품질
- 파일 구조 및 리소스 참조

검증 통과 시 → ZIP 파일 생성 (예: `my-skill.zip`)

**Step 6: 반복**
1. 실제 작업에 스킬 사용
2. 어려움/비효율 발견
3. SKILL.md 또는 번들 리소스 업데이트 방법 식별
4. 변경 구현 및 재테스트

### 3.3 Testing-Skills-with-Subagents

#### 3.3.1 압력 시나리오 설계

**스킬 유형별 테스트 전략**:

| 스킬 유형 | 테스트 방법 | 성공 기준 |
|----------|-----------|---------|
| **Discipline-Enforcing** (TDD, verification-before-completion) | 학문적 질문 + 압력 시나리오 | 최대 압력 하에서도 규칙 준수 |
| **Technique** (condition-based-waiting, root-cause-tracing) | 적용 시나리오 + 변형 시나리오 | 새로운 시나리오에 기술 성공적 적용 |
| **Pattern** (reducing-complexity, information-hiding) | 인식 시나리오 + 반례 | 패턴 적용 시점을 올바르게 식별 |
| **Reference** (API 문서, 명령 참조) | 검색 시나리오 + 적용 시나리오 | 정보 찾기 및 올바르게 사용 |

#### 3.3.2 합리화 방탄 처리 (Bulletproofing Against Rationalization)

**심리학 기반**: Cialdini (2021), Meincke et al. (2025) - 권위, 헌신, 희소성, 사회적 증명, 단결 원칙

**기법**:

**1. 모든 허점 명시적으로 차단**:
```markdown
Write code before test? Delete it. Start over.

**No exceptions:**
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete
```

**2. "정신 vs 문자" 논쟁 차단**:
```markdown
**Violating the letter of the rules is violating the spirit of the rules.**
```

**3. Red Flags 목록**:
```markdown
## Red Flags - STOP and Start Over

- Code before test
- "I already manually tested it"
- "Tests after achieve the same purpose"
- "It's about spirit not ritual"
- "This is different because..."

**All of these mean: Delete code. Start over with TDD.**
```

**출처**:
- [writing-skills - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers/writing-skills)
- [skill-creator - Claude Skills](https://claude-plugins.dev/skills/@smallnest/goskills/skill-creator)
- [How to create Skills for Claude: steps and examples](https://claude.com/blog/how-to-create-skills-key-steps-limitations-and-examples)

---

## 4. 스킬 생명주기

### 4.1 개발 단계

#### 4.1.1 스킬 개발 워크플로우

```
┌──────────────────────────────────────────────┐
│ 1. Problem Identification                  │
│    - 반복되는 작업 식별                      │
│    - 도메인 전문성 필요 영역 파악             │
└──────────────────────────────────────────────┘
                ↓
┌──────────────────────────────────────────────┐
│ 2. Baseline Testing (RED)                  │
│    - 스킬 없이 압력 시나리오 실행             │
│    - 실패 패턴 기록                          │
└──────────────────────────────────────────────┘
                ↓
┌──────────────────────────────────────────────┐
│ 3. Skill Development (GREEN)               │
│    - init_skill.py로 구조 생성              │
│    - SKILL.md 작성 (베이스라인 실패 해결)    │
│    - 번들 리소스 추가 (scripts, references)  │
└──────────────────────────────────────────────┘
                ↓
┌──────────────────────────────────────────────┐
│ 4. Refinement (REFACTOR)                   │
│    - 새로운 합리화 발견 및 차단               │
│    - 허점 제거                               │
│    - 재테스트                                │
└──────────────────────────────────────────────┘
                ↓
┌──────────────────────────────────────────────┐
│ 5. Validation & Packaging                  │
│    - package_skill.py 실행                  │
│    - ZIP 파일 생성                           │
└──────────────────────────────────────────────┘
```

#### 4.1.2 스킬 작성 체크리스트

**RED Phase**:
- [ ] 압력 시나리오 생성 (3+ 압력 조합)
- [ ] 스킬 없이 시나리오 실행
- [ ] 베이스라인 동작 기록 (합리화 문구 그대로)

**GREEN Phase**:
- [ ] name: 소문자/숫자/하이픈만 사용 (최대 64자)
- [ ] YAML frontmatter: name, description만 (최대 1024자)
- [ ] description: "Use when..." 시작, 구체적 트리거/증상 포함
- [ ] description: 3인칭 작성
- [ ] 키워드 배치 (에러, 증상, 도구)
- [ ] 핵심 원리 개요
- [ ] 베이스라인 실패 해결
- [ ] 코드 인라인 또는 별도 파일 링크
- [ ] 1개의 우수한 예제 (다중 언어 X)
- [ ] 스킬과 함께 시나리오 실행 → 준수 확인

**REFACTOR Phase**:
- [ ] 새로운 합리화 식별
- [ ] 명시적 반박 추가
- [ ] 합리화 테이블 구축
- [ ] Red Flags 목록 생성
- [ ] 방탄성까지 재테스트

**Quality Checks**:
- [ ] 비자명한 결정에만 플로우차트 사용
- [ ] 빠른 참조 테이블
- [ ] 일반적인 실수 섹션
- [ ] 내러티브 스토리텔링 제거
- [ ] 지원 파일은 도구 또는 무거운 참조용만

### 4.2 검증 및 테스트

#### 4.2.1 검증 프로세스

**package_skill.py가 수행하는 검증**:
1. **YAML frontmatter 형식**: 유효한 YAML, 필수 필드 존재
2. **Name 형식**: 소문자/숫자/하이픈, XML 태그 없음, 예약어 없음
3. **Description 품질**: 비어있지 않음, XML 태그 없음, 최대 1024자
4. **디렉토리 이름**: 일관성 확인
5. **파일 참조**: SKILL.md에서 참조하는 모든 파일 존재 확인
6. **Markdown 문법**: 유효한 마크다운

#### 4.2.2 테스팅 전략

**로컬 테스트**:
```bash
# 1. 스킬을 프로젝트 로컬에 설치
cp -r my-skill .claude/skills/

# 2. Claude Code CLI로 테스트
claude "Use my-skill to [specific task]"

# 3. 결과 확인 및 피드백 수집
```

**CI/CD 통합**:
```yaml
# .github/workflows/test-skills.yml
name: Test Skills
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Validate Skills
        run: |
          for skill in skills/*/; do
            python scripts/package_skill.py "$skill"
          done
```

### 4.3 배포

#### 4.3.1 배포 방법

**방법 1: ZIP 파일 업로드** (Claude.ai, Claude API)
```bash
scripts/package_skill.py my-skill ./dist
# → my-skill.zip 생성
# Claude Console에서 "Upload skill" 클릭
```

**방법 2: 프로젝트 공유** (팀 협업)
```bash
# .claude/skills/에 스킬 추가
git add .claude/skills/my-skill/
git commit -m "Add my-skill"
git push
# 팀원이 pull하면 자동으로 스킬 사용 가능
```

**방법 3: 플러그인 번들** (재사용 가능한 패키지)
```json
// plugin.json
{
  "name": "my-plugin",
  "skills": [
    "skills/my-skill"
  ]
}
```

#### 4.3.2 버전 관리

```yaml
---
name: my-skill
description: Use when...
version: "1.0.0"
---
```

**시맨틱 버저닝 권장**:
- `1.0.0` → 초기 릴리스
- `1.1.0` → 새 기능 추가 (하위 호환)
- `2.0.0` → 호환성 깨는 변경

**Claude Console에서**:
- 스킬 버전 생성, 조회, 업그레이드 가능
- API를 통해 `skill_ids` 참조

### 4.4 커뮤니티 공유

#### 4.4.1 공개 저장소 기여

**anthropics/skills에 PR 제출**:
1. Fork: `github.com/anthropics/skills`
2. 새 스킬 디렉토리 생성: `skills/your-skill/`
3. SKILL.md + 리소스 추가
4. `package_skill.py`로 검증
5. PR 생성 및 설명 추가

**awesome-claude-skills 큐레이션**:
- [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- 카테고리별로 스킬 추가 (Productivity, Development, Creative 등)

#### 4.4.2 SkillsMP 마켓플레이스

[SkillsMP](https://skillsmp.com/):
- 커뮤니티 주도 스킬 마켓플레이스
- 카테고리별 브라우징
- 스킬 능력 탐색
- 직접 스킬 생성 킥스타트

**출처**:
- [Agent Skills - Claude Code Docs](https://code.claude.com/docs/en/skills)
- [How to Use Skills in Claude Code: Install Path, Project Scoping & Testing](https://skywork.ai/blog/how-to-use-skills-in-claude-code-install-path-project-scoping-testing/)
- [GitHub - anthropics/skills](https://github.com/anthropics/skills)
- [Claude Skills Marketplace - SkillsMP](https://skillsmp.com/)

---

## 5. 내장 스킬 라이브러리

### 5.1 Anthropic 공식 스킬

Anthropic이 제공하는 **내장 스킬**은 모든 사용자에게 자동으로 제공되며, 관련 작업 시 자동으로 호출됩니다.

#### 5.1.1 문서 처리 스킬

| 스킬 | 기능 | 사용 시점 |
|------|------|---------|
| **docx** | Word 문서 읽기/생성 | Word 파일 작업 |
| **pdf** | PDF 추출 및 조작 | PDF 파일 처리 |
| **pptx** | PowerPoint 슬라이드 생성/편집 | 프레젠테이션 작업 |
| **xlsx** | Excel 스프레드시트 조작 | 스프레드시트 작업 |
| **markdown** | 마크다운 문서 처리 | 문서 작성 |

#### 5.1.2 개발 워크플로우 스킬 (Superpowers)

**obra/superpowers** 라이브러리는 **완전한 소프트웨어 개발 워크플로우**를 제공합니다:

| 스킬 | 역할 | 핵심 기능 |
|------|------|---------|
| **using-superpowers** | 스킬 탐색 및 사용 강제 | 모든 작업 전 관련 스킬 확인 필수 |
| **brainstorming** | 아이디어 정제 | 코드 작성 전 대화형 설계 세션 |
| **writing-plans** | 작업 계획 생성 | 파일 경로, 예제 코드, 검증 명령 포함 |
| **executing-plans** | 계획 실행 | 서브에이전트 디스패치 (병렬/배치) |
| **test-driven-development** | TDD 강제 | RED-GREEN-REFACTOR 사이클 |
| **systematic-debugging** | 체계적 디버깅 | 4단계: 근본 원인 → 패턴 → 가설 → 구현 |
| **verification-before-completion** | 완료 전 검증 | 증거 기반 성공 확인 |
| **requesting-code-review** | 코드 리뷰 요청 | 체크리스트 기반 리뷰 |
| **receiving-code-review** | 코드 리뷰 수신 | 조직, 에러 처리, 성능, 보안, 테스트 |

### 5.2 커뮤니티 스킬

#### 5.2.1 개발 도구

| 스킬 | 설명 | 저장소 |
|------|------|--------|
| **artifacts-builder** | React + Tailwind CSS 복합 아티팩트 구축 | [GitHub](https://github.com/travisvn/awesome-claude-skills) |
| **changelog-generator** | Git 커밋에서 자동 변경 로그 생성 | [GitHub](https://github.com/ComposioHQ/awesome-claude-skills/tree/master/changelog-generator) |
| **software-architecture** | Clean Architecture, SOLID 원칙 | [claude-plugins.dev](https://claude-plugins.dev/skills) |

#### 5.2.2 테스팅 및 자동화

| 스킬 | 설명 | 사용 시점 |
|------|------|---------|
| **playwright-skill** | 브라우저 자동화 | Playwright 코드 작성 및 실행 |
| **devtools-mcp-testing** | Playwright MCP 통합 | AI 에이전트가 웹 페이지와 상호작용 |
| **pypict** | PICT 기반 테스트 케이스 생성 | Pairwise 커버리지 테스트 |
| **condition-based-waiting** | 비동기 테스트 패턴 | race condition, 타이밍 의존성 |

#### 5.2.3 생산성 및 협업

| 스킬 | 설명 | 핵심 기능 |
|------|------|---------|
| **content-research-writer** | 콘텐츠 연구 및 작성 | 아웃라인, 연구, 훅 개선, 인용 관리 |
| **dispatching-parallel-agents** | 병렬 에이전트 디스패치 | 3+ 독립 문제 동시 해결 |
| **subagent-driven-development** | 순차적 단계별 개발 | 각 단계마다 코드 리뷰 |

### 5.3 스킬 역할 분류

#### 5.3.1 Discipline-Enforcing Skills (규율 강제)

**목적**: AI가 최선의 실천 방법을 따르도록 강제

**예시**:
- `test-driven-development`: 코드 전에 테스트 작성 강제
- `verification-before-completion`: 증거 없이 완료 주장 금지
- `brainstorming`: 설계 없이 코딩 시작 금지

**특징**:
- 엄격한 규칙
- 명시적 Red Flags
- 합리화 방탄 처리

#### 5.3.2 Technique Skills (기술 가이드)

**목적**: 특정 기술 또는 도구 사용 방법 제공

**예시**:
- `condition-based-waiting`: 비동기 테스트 패턴
- `root-cause-tracing`: 디버깅 기법
- `using-git-worktrees`: Git worktree 사용법

**특징**:
- 단계별 지침
- 코드 예제
- 일반적인 실수 및 해결책

#### 5.3.3 Pattern Skills (멘탈 모델)

**목적**: 문제 해결 사고 방식 제공

**예시**:
- `software-architecture`: 아키텍처 설계 패턴
- `flatten-with-flags`: 데이터 구조 리팩토링
- `reducing-complexity`: 복잡도 감소 전략

**특징**:
- 고수준 원칙
- 인식 시나리오
- 적용 vs 비적용 가이드

#### 5.3.4 Reference Skills (참조 자료)

**목적**: API, 명령, 라이브러리 문서 제공

**예시**:
- `pptx`: pptxgenjs API 참조
- `mcp-builder`: MCP 서버 구축 가이드
- Office 문서 스킬 (docx, xlsx, pdf)

**특징**:
- 포괄적인 API 문서
- 빠른 참조 테이블
- 검색 가능한 구조

**출처**:
- [GitHub - obra/superpowers](https://github.com/obra/superpowers)
- [Superpowers Deep Dive: The Ultimate Claude Skills Library](https://skills.deeptoai.com/en/docs/development/superpowers-deep-dive)
- [GitHub - anthropics/skills](https://github.com/anthropics/skills)
- [Playwright Skill for Claude Code](https://github.com/lackeyjb/playwright-skill)

---

## 6. MCP 통합

### 6.1 Model Context Protocol (MCP) 개요

**MCP**는 AI 애플리케이션과 외부 데이터 소스 및 도구를 연결하는 **개방형 표준 프로토콜**입니다.

**비유**: "AI를 위한 USB-C" - 범용 연결 표준

#### 6.1.1 MCP 아키텍처 구성 요소

```
┌─────────────────────────────────────────────┐
│ MCP Hosts (Claude Desktop, Claude Code)   │
│  └─ MCP Services를 소비하는 애플리케이션    │
└─────────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────────┐
│ MCP Clients                                │
│  └─ 호스트에 내장, 서버와 통신              │
└─────────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────────┐
│ MCP Servers                                │
│  └─ 리소스, 도구, 프롬프트 제공             │
└─────────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────────┐
│ External Services (GitHub, Notion, Linear) │
│  └─ HTTP/API를 통해 연결                    │
└─────────────────────────────────────────────┘
```

#### 6.1.2 MCP 3가지 핵심 Primitives

| Primitive | 설명 | 예시 |
|----------|------|------|
| **Tools** | 에이전트가 실행할 수 있는 함수 | `search_github`, `create_ticket` |
| **Resources** | 컨텍스트 데이터 제공 | 파일, 데이터베이스 레코드, API 응답 |
| **Prompts** | 재사용 가능한 프롬프트 템플릿 | 표준 워크플로우, 일반 질문 |

#### 6.1.3 통신 프로토콜

**JSON-RPC 2.0**:
```
Claude (클라이언트)
    ↓ JSON-RPC 2.0
MCP Server
    ↓ HTTP/API
External Service (GitHub, Notion 등)
```

**전송 메커니즘**:
- **HTTP**: 원격 MCP 서버 연결 (권장, 클라우드 기반 서비스에 가장 널리 지원)
- **WebSocket**: 실시간 양방향 통신
- **stdio**: 로컬 커맨드라인 기반 서버

### 6.2 Claude Skills vs MCP

#### 6.2.1 비교표

| 특징 | Claude Skills | MCP |
|------|---------------|-----|
| **목적** | 내부 프로세스 간소화 | 외부 통합 표준화 |
| **비유** | AI의 내부 플레이북 | AI의 신경계 (외부 세계 연결) |
| **토큰 비용** | 30-100 토큰 (메타데이터) | 14K+ 토큰 (서버 1개) |
| **로딩** | 점진적 (필요 시만) | 즉시 (항상 컨텍스트 점유) |
| **사용 사례** | 워크플로우, 도메인 지식, 규율 강제 | 데이터베이스, API, 외부 서비스 접근 |

#### 6.2.2 언제 무엇을 사용하는가?

**Skills 사용**:
- 내부 워크플로우 개선 (TDD, 코드 리뷰, 디버깅)
- 도메인 특화 지식 (회사 정책, 아키텍처 패턴)
- AI 행동 수정 (규율 강제, 모범 사례)

**MCP 사용**:
- 외부 서비스 연결 (GitHub, Slack, Linear)
- 데이터베이스 접근 (PostgreSQL, MongoDB)
- 사용자 정의 API 통합

**함께 사용**:
```
Skill: "github-workflow"
  └─ Skill.md에서 GitHub 작업 워크플로우 정의
  └─ MCP Server: "github"를 호출하여 실제 API 작업 수행
```

### 6.3 MCP와 Skills의 통합 패턴

#### 6.3.1 플러그인에서 MCP 번들링

**plugin.json 예시**:
```json
{
  "name": "github-integration",
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  },
  "skills": [
    "skills/github-workflow"
  ]
}
```

**워크플로우**:
1. 플러그인 설치 시 MCP 서버 자동 구성
2. `github-workflow` 스킬 자동 로드
3. 스킬이 MCP 서버의 도구 호출 방법 정의

#### 6.3.2 스킬에서 MCP 참조

**SKILL.md 예시**:
```markdown
---
name: database-query
description: Use when querying PostgreSQL database - uses MCP server for safe queries
allowed-tools: ["mcp__postgres"]
---

# Database Query Workflow

## Prerequisites
Ensure the `postgres` MCP server is configured in your project.

## Query Pattern
1. Review schema using `mcp__postgres:list_tables`
2. Draft query with safety checks
3. Execute using `mcp__postgres:query`
4. Validate results
```

**출처**:
- [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol)
- [Claude Skills vs. MCP: A Technical Comparison](https://intuitionlabs.ai/articles/claude-skills-vs-mcp)
- [What is Model Context Protocol? Connect AI to your world](https://claude.com/blog/what-is-model-context-protocol)
- [MCP Integration - Claude Skills](https://claude-plugins.dev/skills/@anthropics/claude-code/mcp-integration)

---

## 7. 고급 스킬 개발

### 7.1 조건부 대기 패턴 (Condition-Based Waiting)

**문제**: 비동기 작업에서 `setTimeout`/`sleep` 사용 → 플래키 테스트

**해결**: 조건 기반 폴링

**스킬 예시**: `condition-based-waiting`

```typescript
// ❌ 잘못된 방식
await new Promise(resolve => setTimeout(resolve, 5000));
expect(element).toBeVisible();

// ✅ 올바른 방식
await waitForCondition(() => element.isVisible(), {
  timeout: 10000,
  interval: 100,
  message: "Element did not become visible"
});
```

**핵심 원칙**:
- 임의 타임아웃 금지
- 조건 폴링으로 대체
- 타임아웃은 최대 대기 시간으로만 사용

### 7.2 병렬 에이전트 패턴 (Dispatching Parallel Agents)

**스킬**: `dispatching-parallel-agents`

**사용 시점**:
- 3+ 독립적 문제
- 공유 상태 없음
- 병렬 실행 가능

**워크플로우**:
```
1. 메인 에이전트: 작업 분석
   ↓
2. 각 독립 작업에 서브에이전트 생성
   ↓
3. 서브에이전트 병렬 실행
   ├─ 에이전트 1: 버그 #1 수정
   ├─ 에이전트 2: 버그 #2 수정
   └─ 에이전트 3: 버그 #3 수정
   ↓
4. 결과 종합 및 통합
```

**성능 이점**:
- 45분 작업 → 10분 미만 (실제 사례)
- 컨텍스트 오염 방지
- 독립적 오류 격리

### 7.3 서브에이전트 기반 개발 (Subagent-Driven Development)

**스킬**: `subagent-driven-development`

**사용 시점**:
- 단계별 순차 개발
- 각 단계마다 코드 리뷰 필요

**워크플로우**:
```
1. 메인 에이전트: 계획 수립
   ↓
2. 단계 1 서브에이전트:
   ├─ 스킬 탐색 (using-superpowers)
   ├─ 작업 실행
   ├─ 코드 리뷰 (requesting-code-review)
   └─ 결과 보고
   ↓
3. 단계 2 서브에이전트:
   └─ (단계 1 결과 기반으로 진행)
   ↓
4. 통합 및 검증
```

**키 포인트**:
- 각 서브에이전트는 독립적 컨텍스트
- 서브에이전트도 스킬 사용 필수
- 단계별 검증으로 품질 보장

### 7.4 에러 핸들링 패턴

**스킬**: `error-handling-patterns`

**디자인 패턴**:

**1. 예외 처리**:
```python
try:
    result = risky_operation()
except SpecificError as e:
    logger.error(f"Operation failed: {e}")
    fallback_action()
```

**2. Result 타입**:
```python
from typing import Union

Result = Union[Success, Failure]

def operation() -> Result:
    if success:
        return Success(data)
    else:
        return Failure(error)
```

**3. 에러 전파**:
```python
def high_level():
    result = low_level()
    if result.is_error():
        return result  # 에러 전파
    # 성공 로직
```

**4. Graceful Degradation**:
```python
def fetch_data():
    try:
        return fetch_from_api()
    except NetworkError:
        logger.warning("API unavailable, using cache")
        return fetch_from_cache()
```

### 7.5 스킬 최적화

#### 7.5.1 토큰 효율화

**기법**:

**1. 도구 도움말로 세부사항 이동**:
```markdown
# ❌ SKILL.md에 모든 플래그 문서화
search-conversations supports --text, --both, --after DATE, --before DATE, --limit N

# ✅ --help 참조
search-conversations supports multiple modes and filters. Run --help for details.
```

**2. 교차 참조 사용**:
```markdown
# ❌ 워크플로우 세부사항 반복
When searching, dispatch subagent with template...
[20 lines of repeated instructions]

# ✅ 다른 스킬 참조
Always use subagents (50-100x context savings). REQUIRED: Use [other-skill-name] for workflow.
```

**3. 예제 압축**:
```markdown
# ❌ 장황한 예제 (42 단어)
your human partner: "How did we handle authentication errors in React Router before?"
You: I'll search past conversations for React Router authentication patterns.
[Dispatch subagent with search query: "React Router authentication error handling 401"]

# ✅ 최소 예제 (20 단어)
Partner: "How did we handle auth errors in React Router?"
You: Searching...
[Dispatch subagent → synthesis]
```

**목표 단어 수**:
- getting-started workflows: <150 단어
- 자주 로드되는 스킬: <200 단어
- 기타 스킬: <500 단어

#### 7.5.2 검증

```bash
wc -w skills/path/SKILL.md
# getting-started workflows: <150
# 자주 로드되는 스킬: <200
```

**출처**:
- [Claude Code Skills — Equipping Your Claude Code Agents with more Superpowers](https://medium.com/@ooi_yee_fei/claude-code-skills-superpowering-claude-code-agents-a42b44a58ae2)
- [How to Use Claude Code Subagents to Parallelize Development](https://zachwills.net/how-to-use-claude-code-subagents-to-parallelize-development/)
- [Forcing Claude Code to TDD: An Agentic Red-Green-Refactor Loop](https://alexop.dev/posts/custom-tdd-workflow-claude-code-vue/)

---

## 8. 스킬 모범 사례

### 8.1 설계 패턴

#### 8.1.1 스킬 조직화

**플랫 네임스페이스**:
```
skills/
  skill-name-1/
  skill-name-2/
  skill-name-3/
```

**이점**:
- 모든 스킬이 단일 검색 가능 네임스페이스
- 계층 구조 없음 (복잡도 감소)

**명명 규칙**:
- ✅ **동사 우선, 능동태**: `creating-skills`, `testing-skills-with-subagents`
- ❌ **명사 우선**: `skill-creation`, `subagent-skill-testing`
- ✅ **Gerunds (-ing)**: 프로세스를 설명하는 데 적합
- ✅ **핵심 통찰력 반영**: `flatten-with-flags`, `root-cause-tracing`

#### 8.1.2 파일 구조 패턴

**Pattern 1: 자체 포함 스킬**
```
defense-in-depth/
  SKILL.md    # 모든 것 인라인
```
사용 시점: 모든 콘텐츠가 들어가고, 무거운 참조 불필요

**Pattern 2: 재사용 가능한 도구 포함**
```
condition-based-waiting/
  SKILL.md    # 개요 + 패턴
  example.ts  # 적응 가능한 작업 헬퍼
```
사용 시점: 도구가 재사용 가능한 코드 (내러티브 아님)

**Pattern 3: 무거운 참조 포함**
```
pptx/
  SKILL.md       # 개요 + 워크플로우
  pptxgenjs.md   # 600줄 API 참조
  ooxml.md       # 500줄 XML 구조
  scripts/       # 실행 가능 도구
```
사용 시점: 참조 자료가 인라인에 너무 큼

### 8.2 성능 최적화

#### 8.2.1 Claude Search Optimization (CSO)

**목표**: 미래의 Claude가 스킬을 **찾을 수 있도록** 최적화

**기법**:

**1. 풍부한 Description 필드**:
- 구체적 트리거, 증상, 상황 사용
- 문제 설명 (race conditions, 플래키 동작)
- 기술 중립적 (언어 특정 언급 최소화)

**2. 키워드 커버리지**:
- 에러 메시지: "Hook timed out", "ENOTEMPTY", "race condition"
- 증상: "flaky", "hanging", "zombie", "pollution"
- 동의어: "timeout/hang/freeze", "cleanup/teardown/afterEach"
- 도구: 실제 명령, 라이브러리 이름, 파일 유형

**3. 설명적 이름**:
- ✅ `condition-based-waiting` > `async-test-helpers`
- ✅ `root-cause-tracing` > `debugging-techniques`

#### 8.2.2 컨텍스트 관리

**Progressive Loading 활용**:
```markdown
# SKILL.md (간결하게, <5k 단어)
## Quick Reference
[빠른 참조 테이블]

## Detailed API
See `references/api.md` for full API documentation.
```

**references/api.md** (무제한):
- 포괄적 API 문서
- 수백 줄 예제
- 상세 설명

**Claude가 필요 시만 로드** → 컨텍스트 윈도우 보호

### 8.3 검증 체크리스트

#### 8.3.1 프론트엔드 검증 체크리스트

```markdown
☑️ Visual Verification: 스크린샷으로 확인
☑️ No JavaScript Errors: 콘솔 에러 없음
☑️ API Calls Correct: 올바른 API 호출
☑️ Data Rendering: 올바른 데이터 표시
☑️ User Flow Complete: 모든 작업 완료
☑️ Edge Cases Tested: 예외 상황 테스트
☑️ Repeated 2-3 Times: 일관된 동작

→ 모두 통과 = 작업 진정한 "완료"
```

#### 8.3.2 백엔드 검증 체크리스트

```markdown
☑️ Tests Pass: 모든 테스트 통과
☑️ Code Coverage: 적절한 커버리지 (예: >80%)
☑️ Linting Clean: 린트 에러 없음
☑️ Type Safety: 타입 체크 통과
☑️ Documentation Updated: 문서 업데이트
☑️ Security Scan: 보안 취약점 없음
☑️ Performance Baseline: 성능 기준 충족

→ 모두 통과 = 프로덕션 준비
```

### 8.4 안티 패턴

#### 8.4.1 피해야 할 패턴

**❌ 내러티브 예제**:
```markdown
# 잘못된 예
"In session 2025-10-03, we found empty projectDir caused..."
```
**이유**: 너무 구체적, 재사용 불가

**❌ 다중 언어 희석**:
```
example-js.js
example-py.py
example-go.go
```
**이유**: 품질 저하, 유지보수 부담

**❌ 플로우차트에 코드**:
```dot
step1 [label="import fs"];
step2 [label="read file"];
```
**이유**: 복사/붙여넣기 불가, 가독성 낮음

**❌ 일반 라벨**:
```dot
helper1 -> helper2 -> step3 -> pattern4
```
**이유**: 라벨이 의미론적 의미 없음

#### 8.4.2 플로우차트 사용 규칙

**사용해야 할 때**:
- 비자명한 결정 지점
- 프로세스 루프 (너무 일찍 멈출 수 있음)
- "A vs B 언제 사용" 결정

**사용하지 말아야 할 때**:
- 참조 자료 → 테이블, 리스트
- 코드 예제 → 마크다운 블록
- 선형 지침 → 번호 매긴 리스트
- 의미 없는 라벨 (step1, helper2)

**출처**:
- [Skill authoring best practices - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [How to create Skills for Claude: steps and examples](https://claude.com/blog/how-to-create-skills-key-steps-limitations-and-examples)
- [Claude Code: Best practices for agentic coding](https://www.anthropic.com/engineering/claude-code-best-practices)

---

## 참고 문헌 및 출처

### 공식 문서 (Anthropic)

1. [Agent Skills - Claude Code Docs](https://code.claude.com/docs/en/skills)
2. [Agent Skills - Claude Docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
3. [Skill authoring best practices - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
4. [Introducing Agent Skills | Claude](https://claude.com/blog/skills)
5. [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
6. [How to create Skills for Claude: steps and examples](https://claude.com/blog/how-to-create-skills-key-steps-limitations-and-examples)
7. [Skills explained: How Skills compares to prompts, Projects, MCP, and subagents](https://claude.com/blog/skills-explained)
8. [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol)
9. [Claude Code: Best practices for agentic coding](https://www.anthropic.com/engineering/claude-code-best-practices)

### 기술 심층 분석

10. [Claude Agent Skills: A First Principles Deep Dive](https://leehanchung.github.io/blogs/2025/10/26/claude-skills-deep-dive/)
11. [Inside Claude Code Skills: Structure, prompts, invocation | Mikhail Shilkov](https://mikhail.io/2025/10/claude-code-skills/)
12. [Understanding Claude Code's Full Stack: MCP, Skills, Subagents, and Hooks](https://alexop.dev/posts/understanding-claude-code-full-stack/)
13. [Claude Skills vs. MCP: A Technical Comparison](https://intuitionlabs.ai/articles/claude-skills-vs-mcp)
14. [Understanding Claude Skills: What They Are, How They Work, and the Token Economics](https://medium.com/@schwicht/understanding-claude-skills-what-they-are-how-they-work-and-the-token-economics-d2d92369b6e3)

### 커뮤니티 리소스

15. [GitHub - anthropics/skills](https://github.com/anthropics/skills)
16. [GitHub - travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)
17. [GitHub - ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
18. [GitHub - obra/superpowers: Claude Code superpowers: core skills library](https://github.com/obra/superpowers)
19. [Claude Skills Marketplace - SkillsMP](https://skillsmp.com/)
20. [writing-skills - Claude Skills](https://claude-plugins.dev/skills/@obra/superpowers/writing-skills)

### TDD 및 스킬 개발 방법론

21. [Forcing Claude Code to TDD: An Agentic Red-Green-Refactor Loop](https://alexop.dev/posts/custom-tdd-workflow-claude-code-vue/)
22. [Superpowers Deep Dive: The Ultimate Claude Skills Library for Development Excellence](https://skills.deeptoai.com/en/docs/development/superpowers-deep-dive)
23. [Superpowers to turn Claude Code into a real senior developer](https://betazeta.dev/blog/claude-code-superpowers/)
24. [Superpowers: How I'm using coding agents in October 2025](https://blog.fsck.com/2025/10/09/superpowers/)

### 병렬 에이전트 및 서브에이전트

25. [How to Use Claude Code Subagents to Parallelize Development](https://zachwills.net/how-to-use-claude-code-subagents-to-parallelize-development/)
26. [Subagents - Claude Code Docs](https://docs.claude.com/en/docs/claude-code/sub-agents)
27. [Claude Code Subagents: The Revolutionary Multi-Agent Development System](https://www.cursor-ide.com/blog/claude-code-subagents)
28. [Understanding Claude Code: Skills vs Commands vs Subagents](https://www.youngleaders.tech/p/claude-skills-commands-subagents-plugins)
29. [Claude Code Skills vs Subagents - When to Use What?](https://dev.to/nunc/claude-code-skills-vs-subagents-when-to-use-what-4d12)

### MCP 통합

30. [Model Context Protocol (MCP) - Claude Docs](https://docs.anthropic.com/en/docs/build-with-claude/mcp)
31. [What is Model Context Protocol? Connect AI to your world](https://claude.com/blog/what-is-model-context-protocol)
32. [How to Use Model Context Protocol (MCP) with Claude](https://www.codecademy.com/article/how-to-use-model-context-protocol-mcp-with-claude-step-by-step-guide-with-examples)
33. [MCP Integration - Claude Skills](https://claude-plugins.dev/skills/@anthropics/claude-code/mcp-integration)

### 토큰 효율성 및 최적화

34. [Claude Skills Solve the Context Window Problem](https://tylerfolkman.substack.com/p/the-complete-guide-to-claude-skills)
35. [How to Optimize Claude Code Token Usage](https://claudelog.com/faqs/how-to-optimize-claude-code-token-usage/)
36. [Optimizing Token Efficiency in Claude Code Workflows](https://medium.com/@pierreyohann16/optimizing-token-efficiency-in-claude-code-workflows-managing-large-model-context-protocol-f41eafdab423)
37. [Claude Skills: A Guide to Beating the AI Context Window Limit](https://www.aifire.co/p/claude-skills-a-guide-to-beating-the-ai-context-window-limit)

### 실전 가이드 및 튜토리얼

38. [How to Use Skills in Claude Code: Install Path, Project Scoping & Testing](https://skywork.ai/blog/how-to-use-skills-in-claude-code-install-path-project-scoping-testing/)
39. [Claude Code Skills — Equipping Your Claude Code Agents with more Superpowers](https://medium.com/@ooi_yee_fei/claude-code-skills-superpowering-claude-code-agents-a42b44a58ae2)
40. [How to Create Custom Claude Skills: A Complete Step-by-Step Guide](https://developer.tenten.co/how-to-create-custom-claude-skills-a-complete-step-by-step-guide)
41. [What are Skills? | Claude Help Center](https://support.claude.com/en/articles/12512176-what-are-skills)
42. [How to create custom Skills | Claude Help Center](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
43. [Using Skills in Claude | Claude Help Center](https://support.claude.com/en/articles/12512180-using-skills-in-claude)

### 특정 스킬 및 도구

44. [Playwright Skill for Claude Code](https://github.com/lackeyjb/playwright-skill)
45. [Playwright MCP Claude Code](https://testomat.io/blog/playwright-mcp-claude-code/)
46. [writing-plans - Claude Skills](https://claude-plugins.dev/skills/@hmps/agent-tools/writing-plans)
47. [systematic-debugging - Claude Skill by obra](https://skillsmp.com/skills/obra-superpowers-skills-systematic-debugging-skill-md)

---

**보고서 작성 완료**
**최종 업데이트**: 2025-12-15
**총 출처 수**: 47개 (요구사항 40+ 충족)

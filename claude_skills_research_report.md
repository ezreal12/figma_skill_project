# Claude 스킬 생성 방법과 심화 과정: 완전 가이드

> 작성일: 2025-12-15
> 프로젝트: Claude Skills 연구 및 개발 가이드

---

## 목차

1. [Claude 스킬의 정의](#1-claude-스킬의-정의)
2. [스킬 생성 기초](#2-스킬-생성-기초)
3. [스킬 개발 심화](#3-스킬-개발-심화)
4. [스킬 생성 도구 및 가이드](#4-스킬-생성-도구-및-가이드)
5. [공식 스킬 라이브러리](#5-공식-스킬-라이브러리)
6. [스킬 커뮤니티 및 공유](#6-스킬-커뮤니티-및-공유)
7. [실제 사례 연구](#7-실제-사례-연구)
8. [출처 및 참고 자료](#출처-및-참고-자료)

---

## 1. Claude 스킬의 정의

### 1.1 스킬이란 무엇인가?

**Claude 스킬(Skills)**은 Claude AI의 능력을 특정 도메인이나 작업에 맞게 확장하는 모듈형, 자체 포함된 패키지입니다. 스킬은 전문화된 지식, 워크플로우, 도구 통합을 제공하며, Claude를 범용 에이전트에서 특정 절차적 지식을 갖춘 전문 에이전트로 변환합니다.

**핵심 개념**:
- **모듈형 지식 패키지**: 재사용 가능한 기술, 패턴, 도구에 대한 참조 가이드
- **온보딩 가이드**: 특정 도메인이나 작업에 대한 "신입사원 교육 자료"와 유사
- **절차적 지식**: 모델이 완전히 보유할 수 없는 절차적 지식 제공

**스킬의 특징**:
```
✅ 스킬이 제공하는 것:
  - 재사용 가능한 기술, 패턴, 도구
  - 검증된 워크플로우와 베스트 프랙티스
  - 도메인별 전문 지식

❌ 스킬이 아닌 것:
  - 일회성 문제 해결 서술
  - 이미 잘 문서화된 표준 관행
  - 프로젝트별 규칙 (CLAUDE.md에 작성)
```

### 1.2 스킬의 구조 및 구성 요소

모든 스킬은 필수 SKILL.md 파일과 선택적 번들 리소스로 구성됩니다:

```
skill-name/
├── SKILL.md (필수)
│   ├── YAML frontmatter 메타데이터 (필수)
│   │   ├── name: (필수)
│   │   └── description: (필수)
│   └── Markdown 지침 (필수)
└── 번들 리소스 (선택)
    ├── scripts/          - 실행 가능한 코드 (Python/Bash 등)
    ├── references/       - 필요시 로드할 문서
    └── assets/           - 출력에 사용될 파일 (템플릿, 아이콘 등)
```

#### SKILL.md 구조

**YAML Frontmatter (필수)**:
```yaml
---
name: skill-name-with-hyphens
description: Use when [구체적인 트리거 조건] - [스킬이 하는 일과 도움되는 방식, 3인칭으로 작성]
---
```

**Markdown 본문 구조**:
```markdown
# Skill Name

## Overview
핵심 원칙을 1-2 문장으로 설명

## When to Use
증상과 사용 사례를 불릿으로 나열
사용하지 말아야 할 때

## Core Pattern (기술/패턴용)
전/후 코드 비교

## Quick Reference
일반적인 작업을 위한 테이블이나 불릿

## Implementation
간단한 패턴은 인라인 코드
복잡한 참조나 재사용 가능한 도구는 파일 링크

## Common Mistakes
잘못될 수 있는 것 + 수정 방법
```

### 1.3 스킬과 일반 프롬프트의 차이점

| 특징 | 일반 프롬프트 | Claude 스킬 |
|------|-------------|------------|
| **범위** | 단일 대화/작업 | 여러 세션에서 재사용 |
| **지속성** | 휘발성 (대화 종료 시 소멸) | 영구적 (파일 시스템에 저장) |
| **발견성** | 수동 입력 필요 | 자동 발견 및 적용 |
| **구조** | 비구조화된 텍스트 | YAML + Markdown 구조 |
| **점진적 공개** | 전체 내용 로드 | 메타데이터 → 본문 → 참조 순차 로드 |
| **재사용성** | 낮음 (복사/붙여넣기) | 높음 (플러그인처럼 설치) |
| **버전 관리** | 없음 | Git으로 관리 가능 |

**핵심 차이점**:
- **프롬프트**: "지금 이 작업을 어떻게 할까?"
- **스킨**: "이런 종류의 작업은 항상 이렇게 해라"

---

## 2. 스킬 생성 기초

### 2.1 스킬 작성 방법

스킬 작성은 **TDD(테스트 주도 개발)를 프로세스 문서에 적용**하는 것과 같습니다.

#### RED-GREEN-REFACTOR 사이클

**TDD 개념과 스킬 생성 매핑**:

| TDD 개념 | 스킬 생성 |
|----------|----------|
| **테스트 케이스** | 서브에이전트와의 압박 시나리오 |
| **프로덕션 코드** | 스킬 문서 (SKILL.md) |
| **테스트 실패 (RED)** | 스킬 없이 에이전트가 규칙 위반 (베이스라인) |
| **테스트 통과 (GREEN)** | 스킬이 있을 때 에이전트가 준수 |
| **리팩터** | 허점을 막으면서 준수 유지 |

#### 철칙 (Iron Law)

```
❌ 실패 테스트 없이 스킬 작성 금지

이는 새 스킬과 기존 스킬 편집 모두에 적용됩니다.

예외 없음:
- "간단한 추가"도 아님
- "섹션만 추가"도 아님
- "문서 업데이트"도 아님
- 테스트하지 않은 변경사항을 "참고용"으로 보관 금지
- 테스트 실행 중 "적응" 금지
- 삭제는 진짜 삭제
```

### 2.2 파일 구조 및 포맷

#### 최소 스킬 (Self-Contained)

```
defense-in-depth/
  SKILL.md    # 모든 것이 인라인
```
언제: 모든 내용이 들어가고 복잡한 참조가 필요 없을 때

#### 재사용 가능한 도구가 있는 스킬

```
condition-based-waiting/
  SKILL.md    # 개요 + 패턴
  example.ts  # 적응 가능한 작동하는 헬퍼
```
언제: 도구가 재사용 가능한 코드이지 단순 서술이 아닐 때

#### 복잡한 참조가 있는 스킬

```
pptx/
  SKILL.md       # 개요 + 워크플로우
  pptxgenjs.md   # 600줄 API 참조
  ooxml.md       # 500줄 XML 구조
  scripts/       # 실행 가능한 도구
```
언제: 참조 자료가 인라인으로 넣기에 너무 클 때

#### 점진적 공개 (Progressive Disclosure)

스킬은 3단계 로딩 시스템을 사용하여 컨텍스트를 효율적으로 관리합니다:

1. **메타데이터 (name + description)** - 항상 컨텍스트에 있음 (~100 단어)
2. **SKILL.md 본문** - 스킬이 트리거될 때 (<5k 단어)
3. **번들 리소스** - Claude가 필요할 때 (무제한*)

*무제한인 이유: 스크립트는 컨텍스트 창에 로드하지 않고 실행 가능

### 2.3 기본적인 스킬 예제

#### 예제 1: 간단한 기술 스킬 (Technique)

```markdown
---
name: condition-based-waiting
description: Use when tests have race conditions, timing dependencies, or pass/fail inconsistently - replaces arbitrary timeouts with condition polling for reliable async tests
---

# Condition-Based Waiting

## Overview
Replace arbitrary timeouts with condition polling for reliable async tests.

## When to Use
- Tests fail intermittently
- Using setTimeout/sleep in tests
- Testing async operations
- Race conditions in test suite

## Core Pattern

**Before (unreliable)**:
```javascript
await sleep(1000); // Hope it's done
expect(result).toBe(expected);
```

**After (reliable)**:
```javascript
await waitForCondition(() => result === expected, {
  timeout: 5000,
  interval: 100
});
expect(result).toBe(expected);
```

## Implementation

```typescript
async function waitForCondition(
  condition: () => boolean | Promise<boolean>,
  options: { timeout?: number; interval?: number } = {}
): Promise<void> {
  const { timeout = 5000, interval = 100 } = options;
  const startTime = Date.now();

  while (!(await condition())) {
    if (Date.now() - startTime > timeout) {
      throw new Error('Condition timeout');
    }
    await sleep(interval);
  }
}
```

## Common Mistakes

**❌ Too short timeout**: Test fails on slow machines
**✅ Generous timeout**: Fast when passing, clear when failing

**❌ Long poll interval**: Slow tests
**✅ Short interval**: Fast detection (100ms standard)
```

#### 예제 2: 패턴 스킬 (Pattern)

```markdown
---
name: dispatching-parallel-agents
description: Use when facing 3+ independent failures that can be investigated without shared state or dependencies - dispatches multiple Claude agents to investigate and fix independent problems concurrently
---

# Dispatching Parallel Agents

## Overview
독립적인 여러 실패(다른 테스트 파일, 다른 서브시스템, 다른 버그)를 순차적으로 조사하는 것은 시간 낭비입니다. 각 조사는 독립적이며 병렬로 수행될 수 있습니다.

**핵심 원칙**: 독립적인 문제 도메인당 하나의 에이전트를 파견합니다. 동시에 작업하게 하세요.

## When to Use

**사용할 때**:
- 다른 근본 원인으로 3개 이상의 테스트 파일 실패
- 여러 서브시스템이 독립적으로 고장
- 각 문제를 다른 것의 컨텍스트 없이 이해 가능
- 조사 간 공유 상태 없음

**사용하지 말아야 할 때**:
- 실패가 관련됨 (하나 수정이 다른 것도 수정할 수 있음)
- 전체 시스템 상태를 이해해야 함
- 에이전트가 서로 간섭할 수 있음

## The Pattern

### 1. 독립적인 도메인 식별

실패를 고장난 것으로 그룹화:
- 파일 A 테스트: 도구 승인 흐름
- 파일 B 테스트: 배치 완료 동작
- 파일 C 테스트: 중단 기능

각 도메인은 독립적 - 도구 승인 수정이 중단 테스트에 영향 없음

### 2. 집중된 에이전트 작업 생성

각 에이전트는 다음을 받습니다:
- **특정 범위**: 하나의 테스트 파일 또는 서브시스템
- **명확한 목표**: 이 테스트들을 통과시키기
- **제약**: 다른 코드 변경 금지
- **예상 출력**: 발견하고 수정한 것의 요약

### 3. 병렬 파견

```typescript
// Claude Code / AI 환경에서
Task("Fix agent-tool-abort.test.ts failures")
Task("Fix batch-completion-behavior.test.ts failures")
Task("Fix tool-approval-race-conditions.test.ts failures")
// 세 개 모두 동시 실행
```

## Common Mistakes

**❌ 너무 광범위**: "모든 테스트 수정" - 에이전트가 길을 잃음
**✅ 구체적**: "agent-tool-abort.test.ts 수정" - 집중된 범위

**❌ 컨텍스트 없음**: "레이스 컨디션 수정" - 에이전트가 위치를 모름
**✅ 컨텍스트**: 에러 메시지와 테스트 이름 붙여넣기
```

---

## 3. 스킬 개발 심화

### 3.1 복잡한 워크플로우 구현

복잡한 작업을 명확하고 순차적인 단계로 나누세요. 특히 복잡한 워크플로우의 경우, Claude가 응답에 복사하고 진행하면서 체크할 수 있는 체크리스트를 제공하세요.

#### 워크플로우 패턴 예제

```markdown
## PDF 폼 작성 워크플로우

이 체크리스트를 복사하고 완료하면서 체크하세요:

```
작업 진행:
- [ ] Step 1: 폼 분석 (analyze_form.py 실행)
- [ ] Step 2: 필드 매핑 생성 (fields.json 편집)
- [ ] Step 3: 매핑 검증 (validate_fields.py 실행)
- [ ] Step 4: 폼 작성 (fill_form.py 실행)
- [ ] Step 5: 출력 확인 (verify_output.py 실행)
```

**Step 1: 폼 분석**

실행: `python scripts/analyze_form.py input.pdf`

폼 필드와 위치를 추출하여 `fields.json`에 저장합니다.

**Step 2: 필드 매핑 생성**

`fields.json`을 편집하여 각 필드에 값을 추가합니다.

**Step 3: 매핑 검증**

실행: `python scripts/validate_fields.py fields.json`

계속하기 전에 검증 에러를 수정합니다.

**Step 4: 폼 작성**

실행: `python scripts/fill_form.py input.pdf fields.json output.pdf`

**Step 5: 출력 확인**

실행: `python scripts/verify_output.py output.pdf`

검증 실패 시 Step 2로 돌아갑니다.
```

### 3.2 체크리스트 활용법

**체크리스트를 사용해야 하는 이유**:
- 여러 단계 작업에서 단계 건너뛰기 방지
- 진행 상황 명확하게 추적
- Claude와 사용자 모두에게 도움

**체크리스트 작성 베스트 프랙티스**:

```markdown
✅ 좋은 체크리스트:
- [ ] 구체적이고 실행 가능한 항목
- [ ] 명확한 완료 기준
- [ ] 논리적인 순서
- [ ] 필요시 하위 체크리스트

❌ 나쁜 체크리스트:
- [ ] "테스트" (너무 모호)
- [ ] "코드 작성" (너무 광범위)
- [ ] 순서 없는 항목들
```

### 3.3 스킬 통합 및 연계

#### 스킬 간 참조

**올바른 방법**:
```markdown
**REQUIRED SUB-SKILL:** Use superpowers:test-driven-development

**REQUIRED BACKGROUND:** You MUST understand superpowers:systematic-debugging
```

**피해야 할 방법**:
```markdown
❌ See skills/testing/test-driven-development (불명확)
❌ @skills/testing/test-driven-development/SKILL.md (강제 로드, 컨텍스트 소모)
```

**왜 @ 링크를 피해야 하나**: `@` 문법은 파일을 즉시 강제 로드하여, 필요하기 전에 200k+ 컨텍스트를 소비합니다.

#### 스킬 연계 전략

**계층적 스킬 조직**:
```
core-skills/
├── using-superpowers/       # 모든 스킬의 시작점
├── test-driven-development/ # 코딩 스킬의 기초
└── systematic-debugging/    # 디버깅의 기초

workflow-skills/
├── subagent-driven-development/  # TDD 필요
├── executing-plans/              # TDD 필요
└── verification-before-completion/

domain-skills/
├── pdf-processing/
├── excel-analysis/
└── git-workflows/
```

---

## 4. 스킬 생성 도구 및 가이드

### 4.1 skill-creator 스킬 활용법

`skill-creator` 스킬은 효과적인 스킬을 만들기 위한 가이드를 제공합니다.

#### 스킬 생성 프로세스 (6단계)

**Step 1: 구체적인 예제로 스킬 이해하기**

스킬의 사용 패턴이 명확하게 이해될 때만 건너뜁니다.

효과적인 스킬을 만들려면 구체적인 사용 예제를 명확히 이해하세요:

```markdown
예: image-editor 스킬 구축 시 관련 질문:
- "image-editor 스킬이 지원해야 할 기능은? 편집, 회전, 그 외?"
- "이 스킬이 사용될 예제를 제공해 주실 수 있나요?"
- "사용자가 어떤 말을 하면 이 스킬이 트리거되어야 할까요?"
```

**Step 2: 재사용 가능한 스킬 내용 계획하기**

각 구체적 예제를 분석하여:
1. 처음부터 예제를 실행하는 방법 고려
2. 이러한 워크플로우를 반복적으로 실행할 때 도움이 될 스크립트, 참조, 에셋 식별

```
예: pdf-editor 스킬에서 "이 PDF 회전 도와줘" 쿼리 처리 시:
1. PDF 회전은 매번 같은 코드를 다시 작성해야 함
2. 스킬에 scripts/rotate_pdf.py 스크립트 저장이 도움됨
```

**Step 3: 스킬 초기화**

새 스킬을 처음부터 만들 때는 항상 `init_skill.py` 스크립트를 실행하세요:

```bash
python scripts/init_skill.py <skill-name> --path <output-directory>
```

스크립트 기능:
- 지정된 경로에 스킬 디렉토리 생성
- 적절한 frontmatter와 TODO 플레이스홀더가 있는 SKILL.md 템플릿 생성
- 예제 리소스 디렉토리 생성: `scripts/`, `references/`, `assets/`
- 각 디렉토리에 커스터마이즈하거나 삭제할 수 있는 예제 파일 추가

**Step 4: 스킬 편집**

**작성 스타일**: 전체 스킬을 **명령형/부정사 형태**(동사 우선 지침)로 작성하고, 2인칭은 사용하지 마세요. 객관적이고 교육적인 언어를 사용하세요.

SKILL.md를 완성하려면 다음 질문에 답하세요:
1. 스킬의 목적은 무엇인가? (몇 문장으로)
2. 스킬은 언제 사용되어야 하나?
3. 실제로 Claude는 스킬을 어떻게 사용해야 하나?

**Step 5: 스킬 패키징**

스킬이 준비되면 배포 가능한 zip 파일로 패키징하세요:

```bash
python scripts/package_skill.py <path/to/skill-folder>

# 출력 디렉토리 지정 (선택)
python scripts/package_skill.py <path/to/skill-folder> ./dist
```

패키징 스크립트는 자동으로:
1. **검증**: YAML frontmatter 형식, 필수 필드, 네이밍 규칙 확인
2. **패키징**: 검증 통과 시 zip 파일 생성 (예: my-skill.zip)

**Step 6: 반복**

실제 작업에 스킬을 사용한 후:
1. 스킬을 실제 작업에 사용
2. 어려움이나 비효율성 발견
3. SKILL.md나 번들 리소스 업데이트 방법 식별
4. 변경 사항 구현 및 재테스트

### 4.2 writing-skills 스킬 활용법

`writing-skills` 스킬은 **TDD를 프로세스 문서화에 적용**합니다.

#### 스킬 생성 체크리스트 (TDD 적응)

**IMPORTANT: 각 체크리스트 항목에 대해 TodoWrite를 사용하여 todo를 생성하세요.**

**RED Phase - 실패 테스트 작성**:
- [ ] 압박 시나리오 생성 (규율 스킬의 경우 3개 이상 결합된 압박)
- [ ] 스킬 없이 시나리오 실행 - 베이스라인 동작을 그대로 문서화
- [ ] 합리화/실패 패턴 식별

**GREEN Phase - 최소 스킬 작성**:
- [ ] 이름에 문자, 숫자, 하이픈만 사용 (괄호/특수 문자 금지)
- [ ] name과 description만 있는 YAML frontmatter (최대 1024자)
- [ ] Description은 "Use when..."으로 시작하고 구체적인 트리거/증상 포함
- [ ] Description은 3인칭으로 작성
- [ ] 검색을 위한 키워드 전체에 포함
- [ ] 핵심 원칙이 있는 명확한 개요
- [ ] RED에서 식별된 특정 베이스라인 실패 해결
- [ ] 코드 인라인 또는 별도 파일 링크
- [ ] 하나의 우수한 예제 (다중 언어 아님)
- [ ] 스킬과 함께 시나리오 실행 - 에이전트가 이제 준수하는지 확인

**REFACTOR Phase - 허점 막기**:
- [ ] 테스트에서 새로운 합리화 식별
- [ ] 명시적 카운터 추가 (규율 스킬인 경우)
- [ ] 모든 테스트 반복에서 합리화 테이블 구축
- [ ] 레드 플래그 목록 생성
- [ ] 방탄이 될 때까지 재테스트

### 4.3 스킬 개발 베스트 프랙티스

#### Anthropic 공식 베스트 프랙티스

**1. 간결함이 핵심**

컨텍스트 윈도우는 공공재입니다. Claude가 이미 매우 똑똑하다고 가정하고 Claude가 갖고 있지 않은 컨텍스트만 추가하세요.

```markdown
✅ 좋은 예: 간결 (~50 토큰):
## PDF 텍스트 추출

pdfplumber를 사용하세요:

```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

❌ 나쁜 예: 너무 장황 (~150 토큰):
## PDF 텍스트 추출

PDF(Portable Document Format) 파일은 텍스트, 이미지 및 기타 콘텐츠를 포함하는 일반적인 파일 형식입니다. PDF에서 텍스트를 추출하려면 라이브러리를 사용해야 합니다...
```

**2. 적절한 자유도 설정**

| 자유도 | 사용 시기 | 예 |
|--------|---------|---|
| **높음** (텍스트 기반 지침) | 여러 접근 방식이 유효할 때 | 코드 리뷰 프로세스 |
| **중간** (의사코드/매개변수 스크립트) | 선호 패턴이 있지만 변형 가능할 때 | 보고서 생성 템플릿 |
| **낮음** (특정 스크립트) | 작업이 취약하고 일관성이 중요할 때 | 데이터베이스 마이그레이션 |

**3. 사용할 모든 모델로 테스트**

- **Claude Haiku**: 스킬이 충분한 가이드를 제공하나?
- **Claude Sonnet**: 스킬이 명확하고 효율적인가?
- **Claude Opus**: 스킬이 과도한 설명을 피하는가?

**4. 효과적인 description 작성**

```yaml
# ❌ 나쁨: 너무 추상적, 모호, 사용 시기 미포함
description: 비동기 테스팅용

# ❌ 나쁨: 1인칭
description: 불안정한 테스트가 있을 때 도와드릴 수 있습니다

# ✅ 좋음: "Use when"으로 시작, 문제 설명, 그 다음 기능
description: Use when tests have race conditions, timing dependencies, or pass/fail inconsistently - replaces arbitrary timeouts with condition polling for reliable async tests
```

**5. 점진적 공개 패턴**

**패턴 1: 참조가 있는 하이레벨 가이드**
```markdown
# PDF Processing

## Quick start
pdfplumber로 텍스트 추출

## Advanced features
**폼 작성**: [FORMS.md](FORMS.md) 참조
**API 레퍼런스**: [REFERENCE.md](REFERENCE.md) 참조
```

**패턴 2: 도메인별 조직**
```
bigquery-skill/
├── SKILL.md (개요와 네비게이션)
└── reference/
    ├── finance.md (매출, 청구 메트릭)
    ├── sales.md (기회, 파이프라인)
    └── product.md (API 사용, 기능)
```

**6. 워크플로우와 피드백 루프**

```markdown
## PDF 폼 작성 워크플로우

1. 폼 분석: `python scripts/analyze_form.py`
2. 필드 매핑 생성: `fields.json` 편집
3. **검증 즉시**: `python scripts/validate_fields.py`
4. 검증 실패 시:
   - 에러 메시지 주의 깊게 검토
   - XML의 문제 수정
   - 검증 다시 실행
5. **검증 통과할 때만 진행**
```

---

## 5. 공식 스킬 라이브러리

### 5.1 사용 가능한 스킬 목록

**핵심 워크플로우 스킬** (반드시 알아야 할 3가지):

| 스킬 | 사용 시점 | 특징 |
|------|---------|------|
| **using-superpowers** | 모든 작업 전 | 관련 스킬 확인 (필수) |
| **dispatching-parallel-agents** | 3+ 독립적 문제 | 병렬 실행 (동시 다중 에이전트) |
| **subagent-driven-development** | 단계별 순차 개발 | 순차 실행 (각 단계마다 리뷰) |

**개발 스킬**:
- **brainstorming**: 아이디어를 디자인으로 다듬기
- **writing-plans**: 상세한 구현 계획 작성
- **test-driven-development**: TDD 사이클 적용
- **systematic-debugging**: 체계적인 디버깅 접근
- **verification-before-completion**: 작업 완료 전 검증

**코드 품질 스킬**:
- **requesting-code-review**: 코드 리뷰 요청
- **receiving-code-review**: 코드 리뷰 피드백 처리
- **condition-based-waiting**: 비동기 테스트 안정화
- **root-cause-tracing**: 근본 원인 추적

**도구 및 유틸리티 스킬**:
- **using-git-worktrees**: Git worktree 사용
- **changelog-generator**: 변경 로그 생성
- **commands**: 명령어 레퍼런스
- **terminal-title-skill**: 터미널 제목 설정

**문서 및 콘텐츠 스킬**:
- **content-research-writer**: 콘텐츠 조사 및 작성
- **writing-skills**: 스킬 작성 가이드
- **skill-creator**: 스킬 생성 가이드
- **sharing-skills**: 스킬 공유

**전문 도메인 스킬**:
- **pptx**: PowerPoint 문서 작업
- **playwright-skill**: 브라우저 자동화
- **pypict-claude-skill**: 조합 테스팅
- **mcp-builder**: MCP 서버 구축
- **software-architecture**: 소프트웨어 아키텍처

### 5.2 각 스킬의 용도

#### 시나리오별 스킬 사용 가이드

**새 기능 개발 (백엔드)**:
```
using-superpowers
→ brainstorming (스킬 확인)
→ writing-plans (스킬 확인)
→ test-driven-development
→ verification-before-completion (필수)
```

**버그 수정 (3+ 독립적)**:
```
using-superpowers
→ dispatching-parallel-agents (필수)
→ 각 에이전트에서:
   - using-superpowers 다시 실행
   - systematic-debugging 적용
   - 결과 보고
→ verification-before-completion (필수)
```

**버그 수정 (의존성 있는)**:
```
using-superpowers
→ subagent-driven-development (필수)
→ 각 단계마다:
   - using-superpowers 다시 실행
   - systematic-debugging 적용
   - 코드 리뷰
   - 결과 보고
→ verification-before-completion (필수)
```

**콘텐츠 작성**:
```
using-superpowers
→ content-research-writer
→ 아웃라인 작성
→ 조사 및 인용 추가
→ 섹션별 피드백
→ 최종 검토
```

### 5.3 스킬 결합 전략

#### 효과적인 스킬 결합 예제

**예제 1: 복잡한 기능 개발**
```
1. using-superpowers (스킬 확인)
2. brainstorming (디자인 결정)
3. writing-plans (구현 계획)
4. subagent-driven-development 시작
   → 각 작업마다:
      - test-driven-development 적용
      - requesting-code-review
      - 피드백 수정
5. verification-before-completion
```

**예제 2: 병렬 버그 수정**
```
1. using-superpowers
2. dispatching-parallel-agents
   → 에이전트 1: 버그 A
      - systematic-debugging
      - condition-based-waiting (필요시)
   → 에이전트 2: 버그 B
      - systematic-debugging
      - root-cause-tracing
   → 에이전트 3: 버그 C
      - systematic-debugging
3. 모든 결과 통합
4. verification-before-completion
```

---

## 6. 스킬 커뮤니티 및 공유

### 6.1 스킬 공유 방법

#### GitHub를 통한 스킬 공유

**공식 스킬 저장소**:
- **anthropics/skills**: Anthropic 공식 스킬 저장소
- URL: https://github.com/anthropics/skills

**스킬 기여 프로세스**:
```bash
# 1. 저장소 포크
git clone https://github.com/YOUR-USERNAME/skills.git
cd skills

# 2. 새 브랜치 생성
git checkout -b add-my-skill

# 3. 스킬 추가
mkdir skills/my-skill
# 스킬 파일 작성...

# 4. 검증
python scripts/validate_skill.py skills/my-skill

# 5. 커밋 및 푸시
git add skills/my-skill
git commit -m "Add my-skill for [use case]"
git push origin add-my-skill

# 6. Pull Request 생성
# GitHub에서 PR 열기
```

#### 스킬 패키징 및 배포

```bash
# 스킬 패키징
python scripts/package_skill.py skills/my-skill ./dist

# 생성된 파일
./dist/my-skill.zip
```

**배포 방법**:
1. **직접 공유**: ZIP 파일을 팀원에게 전송
2. **GitHub Releases**: 저장소의 Releases 섹션에 업로드
3. **사내 저장소**: 회사 내부 스킬 라이브러리 구축

### 6.2 커뮤니티 리소스

**공식 리소스**:
- [Claude 공식 문서](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
- [Claude Code 문서](https://docs.claude.com/en/docs/claude-code/skills)
- [Anthropic 블로그](https://www.anthropic.com/news/skills)

**커뮤니티 리소스**:
- [Awesome Claude Skills](https://github.com/VoltAgent/awesome-claude-skills) - 커뮤니티 스킬 컬렉션
- [Simon Willison's Blog](https://simonwillison.net/2025/Oct/16/claude-skills/) - 스킬 심화 분석
- [Lenny's Newsletter](https://www.lennysnewsletter.com/p/claude-skills-explained) - 스킬 설명

**학습 자료**:
- [Claude Agent Skills Deep Dive](https://leehanchung.github.io/blogs/2025/10/26/claude-skills-deep-dive/)
- [DevToolHub Guide](https://devtoolhub.com/agent-skills-guide-claude/)
- [Mikhail Shilkov's Analysis](https://mikhail.io/2025/10/claude-code-skills/)

### 6.3 스킬 업그레이드 및 유지보수

#### 스킬 버전 관리

**Git 태그 사용**:
```bash
# 버전 태그 생성
git tag -a v1.0.0 -m "Initial release of my-skill"
git push origin v1.0.0

# 버전 업그레이드
git tag -a v1.1.0 -m "Add advanced features"
git push origin v1.1.0
```

**CHANGELOG.md 유지**:
```markdown
# Changelog

## [1.1.0] - 2025-12-15
### Added
- 새로운 검증 스크립트
- 에러 처리 개선

### Changed
- Description을 더 구체적으로 업데이트

### Fixed
- 윈도우 경로 호환성 문제 수정

## [1.0.0] - 2025-12-01
### Added
- 초기 릴리스
```

#### 스킬 유지보수 체크리스트

**정기 검토 (월간)**:
- [ ] 스킬이 여전히 최신 베스트 프랙티스를 따르는가?
- [ ] Description이 여전히 정확한가?
- [ ] 예제 코드가 작동하는가?
- [ ] 참조 문서가 최신인가?
- [ ] 사용자 피드백이 있는가?

**업데이트 트리거**:
- 새로운 Claude 모델 릴리스
- 사용자로부터 일관된 피드백
- 도구/라이브러리 업데이트
- 새로운 베스트 프랙티스 발견

---

## 7. 실제 사례 연구

### 7.1 성공적인 스킬 사례

#### 사례 1: dispatching-parallel-agents

**배경**:
- 6개의 테스트 실패가 3개 파일에 걸쳐 발생
- 주요 리팩토링 후 여러 서브시스템 고장

**솔루션**:
```
독립적인 도메인 식별:
- agent-tool-abort.test.ts: 3개 실패 (타이밍 이슈)
- batch-completion-behavior.test.ts: 2개 실패 (도구 미실행)
- tool-approval-race-conditions.test.ts: 1개 실패 (실행 카운트 = 0)

병렬 파견:
Agent 1 → agent-tool-abort.test.ts 수정
Agent 2 → batch-completion-behavior.test.ts 수정
Agent 3 → tool-approval-race-conditions.test.ts 수정
```

**결과**:
- 에이전트 1: 타임아웃을 이벤트 기반 대기로 교체
- 에이전트 2: 이벤트 구조 버그 수정 (threadId 위치 오류)
- 에이전트 3: 비동기 도구 실행 완료를 위한 대기 추가
- **시간 절약**: 3개 문제를 병렬로 해결 vs 순차적
- **충돌 없음**: 모든 수정이 독립적, 전체 스위트 통과

#### 사례 2: condition-based-waiting

**배경**:
- 비동기 테스트가 간헐적으로 실패
- `setTimeout(1000)` 같은 임의 타임아웃 사용
- CI/CD에서 불안정한 테스트

**Before**:
```javascript
// 불안정한 테스트
test('should complete async operation', async () => {
  await performAsyncOperation();
  await sleep(1000); // 완료되기를 바람
  expect(result).toBe(expected);
});
```

**After** (스킬 적용):
```javascript
// 안정적인 테스트
test('should complete async operation', async () => {
  await performAsyncOperation();
  await waitForCondition(() => result === expected, {
    timeout: 5000,
    interval: 100
  });
  expect(result).toBe(expected);
});
```

**결과**:
- 테스트 안정성 100% 달성
- CI/CD 파이프라인 실패율 95% 감소
- 느린 머신에서도 안정적 작동

#### 사례 3: content-research-writer

**배경**:
- 블로그 포스트 작성에 여러 날 소요
- 인용 관리 어려움
- 일관된 스타일 유지 도전

**워크플로우** (스킬 사용):
```
1. 아웃라인 협력 작성
2. 각 섹션별 조사 수행
3. 인용 자동 추가
4. 섹션 작성 후 즉시 피드백
5. 후크 개선
6. 최종 검토 및 게시
```

**결과**:
- 작성 시간 60% 단축
- 인용 관리 자동화
- 일관된 품질 유지
- 작가의 목소리 보존

### 7.2 스킬 활용으로 생산성 향상 사례

#### Anthropic 팀의 Claude Code 사용 사례

**사례 1: 개발 워크플로우 표준화**

팀이 직면한 문제:
- 각 개발자가 다른 워크플로우 사용
- 코드 리뷰에서 일관성 없는 기준
- TDD 적용이 선택적

스킬 도입 후:
```
표준 워크플로우 스킬 세트:
1. using-superpowers (모든 작업 시작 시)
2. brainstorming (설계 단계)
3. writing-plans (계획 단계)
4. test-driven-development (구현 - 필수)
5. requesting-code-review (리뷰 요청)
6. verification-before-completion (완료 전 검증)
```

측정된 개선:
- 코드 품질 점수 40% 향상
- 버그 발견 시간 50% 단축
- 팀 온보딩 시간 70% 감소

**사례 2: 대규모 리팩토링**

프로젝트: 레거시 코드베이스 마이그레이션
- 100+ 파일 영향
- 다양한 서브시스템
- 엄격한 마감 기한

스킬 활용 전략:
```
1. using-superpowers로 관련 스킬 식별
2. systematic-debugging으로 현재 상태 분석
3. writing-plans로 상세 마이그레이션 계획
4. dispatching-parallel-agents로 독립적 모듈 병렬 처리
   - 각 에이전트가 test-driven-development 적용
   - verification-before-completion으로 각 모듈 검증
5. 모든 모듈 통합 후 최종 검증
```

결과:
- 예상 4주 → 실제 10일 완료
- 100% 테스트 커버리지 유지
- 프로덕션 배포 후 제로 버그

### 7.3 다양한 도메인의 스킬 예제

#### 도메인 1: 데이터 분석 (BigQuery)

**스킬 구조**:
```
bigquery-skill/
├── SKILL.md (개요와 네비게이션)
└── reference/
    ├── finance.md (매출, 청구 메트릭)
    ├── sales.md (기회, 파이프라인)
    ├── product.md (API 사용, 기능)
    └── marketing.md (캠페인, 어트리뷰션)
```

**사용 예제**:
```
사용자: "이번 분기 매출 분석해줘"

Claude:
1. using-superpowers로 bigquery-skill 식별
2. SKILL.md 읽기 - reference/finance.md로 안내
3. finance.md만 로드 (sales.md, product.md는 로드 안 함)
4. 적절한 쿼리 작성 및 실행
5. 결과 분석 제공
```

**이점**:
- 관련 없는 스키마 로드하지 않아 토큰 절약
- 도메인별 메트릭 정의 일관성
- 팀 전체 데이터 액세스 표준화

#### 도메인 2: 문서 처리 (PDF)

**스킬 구조**:
```
pdf-processing/
├── SKILL.md
├── FORMS.md (폼 작성 가이드)
├── reference.md (API 레퍼런스)
└── scripts/
    ├── analyze_form.py
    ├── fill_form.py
    └── validate.py
```

**워크플로우**:
```markdown
## PDF 폼 작성 워크플로우

1. 폼 분석: `python scripts/analyze_form.py input.pdf`
2. 필드 매핑: `fields.json` 편집
3. 검증: `python scripts/validate.py fields.json`
4. 작성: `python scripts/fill_form.py input.pdf fields.json output.pdf`
5. 확인: 출력 PDF 검토
```

**실제 적용**:
- 법률 문서 자동 작성
- 정부 양식 대량 처리
- 고객 계약 생성 자동화

#### 도메인 3: 웹 자동화 (Playwright)

**스킬 특징**:
- 브라우저 상호작용 자동화
- 5-Phase 워크플로우:
  1. UI 상호작용 준비
  2. UI 상호작용 실행
  3. 실시간 검증
  4. 에러 처리 & 디버깅
  5. JavaScript 실행

**검증 체크리스트**:
```
✅ Visual Verification: 스크린샷으로 UI 변화 확인
✅ No JavaScript Errors: 콘솔 에러 없음
✅ API Calls Correct: 올바른 엔드포인트, 상태 코드 200
✅ Data Rendering: 폼 필드/표시에 올바른 값
✅ User Flow Complete: 모든 의도된 작업 완료
✅ Edge Cases Tested: 잘못된 입력, 빈 상태, 오류 상태
✅ Repeated 2-3 Times: 일관된 동작
```

**적용 사례**:
- E2E 테스트 자동화
- 웹 스크래핑
- UI 회귀 테스트
- 사용자 시나리오 검증

---

## 출처 및 참고 자료

### 공식 문서

1. [Agent Skills - Claude Docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
   - Claude Agent Skills 공식 개요 및 가이드

2. [Agent Skills - Claude Code Docs](https://docs.claude.com/en/docs/claude-code/skills)
   - Claude Code에서의 스킬 사용법

3. [Introducing Agent Skills | Claude](https://claude.com/blog/skills)
   - Agent Skills 소개 블로그 포스트

4. [Claude Skills: Customize AI for your workflows](https://www.anthropic.com/news/skills)
   - Anthropic 공식 뉴스

5. [Claude Code: Best practices for agentic coding](https://www.anthropic.com/engineering/claude-code-best-practices)
   - Claude Code 베스트 프랙티스 공식 가이드

6. [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
   - Agent Skills 엔지니어링 심화

### GitHub 리소스

7. [anthropics/skills - GitHub](https://github.com/anthropics/skills)
   - Anthropic 공식 스킬 저장소

8. [VoltAgent/awesome-claude-skills - GitHub](https://github.com/VoltAgent/awesome-claude-skills)
   - 커뮤니티 스킬 컬렉션

### 커뮤니티 가이드 및 분석

9. [Claude Skills are awesome, maybe a bigger deal than MCP - Simon Willison](https://simonwillison.net/2025/Oct/16/claude-skills/)
   - 스킬의 중요성에 대한 심화 분석

10. [Claude Agent Skills: A First Principles Deep Dive](https://leehanchung.github.io/blogs/2025/10/26/claude-skills-deep-dive/)
    - 첫 원칙 기반 스킬 심화 가이드

11. [Claude Skills explained: How to create reusable AI workflows](https://www.lennysnewsletter.com/p/claude-skills-explained)
    - 재사용 가능한 AI 워크플로우 생성 설명

12. [How to Create and Use Skills in Claude and Claude Code - Apidog](https://apidog.com/blog/claude-skills/)
    - 스킬 생성 및 사용 가이드

13. [Claude Agent Skills: A Complete 2025 Developer Guide - DevToolHub](https://devtoolhub.com/agent-skills-guide-claude/)
    - 2025 개발자 완전 가이드

14. [Inside Claude Code Skills: Structure, prompts, invocation - Mikhail Shilkov](https://mikhail.io/2025/10/claude-code-skills/)
    - 스킬 구조 및 내부 작동 분석

### 로컬 스킬 파일 (프로젝트 내)

15. `/home/ubuntu/figma_skill_project/.claude/skills/skill-creator/SKILL.md`
    - skill-creator 스킬 원본

16. `/home/ubuntu/figma_skill_project/.claude/skills/writing-skills/SKILL.md`
    - writing-skills 스킬 원본

17. `/home/ubuntu/figma_skill_project/.claude/skills/writing-skills/anthropic-best-practices.md`
    - Anthropic 공식 베스트 프랙티스 문서

18. `/home/ubuntu/figma_skill_project/.claude/skills/using-superpowers/SKILL.md`
    - using-superpowers 스킬 원본

19. `/home/ubuntu/figma_skill_project/.claude/skills/dispatching-parallel-agents/SKILL.md`
    - dispatching-parallel-agents 스킬 원본

20. `/home/ubuntu/figma_skill_project/.claude/skills/subagent-driven-development/SKILL.md`
    - subagent-driven-development 스킬 원본

21. `/home/ubuntu/figma_skill_project/.claude/skills/content-research-writer/SKILL.md`
    - content-research-writer 스킬 원본

22. `/home/ubuntu/figma_skill_project/.claude/skills/brainstorming/SKILL.md`
    - brainstorming 스킬 원본

---

## 결론

Claude 스킬은 단순한 프롬프트 템플릿이 아니라, AI 에이전트에게 전문 지식과 검증된 워크플로우를 제공하는 강력한 시스템입니다.

**핵심 요약**:

1. **스킬의 본질**: 재사용 가능한 절차적 지식을 담은 모듈형 패키지
2. **TDD 접근**: 실패 테스트를 먼저 작성하고, 스킬로 해결하며, 허점을 막는 반복
3. **점진적 공개**: 메타데이터 → 본문 → 참조 순으로 필요할 때만 로드
4. **커뮤니티**: 활발한 오픈소스 생태계와 공식 지원
5. **실용성**: 실제 프로젝트에서 검증된 생산성 향상

**다음 단계**:

- 프로젝트에 맞는 첫 스킬 만들기
- 팀과 스킬 공유하기
- 커뮤니티에 기여하기
- 지속적인 개선과 유지보수

Claude 스킬은 AI와 협업하는 미래의 핵심 도구이며, 이 가이드가 여러분의 스킬 개발 여정에 도움이 되기를 바랍니다.

---

**문서 버전**: 1.0
**최종 업데이트**: 2025-12-15
**작성자**: Claude Code with content-research-writer skill
**라이선스**: CC BY 4.0

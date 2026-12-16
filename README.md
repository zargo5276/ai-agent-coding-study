# 코딩 기반 AI 에이전트 개발 — 학습 노트

AI 코딩 에이전트(Claude Code)에게 일을 시켜 가며 만든 실습 결과물 모음입니다.
코드는 대부분 에이전트가 작성했으므로, 이 저장소의 목적은 **"만들었다"가 아니라 "읽고 이해한다"** 입니다.
아래 순서대로 코드를 읽고, 각 단계 끝의 질문에 스스로 답해 보세요.

## 한눈에 보기

| 폴더 | 무엇을 만들었나 | 난이도 | 배우는 것 |
|---|---|---|---|
| [`python/`](python) | 나이·학점 계산기, 자료형·함수·모듈·파일 입출력 실습 5종 | ★☆☆ | 파이썬 기초 문법, 자료형, 함수, 모듈, 파일 입출력, 입력 검증 |
| [`web/`](web) | 한국 뉴스 모아보기 웹사이트 | ★★☆ | 웹 서버, DB, RSS 수집, 테스트 |
| [`hwp/`](hwp) | 한글(HWP) 신청서 자동 작성 | ★★★ | 에이전트 스킬, 문서 구조 분석, 자동화 |

권장 학습 순서: `python` → `web` → `hwp`

---

## 1단계. `python/` — 파이썬 기초

### 실행

```sh
cd python
python age_calc.py           # 나이 계산기
python grade_calc.py         # 학점 계산기 (과목명에 q를 입력하면 결과 출력)
python 01_자료형.py            # 리스트·튜플·셋·딕셔너리
python 02_함수.py              # 함수
python 03_기본_모듈.py         # 기본 제공 모듈 (math, random, datetime)
python 04_모듈_사용하기.py      # 직접 만든 계산_모듈 사용
python 05_파일_입출력.py        # 파일 읽기·쓰기 (실행하면 files_demo 폴더 생성)
```

### 실습 프로그램 (기초 개념)

| 파일 | 주제 | 핵심 내용 |
|---|---|---|
| `01_자료형.py` | 리스트, 튜플, 셋, 딕셔너리 | 변경 가능 여부, 인덱스·슬라이싱, 중복 제거, 키로 값 찾기 |
| `02_함수.py` | 함수 | 매개변수·반환값, 기본값, `*args`/`**kwargs`, 변수 범위, 재귀, 람다 |
| `03_기본_모듈.py` | 기본 제공 모듈 | `import` 3가지 방법, `math`·`random`·`datetime`, `dir()`로 내용 확인 |
| `계산_모듈.py` + `04_모듈_사용하기.py` | 모듈 만들기·쓰기 | 함수를 모아 둔 파일을 `import`해서 사용, `__name__` 검사 |
| `05_파일_입출력.py` | 파일 입출력 | `with open`, `r`/`w`/`a`/`rb`/`wb` 모드, CSV, JSON, 오류 처리 |

- 권장 읽는 순서: `01` → `02` → `03` → `계산_모듈.py` → `04` → `05`
- `04_모듈_사용하기.py`는 `계산_모듈.py`와 **같은 폴더**에 있어야 `import`할 수 있습니다.

### 파일별 설명

**`age_calc.py`** — 생년월일을 받아 만 나이, 세는 나이, 살아온 일수를 출력합니다.

| 함수 | 하는 일 | 눈여겨볼 점 |
|---|---|---|
| `parse_birth_date` | 문자열 → `date` | `.`과 `/`를 `-`로 바꿔 여러 입력 형식을 한 번에 처리 |
| `international_age` | 만 나이 | `(월, 일)` 튜플끼리 비교해서 생일이 지났는지 판단 |
| `korean_age` | 세는 나이 | `올해 - 태어난 해 + 1` |
| `days_lived` | 살아온 일수 | `date`끼리 빼면 `timedelta`가 나온다 |
| `main` | 입력/출력 반복 | `try/except ValueError`로 잘못된 입력을 다시 받는다 |

**`grade_calc.py`** — 과목별 학점과 성적을 받아 평균 평점(4.5 만점)을 계산합니다.

- `GRADE_POINTS` 딕셔너리: 성적 문자(`"A+"`) → 점수(`4.5`) 대응표
- `calculate_gpa`: **가중 평균** = `Σ(점수 × 학점) ÷ Σ(학점)`
- `list[tuple[str, float, str]]` 같은 **타입 힌트**로 데이터 모양을 표시

### 핵심 개념

- **계산과 입출력의 분리**: 계산 함수(`international_age` 등)는 `input`/`print`를 쓰지 않습니다. 그래서 테스트하기 쉽고 다른 곳에서 재사용할 수 있습니다.
- **`if __name__ == "__main__":`**: 파일을 직접 실행할 때만 `main()`이 돌고, `import`할 때는 돌지 않습니다.
- **입력 검증**: 사용자 입력은 항상 틀릴 수 있다고 가정하고 `try/except`와 조건문으로 걸러냅니다.

### 스스로 확인하기

1. `(today.month, today.day) < (birth.month, birth.day)`는 왜 생일이 안 지났다는 뜻일까?
2. `calculate_gpa`에서 `total_credits == 0`을 먼저 검사하지 않으면 무슨 일이 생길까?
3. 계산 함수가 `today`를 인자로 받는 이유는? (`date.today()`를 함수 안에서 부르면 뭐가 불편할까?)

### 연습 과제

- [ ] `grade_calc.py`에 P/F 과목(평점 계산에서 제외)을 추가하기
- [ ] `python/test/` 폴더에 `international_age` 테스트 작성하기 (생일 전날 / 당일 / 다음날)
- [ ] `age_calc.py`에 "다음 생일까지 남은 일수" 추가하기

---

## 2단계. `web/` — 한국 뉴스 모아보기

언론사 RSS에서 기사 제목·요약·링크를 모아 카테고리(정치/경제/사회/문화)별로 보여 주고, 검색할 수 있는 웹사이트입니다.
처음 요구사항은 [`web/prd.md`](web/prd.md) 다섯 줄이 전부였습니다. **요구사항 → 완성된 코드**가 어떻게 이어지는지 비교해 보세요.

### 실행

[uv](https://docs.astral.sh/uv/)가 필요합니다.

```sh
cd web
uv sync                 # 의존성 설치 (.venv 생성)
uv run korea-news       # 개발 서버 → http://127.0.0.1:8000
uv run collect          # 기사 한 번만 수집
uv run pytest           # 테스트
```

> `uv run pytest`가 `trampoline failed` 오류를 내면 폴더를 옮겨서 `.venv` 경로가 깨진 것입니다.
> `.venv` 폴더를 지우고 `uv sync`를 다시 하거나, `uv run python -m pytest`로 실행하세요.

### 기술 스택

| 역할 | 도구 | 한 줄 설명 |
|---|---|---|
| 웹 서버 | FastAPI + Uvicorn | URL 요청을 받아 파이썬 함수를 실행 |
| 화면 | Jinja2 | HTML 템플릿에 데이터를 끼워 넣음 (서버 렌더링) |
| DB | SQLAlchemy 2 + SQLite | 파이썬 클래스로 테이블을 다룸 (ORM) |
| 수집 | httpx + feedparser | RSS를 내려받아 파싱 |
| 주기 실행 | APScheduler | 15분마다 수집 |
| 품질 | pytest, ruff | 테스트, 린트/포맷 |

### 데이터가 흐르는 길

```
[언론사 RSS] --httpx--> collector.py --parse_feed--> Article 객체
                                        |
                                    save_new (URL로 중복 제거)
                                        v
                                   SQLite (data/news.db)
                                        ^
[브라우저] --GET /search?q=...--> main.py --SELECT--> templates/list.html --> HTML
```

### 코드 읽는 순서

모두 `web/src/korea_news/` 안에 있습니다.

1. **`config.py`** — 카테고리와 RSS 주소 목록. 설정이 한 곳에 모여 있어 언론사를 추가할 때 이 파일만 고치면 됩니다.
2. **`db.py`** — `Article` 모델(테이블 한 개). `url`에 `unique=True`가 걸려 있는 이유를 생각해 보세요.
3. **`collector.py`** — 수집기.
   - `clean_text`: HTML 태그 제거, 공백 정리, 길이 제한
   - `parse_feed`: RSS 항목 → `Article`
   - `save_new`: 이미 저장된 URL은 건너뜀
   - `collect_all`: 한 피드가 실패해도 `try/except`로 넘어가고 나머지를 계속 수집
4. **`main.py`** — 웹 서버.
   - `lifespan`: 서버가 켜질 때 테이블 생성 + 스케줄러 시작
   - `/`, `/category/{slug}`, `/search` 세 라우트가 모두 `render_list` 하나를 재사용
   - `paginate`: `offset`/`limit`로 페이지 나누기
5. **`templates/`** — `base.html`(공통 틀)을 `list.html`이 `extends`로 물려받음
6. **`tests/`** — `conftest.py`가 메모리 DB를 만들어 주므로 테스트가 실제 DB와 네트워크를 건드리지 않습니다.

설계 의도와 주의점은 [`web/CLAUDE.md`](web/CLAUDE.md)에 정리되어 있습니다. 이 파일은 에이전트가 다음 작업 때 읽는 "프로젝트 안내서"이기도 합니다.

### 핵심 개념

- **ORM**: SQL을 직접 쓰는 대신 `select(Article).where(...)`처럼 파이썬으로 질의합니다.
- **의존성 주입**: `session: DbSession`이라고 쓰면 FastAPI가 요청마다 DB 세션을 만들어 넣어 줍니다. 테스트에서는 이걸 가짜 DB로 바꿔 끼웁니다(`dependency_overrides`).
- **시간은 UTC로 저장, 보여 줄 때만 KST로 변환**: `kst` 필터 참고.
- **한국어 검색에 `LIKE '%단어%'`를 쓰는 이유**: "대통령이"처럼 조사가 붙기 때문에 단어 단위 검색은 놓치는 게 많습니다.
- **저작권**: 기사 본문은 저장하지 않고 제목·요약·링크만 저장합니다.

### 스스로 확인하기

1. 같은 기사가 두 피드에 모두 나오면 DB에는 몇 건 저장될까? 어느 코드가 그걸 보장할까?
2. 검색어를 `"국회 예산"`처럼 두 단어로 넣으면 AND일까 OR일까? `main.py`의 `for term in q.split()`을 보고 답해 보세요.
3. 웹 서버 프로세스를 4개 띄우면 수집은 몇 번 일어날까? 어떻게 막을 수 있을까?
4. `conftest.py`는 왜 `import` **전에** 환경 변수를 설정할까?

### 연습 과제

- [ ] `config.py`에 새 카테고리(예: IT/과학)와 피드 추가하기
- [ ] 언론사별로 걸러 보는 `/source/{name}` 라우트 만들기
- [ ] 30일 지난 기사를 지우는 함수와 그 테스트 작성하기
- [ ] 검색어를 결과 화면에서 강조 표시하기

---

## 3단계. `hwp/` — 한글 문서 자동 작성

한국전력 「전기사용계약 변경신청서」 빈 양식(`.hwp`)을 에이전트가 분석해서, 정해진 칸에 내용을 채우고 서명란에 도장 이미지를 넣는 실습입니다.

### 이 단계의 주제: 에이전트 스킬

`hwp/.claude/skills/`에는 에이전트에게 **새 능력을 알려 주는 설명서(스킬)** 가 들어 있습니다.

| 스킬 | 용도 |
|---|---|
| `hwp` | HWP 읽기, Markdown/JSON 변환 |
| `rhwp-edit` | HWP 편집 (글자 넣기/지우기, 표 셀 채우기) |
| `rhwp-advanced` | 레이아웃 디버깅, 문서 구조 덤프, SVG 내보내기 |

각 스킬의 `SKILL.md` 맨 위 `description`을 보고 에이전트가 "지금 이 스킬을 쓸 때인지" 판단합니다. 스킬은 [k-skill](https://github.com/NomaDamas/k-skill)에서 가져온 것입니다.

### 작업 흐름 (`hwp/work/`)

```
form.hwp (빈 양식)
   │ 1. dump.js / dump2.js   문서 구조 덤프 → dump.txt (몇 번째 문단, 몇 번째 셀인지)
   │ 2. 채울 값 정리          "어느 셀에 무슨 글자" 목록(JSON)
   │ 3. fill.js              셀에 글자 삽입 + 서명란에 도장 이미지 배치
   │ 4. 페이지를 SVG/PNG로    눈으로 결과 확인
   ▼
작성 완료된 .hwp / .pdf
```

- `shim.js`: 글자 폭을 재는 함수. 한글 글꼴 이름(`맑은 고딕`)을 시스템 글꼴 이름(`Malgun Gothic`)으로 바꿔 줍니다. 폭 계산이 틀리면 줄바꿈 위치가 달라집니다.
- `recompose.ps1`, `stamp.ps1`: 한컴오피스를 COM 자동화로 조종해 문서를 다시 조판하고 도장을 넣는 PowerShell 스크립트(한컴오피스 설치 필요).
- `form.md`: 양식을 Markdown으로 변환한 것. 사람이 구조를 읽기 쉽습니다.

### 핵심 개념

- **문서는 좌표가 아니라 구조다**: 셀 하나는 `문단 번호 → 표 → 셀 → 셀 안 문단`의 경로(`path`)로 가리킵니다. `fill.js`의 `P(c, k, q)`가 그 경로 한 단계입니다.
- **서식 유지하며 글자 바꾸기**: `setText`는 바뀐 부분만 찾아서, 새 글자를 먼저 넣고 옛 글자를 지웁니다. 새 글자가 원래 글자의 글꼴과 크기를 물려받게 하려는 것입니다.
- **넘침 처리**: `fit`은 글자가 다음 줄로 넘어가면 연속된 공백을 하나씩 줄입니다.
- **결과를 눈으로 검증**: 페이지를 이미지로 뽑아 원본과 비교합니다. 에이전트 작업에서 "확인 단계"가 왜 필요한지 보여 주는 부분입니다.

### 이 저장소에 없는 파일

작성에 쓴 값(이름, 주민등록번호, 계좌번호 등)과 도장 이미지, 작성 완료본은 **개인정보이므로 올리지 않았습니다**(`.gitignore` 참고).
그래서 `fill.js`를 그대로 실행하려면 `hwp/work/data.json`과 `hwp/도장/이름_도장.png`를 직접 만들어야 합니다. `data.json`의 모양은 다음과 같습니다.

```json
{
  "cells": [{ "p": 4, "path": [[0, 5, 0]], "text": "홍길동" }],
  "signs": [{ "p": 12, "path": [[0, 0, 5]], "name": "홍길동" }]
}
```

실행:

```sh
cd hwp/work
npm install
node dump.js form.hwp                      # 구조 확인
node fill.js form.hwp out.hwp              # 글자만 채우기
RHWP_STAMPS=1 node fill.js form.hwp out.hwp   # 도장까지 (PowerShell: $env:RHWP_STAMPS=1)
```

### 스스로 확인하기

1. `dump.txt`에서 "성 명*" 옆 빈 칸은 몇 번 문단(`P`)의 몇 번 셀일까?
2. 도장을 글자 수정이 **다 끝난 뒤에** 넣는 이유는?
3. 공개 저장소에 주민등록번호가 든 파일을 한 번 올리면, 나중에 지워도 왜 안전하지 않을까?

---

## 덤. 이 저장소로 복습하는 Git

```
내 폴더 ──git add──▶ 스테이징 ──git commit──▶ 로컬 레포 ──git push──▶ 원격 레포(GitHub)
```

| 하고 싶은 것 | 명령 |
|---|---|
| 무엇이 바뀌었나 보기 | `git status`, `git diff` |
| 변경을 기록하기 | `git add 파일` → `git commit -m "설명"` |
| GitHub에 올리기 | `git push` |
| GitHub에서 받아오기 | `git pull` |
| 기록 보기 | `git log --oneline` |

- **`.gitignore`**: 올리지 않을 파일 목록입니다. 이 저장소에서는 ① 다시 설치하면 되는 것(`.venv`, `node_modules`) ② 실행하면 생기는 것(`web/data`) ③ 개인정보를 제외했습니다.
- 연습 과제를 하나 끝낼 때마다 커밋해 보세요. 커밋 메시지에 "무엇을, 왜"를 적는 연습이 됩니다.

## 학습 체크리스트

- [ ] `python/` 파일 7개를 실행하고 주석을 읽었다 (계산기 2개 + 실습 5종)
- [ ] `python/` 계산기 두 개의 "스스로 확인하기" 질문에 답했다
- [ ] `web/`을 실행해 브라우저에서 검색해 봤다
- [ ] `web/` 테스트를 돌리고, 테스트 하나를 일부러 깨뜨려 봤다
- [ ] `web/` 데이터 흐름 그림을 안 보고 다시 그릴 수 있다
- [ ] `hwp/` 스킬 `SKILL.md` 하나를 끝까지 읽었다
- [ ] 연습 과제를 하나 이상 풀고 커밋·푸시했다

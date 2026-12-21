# AGENTS.md — 8팀 AI 바이브 코딩 공통 규칙

이 저장소에서 작업하는 모든 AI 에이전트와 팀원은 아래 규칙을 반드시 지킵니다.

## 1. 브랜치 & 이슈 규칙
- 기본 브랜치 구조: `main`(배포/발표용), `dev`(팀 통합 테스트용).
- **`main`과 `dev`에 절대 직접 commit/push 하지 않습니다.**
- 작업 시작 전 반드시 GitHub **이슈 번호(`#번호`)**와 **작업 브랜치**를 확인합니다.
- 브랜치 이름: `<type>/<이슈번호>-<영문키워드>` (예: `feat/3-churn-dashboard`, `data/4-eda`)
  - 허용 태그/타입: `feat`, `fix`, `data`, `docs`, `refactor`, `chore`

## 2. 수정 범위 제한
- 사용자가 요청한 **특정 파일/폴더만 수정**합니다.
- 초기 탐색·EDA는 본인 폴더(`experiments/01_sangjin` ~ `06_seulgi`) 안에서 진행합니다.
- 공통 함수/UI는 `common/`에 두되, 수정 전 팀원과 이슈로 공유합니다.

## 3. 보안 규칙
- API 키, 비밀번호, 토큰은 코드에 직접 쓰지 않고 `.env` 또는 `.streamlit/secrets.toml`에 저장합니다.
- `.env`, `secrets.toml`, `data/raw/` 원본 데이터는 절대 Git에 올리지 않습니다.

## 4. Commit / Push / PR / 이슈 발행 전 필수 확인
- **이슈 생성, `git commit`, `git push`, PR 생성 등 외부/원격에 반영되는 작업은 실행하기 전에 반드시 멈추고 사용자에게 확인을 받습니다.**
- 확인 요청 시 아래 3가지를 보여줍니다:
  1. 변경된 파일 목록 (`git status` / `git diff --stat`)
  2. 변경 내용 **3줄 요약**
  3. 실행할 정확한 명령어 (예: 커밋 메시지 `<type>: 요약 (closes #<번호>)`)

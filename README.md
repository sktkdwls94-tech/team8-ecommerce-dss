# 📊 8팀 팀프로젝트 가이드 (이커머스·플랫폼·서비스)

GitHub과 코딩이 처음인 분도 바로 따라 할 수 있도록 쉽게 정리한 안내서입니다.

이 프로젝트는 6명이 함께 데이터를 분석하고, 고객 행동·이탈 예측·상품 추천 등을 보여주는 웹 화면(Streamlit)을 만드는 작업입니다.

---

## 📖 1. 용어 쉽게 이해하기

| 용어 | 쉬운 뜻 |
| :--- | :--- |
| **저장소 (Repository)** | 6명이 같이 쓰는 온라인 공유 폴더 |
| **이슈 (Issue)** | "이 작업 하겠습니다" 하고 미리 등록하는 할 일 메모 (번호 `#1`, `#2`가 자동으로 붙음) |
| **브랜치 (Branch)** | 원본을 망가뜨리지 않기 위해 따로 만들어 쓰는 작업용 복사본 |
| **커밋 (Commit)** | 작업 내용을 내 컴퓨터에 중간 저장하는 것 |
| **푸시 (Push)** | 내 컴퓨터의 저장 내용을 GitHub에 올리는 것 |
| **PR (Pull Request)** | 작업이 끝난 뒤 "팀 코드에 합쳐주세요" 하고 요청하는 것 |
| **머지 (Merge)** | 확인을 마친 작업본을 팀 코드에 실제로 합치는 것 |

---

## 📁 2. 폴더 및 파일 구조

GitHub 화면에 보이는 모든 폴더와 파일의 역할입니다.  
처음에는 본인 폴더(`experiments/본인폴더`) 안에서만 작업하면 서로 파일이 겹치지 않습니다.

| 폴더 / 파일 | 쉬운 설명 | 실무 용도 / 비고 |
| :--- | :--- | :--- |
| `.github/` | 이슈·PR 작성 시 자동으로 뜨는 양식 모음 | `ISSUE_TEMPLATE/`(이슈 양식), `pull_request_template.md`(PR 양식) |
| `.streamlit/` | 웹 화면 공통 디자인·설정 폴더 | `config.toml`(색상·테마 설정). `secrets.toml`은 자동 차단됨 |
| `app_pages/` | 완성되어 메뉴에 연결되는 웹 화면 파일들 | `home.py`(첫 화면) 등 통합 단계에서 추가 |
| `common/` | 6명이 같이 쓰는 공통 코드 모음 | `components/`(공통 UI), `services/`(데이터·모델), `utils/`(보조 함수) |
| `data/sample/` | 테스트용 작은 샘플 데이터 폴더 | GitHub에 올라감 (원본 폴더 `data/raw/`는 자동 차단됨) |
| `experiments/` | 팀원 6명 개인 실험·분석 폴더 | 아래 개인 폴더 표 참고 (초기 충돌 방지) |
| `.env.example` | 환경변수 이름만 적어둔 예시 파일 | 복사해서 `.env`를 만들고 실제 키는 `.env`에만 입력 |
| `.gitignore` | GitHub에 올리지 않을 파일 목록 | `.env`, 원본 CSV/Excel, `.venv`, 캐시 파일 자동 차단 |
| `AGENTS.md` | AI 도구용 팀 공통 작업 규칙서 | 이슈/브랜치 확인, 푸시 전 승인 등 AI 행동 기준 |
| `README.md` | 지금 보고 있는 프로젝트 안내서 | GitHub 첫 화면에 표시되는 설명 문서 |
| `app.py` | Streamlit 실행 시작 파일 | `st.navigation`으로 왼쪽 메뉴와 화면을 연결 |
| `requirements.txt` | 필요한 파이썬 라이브러리 목록 | `pip install -r requirements.txt`로 6명 환경 통일 |

### 개인 실험 폴더 (`experiments/`)

| 폴더 | 담당 |
| :--- | :--- |
| `experiments/01_sangjin` | 나상진 |
| `experiments/02_wonjun` | 조원준 |
| `experiments/03_yumin` | 이유민 |
| `experiments/04_yoonjung` | 최윤정 |
| `experiments/05_jisu` | 이지수 |
| `experiments/06_seulgi` | 이슬기 |

---

## 🌿 3. 브랜치 구조

- **`main` (배포·발표용)**: 최종 완성본을 두는 곳입니다. 직접 올릴 수 없습니다.
- **`dev` (개발 통합용)**: 6명이 만든 작업을 모아서 테스트하는 곳입니다. 여기도 직접 올리지 않고 PR로 합칩니다.

두 브랜치 모두 GitHub 보호 규칙이 켜져 있어서, 실수로 직접 `push`해도 자동으로 막힙니다.

---

## ⚙️ 4. 최초 1회 설정 (내 컴퓨터)

터미널(PowerShell)에 한 줄씩 복사해서 실행합니다.

### ① 저장소 내려받기 및 VS Code로 열기
```powershell
git clone https://github.com/sktkdwls94-tech/team8-ecommerce-dss.git
cd team8-ecommerce-dss
code .
```
GitHub의 팀 폴더를 내 컴퓨터로 복사한 뒤, `code .`으로 **VS Code 왼쪽 파일 목록에 바로 엽니다.**  
*(만약 `code .`이 안 되면 VS Code 왼쪽 위 `File` → `Open Folder...`에서 터미널에 `pwd`로 확인한 `team8-ecommerce-dss` 폴더를 직접 선택하세요.)*

### ② 가상환경 만들기 및 켜기
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
다른 프로젝트와 프로그램 버전이 섞이지 않게 전용 공간을 만듭니다. 터미널 앞에 `(.venv)`가 보이면 정상입니다.

### ③ 필요한 라이브러리 설치
```powershell
pip install -r requirements.txt
```
Streamlit, pandas, numpy 등 프로젝트에 필요한 도구를 한 번에 설치합니다.

### ④ 환경변수 파일 복사
```powershell
Copy-Item .env.example .env
```
나중에 API 키나 비밀번호가 필요하면 `.env` 파일에만 적습니다. 이 파일은 GitHub에 올라가지 않습니다.

### ⑤ 실행 확인
```powershell
streamlit run app.py
```
브라우저에 8팀 기본 화면이 열리면 준비가 끝납니다. 종료는 터미널에서 `Ctrl + C`입니다.

---

## 🔄 5. 평소 작업 순서 (이슈 기반 협업)

1. **이슈 등록**  
   GitHub 상단 **`Issues`** → **`New issue`** 클릭 후 작업 내용을 적습니다.  
   제목 앞에는 아래 태그 중 하나를 붙입니다.
   - `[FEAT]` 새 기능 추가
   - `[FIX]` 오류 수정
   - `[DATA]` 데이터 확인·전처리
   - `[DOCS]` 문서·공부 내용 정리
   - `[REFACTOR]` 코드 구조 정리
   - `[CHORE]` 설정·환경 변경  
   등록 후 제목 옆에 붙는 번호(예: `#3`)를 확인합니다.

2. **최신 `dev` 받기 및 작업 브랜치 만들기**
   ```powershell
   git checkout dev
   git pull origin dev
   git checkout -b data/3-first-eda
   ```
   `dev`에서 최신 코드를 받은 뒤, `#3`번 작업용 복사본을 만듭니다.  
   이름 형식은 `<태그>/<번호>-<영문키워드>`입니다.

3. **작업 및 실행 확인**  
   `experiments/본인폴더/` 안에서 작업하고, 직접 실행해서 오류가 없는지 확인합니다.

4. **중간 저장(커밋)**
   ```powershell
   git add .
   git commit -m "data: 첫 데이터 확인 (closes #3)"
   ```
   메시지 끝에 `(closes #3)`을 적으면 나중에 PR을 합칠 때 `#3`번 이슈가 자동으로 닫힙니다.

5. **GitHub에 올리기(푸시)**  
   올리기 전에 어떤 파일이 바뀌었는지, 비밀번호나 원본 데이터가 섞이지 않았는지 확인합니다.
   ```powershell
   git push origin data/3-first-eda
   ```

6. **PR 생성 및 합치기**  
   GitHub에 뜨는 **`Compare & pull request`** 버튼을 누릅니다.
   - 왼쪽 **`base`**가 **`dev`**인지 확인합니다. (`main`이 아닙니다.)
   - 오른쪽 **`compare`**가 방금 올린 본인 브랜치인지 확인합니다.
   - **`Create pull request`** 클릭 → 확인 후 **`Merge`**하면 `dev`에 반영됩니다.

---

## ⚠️ 6. 꼭 지킬 사항

1. API 키·비밀번호는 코드에 직접 쓰지 않고 `.env` 파일에만 적습니다.
2. 원본 CSV·Excel 파일(`data/raw/`)은 GitHub에 올리지 않습니다. (`.gitignore`가 자동 차단)
3. `main`과 `dev`에는 직접 `push`하지 않고, 항상 작업 브랜치 → PR 순서로 합칩니다.
4. **바이브 코딩(AI 도구) 사용 시 `AGENTS.md` 규칙을 반드시 따르게 합니다.** (아래 7번 참고)

---

## 🤖 7. 바이브 코딩 필수 규칙 (`AGENTS.md`)

우리 팀은 모두 AI 도구(바이브 코딩)로 작업하므로, **작업을 시작할 때마다 아래 문장을 반드시 먼저 지시합니다.**

> **"이 저장소의 `AGENTS.md` 규칙을 반드시 읽고 그대로 따라서 작업해줘."**

이 규칙을 따르면 AI가 다음 4가지를 자동으로 지킵니다.
- 작업 전 **이슈 번호(`#번호`)와 작업 브랜치** 확인 (`main`·`dev` 직접 push 금지)
- 요청받은 **지정 파일·폴더만 수정** (남의 폴더 수정 방지)
- API 키·원본 데이터(`.env`, `data/raw/`) **업로드 차단**
- `commit` / `push` / `PR` / 이슈 생성 **전에 반드시 3줄 요약과 변경 파일을 보여주고 승인 요청**

---

## 💡 8. 참고

- 오류가 나면 화면을 캡처해서 단톡방이나 GitHub 이슈에 올려 주세요.

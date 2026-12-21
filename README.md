# 8팀. 이커머스·플랫폼·서비스 의사결정 지원 시스템 (Streamlit)

아직 상세 주제를 기획 중인 초기 단계 저장소입니다.  
공통 방향: 고객 행동 분석, 고객 이탈 예측, 상품 추천, 서비스 사용성 분석, 고객 타겟팅 및 비즈니스 의사결정 지원 시스템 개발.

## 1. 팀원 및 개인 실험 폴더

| 이름 | 실험 폴더 | 희망 도메인 |
| :--- | :--- | :--- |
| 나상진 | `experiments/01_sangjin` | 플랫폼, IT·서비스, 핀테크 |
| 조원준 | `experiments/02_wonjun` | 사용성 |
| 이유민 | `experiments/03_yumin` | 유통, 플랫폼, 커머스 (제조도 가능) |
| 최윤정 | `experiments/04_yoonjung` | 이커머스, 마케팅, MD |
| 이지수 | `experiments/05_jisu` | 이커머스, 유통, 마케팅 |
| 이슬기 | `experiments/06_seulgi` | 유통, 금융 |

## 2. 폴더 구조

- `app.py` : Streamlit 메인 실행 파일 (`st.navigation` 라우터)
- `app_pages/` : 확정된 서비스 화면
- `common/` : 6명 공통 패키지 (`components/`, `services/`, `utils/`)
- `experiments/` : 팀원별 개인 실험·EDA 폴더 (초기 충돌 방지)
- `data/raw/` : 원본 데이터 (`.gitignore`로 GitHub 업로드 차단됨)
- `data/sample/` : 테스트용 작은 샘플 데이터
- `.github/` : 이슈 / PR 템플릿
- `AGENTS.md` : 팀 공통 AI 바이브 코딩 규칙서

## 3. 처음 시작할 때 (팀원 6명 각자 1회)

```powershell
# 1) 저장소 내려받기
git clone https://github.com/sktkdwls94-tech/team8-ecommerce-dss.git
cd team8-ecommerce-dss

# 2) 가상환경 생성 및 활성화 (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3) 라이브러리 설치
pip install -r requirements.txt

# 4) 환경변수 파일 복사 (비밀키는 .env에만 작성!)
Copy-Item .env.example .env

# 5) Streamlit 실행 확인
streamlit run app.py
```

## 4. 매일 반복하는 작업 순서 (이슈 기반 협업)

1. **이슈 발행** : GitHub `Issues`에서 작업 이슈 생성 (`[FEAT]`, `[FIX]`, `[DATA]`, `[DOCS]`, `[REFACTOR]`, `[CHORE]`) → 자동 번호 `#번호` 확인
2. **최신 `dev` 받기 & 작업 브랜치 생성**
   ```powershell
   git checkout dev
   git pull origin dev
   git checkout -b data/4-sample-eda
   ```
3. **작업 및 실행 확인** : 본인 폴더(`experiments/XX_name`) 또는 이슈에 적힌 파일만 수정하고 직접 실행
4. **커밋 & 푸시 (푸시 전 반드시 변경 내용·3줄 요약 확인!)**
   ```powershell
   git add .
   git commit -m "data: 샘플 EDA 추가 (closes #4)"
   git push origin data/4-sample-eda
   ```
5. **Pull Request(PR)** : GitHub에서 `base: dev` ← `compare: 작업 브랜치`로 PR 생성 후 팀원 확인 뒤 Merge
6. **배포/발표 시** : `dev` 통합 테스트 완료 후 `dev` → `main`으로 PR & Merge

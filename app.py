import streamlit as st

st.set_page_config(
    page_title="8팀 | 이커머스 의사결정 지원 시스템",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

home_page = st.Page("app_pages/home.py", title="홈 (개요)", icon="🏠", default=True)

pg = st.navigation(
    {
        "메인": [home_page],
        # 기능이 확정되면 아래처럼 팀원/기능별 페이지를 추가하세요.
        # "분석": [st.Page("app_pages/churn.py", title="이탈 예측", icon="📉")],
    }
)

pg.run()

import streamlit as st

st.set_page_config(
    page_title="8팀 | 이커머스 의사결정 지원 시스템",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

home_page = st.Page("app_pages/home.py", title="홈 (개요)", icon="🏠", default=True)
board_page = st.Page("app_pages/board.py", title="게시글 조회", icon="📝")

pg = st.navigation(
    {
        "메인": [home_page, board_page],
    }
)

pg.run()

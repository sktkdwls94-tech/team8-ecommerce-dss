import pandas as pd
import streamlit as st

posts = [
    {
        "번호": 8,
        "카테고리": "공지",
        "제목": "서비스 이용 안내",
        "작성자": "운영팀",
        "작성일": "2026-12-21",
        "조회수": 128,
        "내용": "게시판 서비스 이용 안내입니다. 게시글 조회 화면은 현재 예시 데이터를 표시합니다.",
    },
    {
        "번호": 7,
        "카테고리": "분석",
        "제목": "이번 주 인기 상품 분석",
        "작성자": "이지수",
        "작성일": "2026-12-20",
        "조회수": 84,
        "내용": "이번 주에는 생활용품과 시즌 상품의 조회가 많았습니다. 실제 분석 데이터 연동 전까지는 예시 내용입니다.",
    },
    {
        "번호": 6,
        "카테고리": "자유",
        "제목": "팀 프로젝트 진행 상황 공유",
        "작성자": "나상진",
        "작성일": "2026-12-19",
        "조회수": 63,
        "내용": "각 기능 페이지의 기본 화면을 구성하고 있습니다. 의견이 있으면 댓글로 공유해 주세요.",
    },
    {
        "번호": 5,
        "카테고리": "분석",
        "제목": "고객 행동 지표 초안",
        "작성자": "이유민",
        "작성일": "2026-12-18",
        "조회수": 57,
        "내용": "상품 조회, 장바구니 담기, 구매 전환을 주요 고객 행동 지표 후보로 정리했습니다.",
    },
    {
        "번호": 4,
        "카테고리": "질문",
        "제목": "게시글 카테고리 제안",
        "작성자": "조원준",
        "작성일": "2026-12-17",
        "조회수": 41,
        "내용": "공지, 분석, 질문, 자유 카테고리를 우선 적용하고 필요에 따라 조정하면 좋겠습니다.",
    },
    {
        "번호": 3,
        "카테고리": "분석",
        "제목": "이탈 예측에 필요한 데이터",
        "작성자": "최윤정",
        "작성일": "2026-12-16",
        "조회수": 96,
        "내용": "최근 구매일, 구매 빈도, 고객 문의 이력 등을 이탈 예측 후보 변수로 검토하고 있습니다.",
    },
    {
        "번호": 2,
        "카테고리": "자유",
        "제목": "화면 구성 의견을 남겨주세요",
        "작성자": "이슬기",
        "작성일": "2026-12-15",
        "조회수": 35,
        "내용": "현재 화면 구성에 대한 의견이나 추가로 필요한 기능을 자유롭게 남겨주세요.",
    },
    {
        "번호": 1,
        "카테고리": "공지",
        "제목": "게시판을 시작합니다",
        "작성자": "운영팀",
        "작성일": "2026-12-14",
        "조회수": 152,
        "내용": "팀 공지와 프로젝트 분석 내용을 공유하기 위한 게시판입니다.",
    },
]

posts_df = pd.DataFrame(posts)

st.title("게시글 조회")
st.caption("팀 공지와 분석 내용을 확인할 수 있습니다. 현재는 화면 확인을 위한 예시 데이터입니다.")

total_posts, category_count = st.columns(2)
total_posts.metric("전체 게시글", f"{len(posts_df)}건")
category_count.metric("카테고리", f"{posts_df['카테고리'].nunique()}개")

search_col, category_col = st.columns([2, 1])
keyword = search_col.text_input("게시글 검색", placeholder="제목 또는 작성자를 입력하세요")
categories = ["전체"] + sorted(posts_df["카테고리"].unique().tolist())
selected_category = category_col.selectbox("카테고리", categories)

filtered_posts = posts_df
if keyword:
    matches_keyword = (
        filtered_posts["제목"].str.contains(keyword, case=False, na=False, regex=False)
        | filtered_posts["작성자"].str.contains(keyword, case=False, na=False, regex=False)
    )
    filtered_posts = filtered_posts[matches_keyword]
if selected_category != "전체":
    filtered_posts = filtered_posts[filtered_posts["카테고리"] == selected_category]

st.caption(f"검색 결과 {len(filtered_posts)}건")
if filtered_posts.empty:
    st.info("조건에 맞는 게시글이 없습니다.")
else:
    st.dataframe(
        filtered_posts[["번호", "카테고리", "제목", "작성자", "작성일", "조회수"]],
        hide_index=True,
        use_container_width=True,
        column_config={
            "번호": st.column_config.NumberColumn("번호", width="small"),
            "카테고리": st.column_config.TextColumn("카테고리", width="small"),
            "제목": st.column_config.TextColumn("제목", width="large"),
            "작성자": st.column_config.TextColumn("작성자", width="small"),
            "작성일": st.column_config.TextColumn("작성일", width="medium"),
            "조회수": st.column_config.NumberColumn("조회수", width="small"),
        },
    )

    selected_title = st.selectbox("게시글 선택", filtered_posts["제목"].tolist())
    selected_post = filtered_posts[filtered_posts["제목"] == selected_title].iloc[0]
    with st.container(border=True):
        st.subheader(selected_post["제목"])
        st.caption(
            f"{selected_post['카테고리']} · {selected_post['작성자']} · "
            f"{selected_post['작성일']} · 조회 {selected_post['조회수']}"
        )
        st.write(selected_post["내용"])

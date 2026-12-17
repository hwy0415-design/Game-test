
import streamlit as st
from pathlib import Path

# =====================================
# 1. 페이지 기본 설정
# =====================================

st.set_page_config(
    page_title="CHRONOARIA",
    page_icon="🎼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================
# 2. 게임 파일 위치 확인
# =====================================

BASE_DIR = Path(__file__).parent
GAME_FILE = BASE_DIR / "index.html"

# =====================================
# 3. 게임 파일 확인 및 실행
# =====================================

if not GAME_FILE.is_file():

    st.error("게임 파일 index.html을 찾을 수 없습니다.")

    st.info(
        "app.py와 index.html이 같은 폴더에 있는지 확인하세요."
    )

    st.stop()

# =====================================
# 4. Streamlit에 게임 연결
# =====================================

st.iframe(
    GAME_FILE,
    width="stretch",
    height=850,
    tab_index=0,
    alt="CHRONOARIA 리듬 액션 게임"
)

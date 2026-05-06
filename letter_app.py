import streamlit as st


# -----------------------------
# 페이지 설정
# -----------------------------
st.set_page_config(
    page_title="비밀 편지",
    page_icon="💌",
    layout="centered"
)


# -----------------------------
# CSS 스타일
# -----------------------------
st.markdown(
    """
    <style>
    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: 900;
        color: #ff5c8a;
        margin-top: 10px;
        margin-bottom: 8px;
    }

    .sub-title {
        text-align: center;
        font-size: 16px;
        color: #777777;
        margin-bottom: 28px;
    }

    .info-card {
        background-color: #fff7fb;
        color: #222222;
        padding: 24px;
        border-radius: 22px;
        border: 1px solid #ffd6e7;
        box-shadow: 0 8px 24px rgba(255, 111, 145, 0.15);
        margin-bottom: 24px;
        text-align: center;
        line-height: 1.7;
        font-size: 16px;
    }

    .letter-paper {
        background: linear-gradient(135deg, #fff8fb 0%, #fff0f5 100%);
        color: #3b2a2a;
        padding: 42px 34px;
        border-radius: 28px;
        box-shadow: 0 10px 30px rgba(255, 111, 145, 0.22);
        border: 2px solid #ffd1e3;
        margin-top: 24px;
        margin-bottom: 24px;
    }

    .letter-to {
        font-size: 20px;
        color: #ff5c8a;
        font-weight: 800;
        margin-bottom: 24px;
    }

    .letter-content {
        font-size: 30px;
        line-height: 1.8;
        font-weight: 600;
        color: #4a2c2a;
        white-space: pre-line;
    }

    .letter-from {
        text-align: right;
        margin-top: 34px;
        color: #777777;
        font-size: 15px;
    }

    .error-box {
        background-color: #fff1f0;
        color: #222222;
        padding: 30px;
        border-radius: 22px;
        border: 1px solid #ffccc7;
        text-align: center;
        margin-top: 24px;
        margin-bottom: 24px;
        box-shadow: 0 8px 24px rgba(255, 77, 79, 0.14);
    }

    .error-emoji {
        font-size: 52px;
        margin-bottom: 12px;
    }

    .error-text {
        font-size: 22px;
        font-weight: 900;
        color: #cf1322;
        line-height: 1.6;
    }

    div.stButton > button {
        width: 100%;
        height: 48px;
        border-radius: 14px;
        font-size: 16px;
        font-weight: 800;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# 세션 상태 초기화
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "input"

if "name_value" not in st.session_state:
    st.session_state.name_value = ""

if "birth_value" not in st.session_state:
    st.session_state.birth_value = ""


# -----------------------------
# 페이지 이동 함수
# -----------------------------
def go_to_input():
    st.session_state.page = "input"
    st.session_state.name_value = ""
    st.session_state.birth_value = ""


def go_to_letter():
    st.session_state.page = "letter"


def go_to_error():
    st.session_state.page = "error"


# -----------------------------
# 입력 화면
# -----------------------------
if st.session_state.page == "input":
    st.markdown("<div class='main-title'>💌 비밀 편지함</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='sub-title'>편지를 받을 사람의 정보를 입력해주세요.</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class='info-card'>
            이름과 생년월일이 일치하면 편지를 확인할 수 있습니다.
        </div>
        """,
        unsafe_allow_html=True
    )

    name = st.text_input(
        "이름을 입력하세요:",
        value=st.session_state.name_value,
        placeholder="예: 허찬"
    )

    birth = st.text_input(
        "생년월일을 입력하세요:",
        value=st.session_state.birth_value,
        placeholder="예: 011214",
        max_chars=6
    )

    if st.button("편지 확인하기"):
        st.session_state.name_value = name
        st.session_state.birth_value = birth

        if name.strip() == "오예진" and birth.strip() == "030704":
            go_to_letter()
            st.rerun()
        else:
            go_to_error()
            st.rerun()


# -----------------------------
# 편지 화면
# -----------------------------
elif st.session_state.page == "letter":
    st.markdown("<div class='main-title'>💖 예진이에게 도착한 편지</div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class='letter-paper'>
            <div class='letter-to'>To. 예진이에게 💗</div>
            <div class='letter-content'>
예진아 오늘 알바 고생많아.
그래도 오늘 끝나면 내일 쉬니까
끝까지 힘냉
            </div>
            <div class='letter-from'>From. 너를 응원하는 사람 💌</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("다시 전으로 돌아가기"):
        go_to_input()
        st.rerun()


# -----------------------------
# 오류 화면
# -----------------------------
elif st.session_state.page == "error":
    st.markdown("<div class='main-title'>🚫 접근 실패</div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class='error-box'>
            <div class='error-emoji'>💣</div>
            <div class='error-text'>
                편지대상자가 아닙니다.<br>
                정보를 다시 입력해주세요.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("다시 입력하기"):
        go_to_input()
        st.rerun()
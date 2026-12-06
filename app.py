
import streamlit as st

st.set_page_config(
    page_title="첫걸음",
    page_icon="🌱"
)

st.title("🌱 첫걸음")
st.subheader("누구나 쉽게 배우는 키오스크")

st.write("키오스크 사용이 어렵게 느껴지시나요?")
st.write("부담 없이 천천히 연습해 보세요.")

st.divider()

st.header("카페 주문 연습")

menu = st.radio(
    "어떤 음료를 드시겠어요?",
    ["아메리카노", "카페라테", "초코라테"]
)

if st.button("주문하기"):
    st.success(f"{menu} 주문에 성공했습니다!")
    st.balloons()

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Spendly Prototype 💸")

# 샘플 데이터
data = pd.DataFrame({
    "category": ["식비", "교통", "쇼핑"],
    "amount": [12000, 3500, 27000]
})

st.subheader("카테고리별 지출")
st.bar_chart(data.set_index("category"))

# 꾸미기 옵션
theme = st.selectbox("리포트 테마 선택", ["기본", "핑크", "블루"])

if theme == "핑크":
    st.markdown("<div style='color:pink'>핑크 테마 적용!</div>", unsafe_allow_html=True)
elif theme == "블루":
    st.markdown("<div style='color:blue'>블루 테마 적용!</div>", unsafe_allow_html=True)

st.success("무지출 챌린지 3일 성공 🎉")

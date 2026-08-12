import streamlit as st

st.title("Mənim ilk Streamlit tətbiqim")
st.write("Salam! Bu sadə bir Streamlit tətbiqidir.")

name = st.text_input("Adını daxil et:")
if name:
    st.write(f"Salam, {name}! Xoş gördük 👋")

number = st.slider("Bir rəqəm seç", 0, 100, 50)
st.write(f"Seçdiyin rəqəm: {number}")

if st.button("Klik et"):
    st.success("Düymə işlədi! 🎉")

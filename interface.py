import streamlit as st
import random
st.set_page_config(page_title="Yahtzee",page_icon='🎲')

st.title("Yahtzeeeeeeeeeeeeeeeeeeee (made by Lisa)")

if "dice" not in st.session_state:
    st.session_state.dice = [random.randint(1,6) for _ in range(5)]


cols = st.columns(5)

for i,cols in enumerate(cols):
    with cols:
        st.markdown(f"<h1 style='text-align:center;'>{st.session_state.dice[i]}</h1>",
        unsafe_allow_html= True,)
        




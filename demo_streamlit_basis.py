import streamlit as st

st.title("Streamlit basics")

if "count" not in st.session_state:
    st.session_state.count = 0

plain_counter = 0  # a normal variable: recreated on every rerun

if st.button("Click me"):
    st.session_state.count += 1
    plain_counter += 1

st.write("Normal variable:", plain_counter)
st.write("session_state counter:", st.session_state.count)

name = st.text_input("Your name")
if name:
    st.write(f"Hello {name}!")
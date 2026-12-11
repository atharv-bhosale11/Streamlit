import streamlit as st

st.title("Streamlit Columns")

st.header("1. Basic Columns")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Python")
    st.write("Learn Python Programming.")
    st.success("Beginner Level")

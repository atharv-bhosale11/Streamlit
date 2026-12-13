import streamlit as st

st.title("Streamlit Containers")

st.header("1. Basic Container")

with st.container():
    st.subheader("Student Information")
    st.write("Name: Atharv")
    st.write("Course: Data Scientist")
    st.write("Location: India")

    st.success("Student details displayed successfully!")
st.divider()

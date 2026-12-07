import streamlit as st

st.set_page_config(
    page_title="Course Registration",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Course Registration")
st.write("Register for your preferred programming course.")

st.divider()

with st.form("registration_form"):

    st.subheader("Student Details")

    name = st.text_input("Enter Your Name")

    email = st.text_input("Enter Your Email")

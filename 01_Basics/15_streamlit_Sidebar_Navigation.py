import streamlit as st

st.set_page_config(
    page_title="Sidebar Navigation",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Streamlit Sidebar Navigation")
st.write("Explore different sections using the sidebar menu.")

st.divider()

st.sidebar.title("Navigation Menu")

menu = st.sidebar.radio(
    "Select a Section",
    ["Home", "About", "Courses", "Contact"]
)

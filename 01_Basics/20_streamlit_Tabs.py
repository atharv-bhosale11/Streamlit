import streamlit as st

st.title("Streamlit Tabs")


tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Home",
    "About",
    "Courses",
    "Projects",
    "Gallery",
    "Contact"
])

with tab1:
    st.header("Home Page")
    st.write("Welcome to Atharv's Streamlit application!")
    st.success("You are viewing the Home tab.")

with tab2:
    st.header("About Page")
    st.write("This application is created by using Python and Streamlit.")
    st.info("Learning Streamlit step by step.")

with tab3:
    st.header("Contact Page")
    st.write("You can contact us through email.")
    st.text("Email: example@gmail.com")

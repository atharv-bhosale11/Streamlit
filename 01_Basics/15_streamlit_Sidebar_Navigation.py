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

if menu == "Home":

    st.header("🏠 Home")
    st.write("Welcome to the Streamlit Navigation Application!")
    st.info("Use the sidebar to explore different sections.")

elif menu == "About":

    st.header("ℹ️ About Us")
    st.write(
        "This application demonstrates sidebar navigation "
        "using Streamlit."
    )

elif menu == "Courses":

    st.header("🎓 Available Courses")

    course = st.selectbox(
        "Select Your Course",
        ["Python", "Java", "Data Science", "Artificial Intelligence"]
    )

    st.success(f"You selected: {course}")
elif menu == "Contact":

    st.header("📞 Contact Us")
    st.write("Email: example@gmail.com")
    st.write("Phone: +91 9876543210")

st.sidebar.divider()

st.sidebar.caption("Built using Python and Streamlit")

import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Student Registration",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Student Registration Form")
st.write("Enter your details to register.")

st.divider()

# Create Form
with st.form("student_form"):

    st.subheader("Personal Information")

    name = st.text_input("Full Name")

    email = st.text_input("Email Address")

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        step=1
    )

    gender = st.selectbox(
        "Gender",
        ["Select", "Male", "Female", "Other"]
    )

    course = st.selectbox(
        "Select Course",
        ["Python", "Java", "Data Science", "Artificial Intelligence"]
    )

# Submit Button
    submitted = st.form_submit_button(
        "Register",
        use_container_width=True
    )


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

if submitted:

        if not name.strip() or not email.strip():
            st.error("Please enter your name and email address.")

        elif gender == "Select":
            st.warning("Please select your gender.")

        else:
            st.success("Registration Successful!")

            st.subheader("Registered Student Details")

            st.write("**Name:**", name)
            st.write("**Email:**", email)
            st.write("**Age:**", age)
            st.write("**Gender:**", gender)
            st.write("**Course:**", course)

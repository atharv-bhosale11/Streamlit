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

age = st.number_input(
        "Enter Your Age",
        min_value=1,
        max_value=100,
        value=18
    )

submitted = st.form_submit_button(
        "Submit Registration",
        use_container_width=True
    )

    course = st.selectbox(
        "Select Your Course",
        ["Select Course", "Python", "Java", "Data Science", "AI"]
    )

experience = st.radio(
        "Programming Experience",
        ["Beginner", "Intermediate", "Advanced"]
    )

if submitted:

    if not name.strip():
        st.error("Please enter your name.")

    elif not email.strip() or "@" not in email:
        st.error("Please enter a valid email address.")

    elif course == "Select Course":
        st.warning("Please select a course.")

    else:
        st.success("Registration Successful!")

        st.subheader("Registration Details")

        st.write("**Name:**", name)
        st.write("**Email:**", email)
        st.write("**Age:**", age)
        st.write("**Course:**", course)
        st.write("**Experience:**", experience)

        if experience == "Beginner":
            st.info("Welcome! Start your programming journey with us.")

        elif experience == "Intermediate":
            st.info("Great! Continue improving your programming skills.")
            
        else:
            st.info("Excellent! Explore advanced programming concepts.")

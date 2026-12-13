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

st.header("2. Student Registration")

with st.container():
    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", min_value=1, max_value=100)
    course = st.selectbox(
        "Select your course",
        ["Python", "Data Science", "Machine Learning"]
    )

    if st.button("Register"):
        if name:
            st.success("Registration Successful!")

            st.write("Name:", name)
            st.write("Age:", age)
            st.write("Course:", course)
        else:
            st.warning("Please enter your name.")

st.divider()

st.header("3. Container with Border")

with st.container(border=True):
    st.subheader("Course Details")
    st.write("Python Programming")
    st.write("Machine Learning")
    st.write("Deep Learning")
    st.info("Explore different technology courses.")

st.divider()

st.header("4. Container Using Variable")
container.write("You can add multiple elements to this container.")

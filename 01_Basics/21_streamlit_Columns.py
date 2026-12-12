import streamlit as st

st.title("Streamlit Columns")

st.header("1. Basic Columns")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Python")
    st.write("Learn Python Programming.")
    st.success("Beginner Level")

with col2:
    st.subheader("Machine Learning")
    st.write("Learn Machine Learning Concepts and Algorithms")
    st.info("Intermediate Level")

with col3:
    st.subheader("Deep Learning")
    st.write("Learn Neural Networks like ANN ,CNN, FNN & RNN")
    st.warning("Advanced")

st.divider()

st.header("2. Different Column Widths")

left, right = st.columns([2, 1])

with left:
    st.subheader("Main Section")
    st.write("This column occupies twice the width of the right column.")

with right:
    st.subheader("Sidebar Section")
    st.write("Small section.")

st.divider()

st.header("3. Student Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Enter Your Name  : ")
    age = st.number_input("Enter Your Age  : ", min_value=1, max_value=100)

with col2:
    course = st.selectbox(
        "Select your course",
        ["Python", "Deep Learning", "Machine Learning"]
    )

    city = st.text_input("Enter Your City :")

if st.button("Submit"):
    if name and city:
        st.success("Student Information Submitted Successfully!")

        col1, col2 = st.columns(2)

        with col1:
            st.write("Name:", name)
            st.write("Age:", age)

        with col2:
            st.write("Course:", course)
            st.write("City:", city)
     else:
        st.warning("Please enter your name and city.")

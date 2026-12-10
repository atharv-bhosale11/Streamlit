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
    st.header("Available Courses")
    st.write("1. Python Programming")
    st.write("2. Data Science")
    st.write("3. Machine Learning")
    st.write("4. Deep Learning")
    st.write("5. Generative AI")

with tab4:
    st.header("My Projects")
    st.write("1. Student Management System")
    st.write("2. Expense Tracker")
    st.write("3. Quiz Application")
    st.write("4. PDF Reader")

with tab5:
    st.header("Gallery")
    st.write("Here you can display images.")

 uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

f uploaded_file is not None:
        st.image(uploaded_file, caption="Uploaded Image")

with tab6:
    st.header("Contact Us")

    name = st.text_input("Enter your name")
    email = st.text_input("Enter your email")
    message = st.text_area("Enter your message")

  if st.button("Submit"):
        if name and email and message:
            st.success("Your details have been submitted!")
        else:
            st.warning("Please fill in all fields.")

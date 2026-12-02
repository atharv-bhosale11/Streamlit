import streamlit as st

st.title("Programming Language Selector")

st.write("Select your favourite programming language:")

languages = {
    "Python": "Python is widely used in AI, Machine Learning and Data Science.",
    "C": "C is a procedural programming language used for system programming.",
     "Java": "Java is an object-oriented language used for application development.",
    "C++": "C++ supports object-oriented programming and competitive programming." 
}

option = st.selectbox(
    "Choose a Programming Language",
    list(languages.keys())
)

st.subheader("Selected Language")

st.success(f"You selected: {option}")

st.info(languages[option])

if st.button("Confirm Selection"):
    st.balloons()
    st.write(f"Great choice! You selected {option}.")

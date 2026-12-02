import streamlit as st

st.set_page_config(page_title="Python Quiz", page_icon="📝")

st.title("📝 Python Programming Quiz")

st.write("Test your Python programming knowledge!")

questions = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "answer": "def"
    },
    {
        "question": "Which data type is immutable?",
        "options": ["List", "Dictionary", "Set", "Tuple"],
        "answer": "Tuple"
    },
    {
        "question": "Which function returns the length of a list?",
        "options": ["count()", "size()", "len()", "length()"],
        "answer": "len()"
    },
    {
        "question": "Which keyword is used for exception handling?",
        "options": ["catch", "error", "try", "handle"],
        "answer": "try"
    },
    {
        "question": "Which symbol is used for exponentiation?",
        "options": ["^", "**", "//", "%"],
        "answer": "**"
    }
]

with st.form("quiz_form"):

    user_answers = []

    for index, question in enumerate(questions):

        st.subheader(f"Question {index + 1}")

        answer = st.radio(
            question["question"],
            question["options"],
            index=None,
            key=f"question_{index}"
        )

        user_answers.append(answer)

    submit = st.form_submit_button("Submit Quiz")



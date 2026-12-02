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

if submit:

    if None in user_answers:

        st.warning("Please answer all questions.")

    else:

        score = 0

        for index, question in enumerate(questions):

            if user_answers[index] == question["answer"]:
                score += 1

        percentage = (score / len(questions)) * 100

        st.divider()

        st.subheader("Quiz Results")

        col1, col2 = st.columns(2)

        col1.metric("Total Score", f"{score}/{len(questions)}")

        col2.metric("Percentage", f"{percentage:.2f}%")

        if percentage >= 80:
            st.success("Excellent Performance!")

        elif percentage >= 60:
            st.info("Good Performance!")

        else:
            st.warning("Keep Practicing!")

st.subheader("Answer Review")

        for index, question in enumerate(questions):

            st.write(f"**Q{index + 1}: {question['question']}**")

            if user_answers[index] == question["answer"]:
                st.success("Correct Answer")

            else:
                st.error(
                    f"Your Answer: {user_answers[index]} | "
                    f"Correct Answer: {question['answer']}"
                )

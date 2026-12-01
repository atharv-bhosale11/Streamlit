import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Dashboard", page_icon="📊")

st.title("Student Performance Dashboard")

st.write("Enter student details and marks to analyze performance.")

with st.form("student_form"): 

    name = st.text_input("Student Name")

    math = st.number_input("Mathematics", 0, 100, 0)

    science = st.number_input("Science", 0, 100, 0)

    python = st.number_input("Python", 0, 100, 0)

    submit = st.form_submit_button("Analyze Performance")


if submit:

    if name.strip() == "":
        st.error("Please enter student name.")

    else:

        marks = {
            "Mathematics": math,
            "Science": science,
            "Python": python
        }

        total = sum(marks.values())

        average = total / len(marks)

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 35:
            grade = "D"
        else:
            grade = "F"

        st.success(f"Analysis completed for {name}!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Marks", f"{total}/300")

        col2.metric("Average", f"{average:.2f}%")

        col3.metric("Grade", grade)

        st.subheader("Subject-wise Performance")

        df = pd.DataFrame(
            list(marks.items()),
            columns=["Subject", "Marks"]
        )

        st.bar_chart(df.set_index("Subject"))

        if all(mark >= 35 for mark in marks.values()):
            st.success("Result: PASS")
        else:
            st.error("Result: FAIL")

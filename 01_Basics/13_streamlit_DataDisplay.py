import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Streamlit Data Display",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Streamlit Data Display")
st.write("Explore different ways to display data using Streamlit.")

st.divider() 

data = {
    "Name": ["Rushi", "Rahul", "Priya", "Sneha", "Amit"],
    "Age": [22, 23, 21, 22, 24],
    "Course": ["Python", "Java", "Data Science", "Python", "AI"],
    "Marks": [85, 78, 92, 88, 75]
}

df = pd.DataFrame(data)

st.subheader("1. Interactive DataFrame")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.divider()

st.subheader("2. Static Table")

st.table(df)

st.divider()

st.subheader("3. JSON Data")

student_json = df.to_dict(orient="records")

st.json(student_json)

st.divider()

st.subheader("4. Student Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Students", len(df))

with col2:
    st.metric("Average Marks", round(df["Marks"].mean(), 2))

with col3:
    st.metric("Highest Marks", df["Marks"].max())


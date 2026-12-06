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

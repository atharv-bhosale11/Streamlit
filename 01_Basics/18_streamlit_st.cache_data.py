import streamlit as st
import pandas as pd
import time

st.title("Student Performance Dashboard")

# Cached Function Used Here
@st.cache_data
def load_student_data():

    print("Loading student data...")

# Simulate a time-consuming operation 
    time.sleep(3)

    data = {
        "Name": ["Yash", "Sanjay", "Priya", "Sneha", "Amit"],
        "Python": [85, 78, 92, 88, 75],
        "Java": [90, 82, 95, 80, 79],
        "SQL": [88, 75, 89, 92, 84]
    }

    df = pd.DataFrame(data)
    
        return df

df = load_student_data()

st.subheader("Student Records")
st.dataframe(df)

df["Average"] = df[["Python", "Java", "SQL"]].mean(axis=1)

st.subheader("Student Average Marks")
st.dataframe(df[["Name", "Average"]])

st.metric(
    label="Total Students",
    value=len(df)
)

st.metric(
    label="Class Average",
    value=round(df["Average"].mean(), 2)
)

if st.button("Clear Cache"):
    st.cache_data.clear()
    st.success("Cache cleared Successfully!")

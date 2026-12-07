import streamlit as st
import pandas as pd

st.title("Student Data Download App")

st.write("View student records and download them as a CSV file.")

# Student Data
data = {
    "Name": ["Rohan", "Vikas", "Priya", "Sneha", "Amit"],
    "Age": [22, 21, 23, 22, 24],
    "Marks": [85, 78, 92, 88, 75],
    "City": ["Mumbai", "Pune", "Nashik", "Thane", "Nagpur"]
}

df = pd.DataFrame(data)
st.subheader("Student Records")
st.dataframe(df) 

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Data",
    data=csv_data,
    file_name="student_data.csv",
    mime="text/csv"
)

st.success("Your student data is ready to download!!!!!")

import streamlit as st
import time

st.title("Data Processing Application")

st.write("Simulate a data processing task with updates of progress")

if st.button("Start Processing"):

    progress_bar = st.progress(0)
    status_text = st.empty()

    with st.status("Student records Processing....", expanded=True) as status:

import streamlit as st
import pandas as pd
import time

st.title("Student Performance Dashboard")

# Cached Function Used Here
@st.cache_data
def load_student_data():

    print("Loading student data...")

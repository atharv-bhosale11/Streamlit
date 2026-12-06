import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Streamlit Charts",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Streamlit Charts and Visualizations")
st.write("Explore different chart types using Streamlit.")

st.divider()

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [12000, 95000, 18000, 84000, 22000, 25000],
    "Expenses": [8000, 9000, 11000, 9500, 13000, 15000],
    "Profit": [4000, 6000, 7000, 4500, 9000, 10000]
}

df = pd.DataFrame(data)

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

st.subheader("Sales Dataset")
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()

st.subheader("1. Bar Chart")

st.bar_chart(
    df,
    x="Month",
    y="Sales"
)

st.divider()

st.subheader("4. Sales Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Sales", f"₹{df['Sales'].sum():,}")

with col2:
    st.metric("Total Expenses", f"₹{df['Expenses'].sum():,}")

with col3:
    st.metric("Total Profit", f"₹{df['Profit'].sum():,}")

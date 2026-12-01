import streamlit as st
import pandas as pd

st.set_page_config(page_title="Expense Tracker", page_icon="💰")

st.title("Personal Expense Tracker")

# Initialize Session State

if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Expense Input

st.subheader("Add New Expense")

with st.form("expense_form"):

    description = st.text_input("Expense Description")

    amount = st.number_input(
        "Amount (₹)",
        min_value=1,
        step=1
    )

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Education", "Other"]
    )

    submit = st.form_submit_button("Add Expense")

    if submit:

        if description.strip():

            st.session_state.expenses.append({
                "Description": description,
                "Amount": amount,
                "Category": category
            })

            st.success("Expense Added Successfully!")

        else:
            st.error("Please enter expense description.")


# Display Expenses

st.subheader("Expense Records")

if st.session_state.expenses:

    df = pd.DataFrame(st.session_state.expenses)

    st.dataframe(df, use_container_width=True)

    # Total Expense

    total = df["Amount"].sum()

    st.metric("Total Expenses", f"₹{total}")

    # Category-wise Analysis

    st.subheader("Category-wise Expenses")

    category_data = df.groupby("Category")["Amount"].sum()

    st.bar_chart(category_data)

    # Delete Expense

    st.subheader("Delete Expense")

    selected = st.selectbox(
        "Select Expense",
        range(len(st.session_state.expenses)),
        format_func=lambda i: st.session_state.expenses[i]["Description"]
    )

    if st.button("Delete Selected Expense"):

        st.session_state.expenses.pop(selected)

        st.rerun()

else:

    st.info("No expenses recorded yet.")

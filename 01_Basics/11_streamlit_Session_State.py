import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Session State Counter",
    page_icon="🔢",
    layout="centered"
)

st.title("🔢 Session State Example")
st.write("A simple counter application using Streamlit Session State.")

st.divider()

# Initialize Session State
if "count" not in st.session_state:
    st.session_state.count = 0

st.subheader("Counter Application")

# Display Current Count
st.metric(
    label="Current Count",
    value=st.session_state.count
)

st.divider()

# Create Three Columns
col1, col2, col3 = st.columns(3)

# Increase Button
with col1:
    if st.button("➕ Increase", use_container_width=True):
        st.session_state.count += 1
        st.rerun()

# Decrease Button
with col2:
    if st.button(
        "➖ Decrease",
        use_container_width=True,
        disabled=st.session_state.count == 0
    ):
        st.session_state.count -= 1
        st.rerun()

# Reset Button
with col3:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.count = 0
        st.rerun()

st.divider()

# Display Counter Status
if st.session_state.count == 0:
    st.info("Counter is currently at zero.") 
else:
    st.success(f"Counter value is {st.session_state.count}.")

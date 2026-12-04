import streamlit as st

st.title("Session State Example")

# Initialize session state
if "count" not in st.session_state:
    st.session_state.count = 0

st.subheader("Counter Application")

st.write("Current Count:", st.session_state.count)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Increase"):
        st.session_state.count += 1

with col2:
    if st.button("Decrease"):
        st.session_state.count -= 1

with col3:
    if st.button("Reset"):
        st.session_state.count = 0

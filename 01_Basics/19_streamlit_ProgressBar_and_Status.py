import streamlit as st
import time

st.title("Data Processing Application")

st.write("Simulate a data processing task with updates of progress")

if st.button("Start Processing"):

    progress_bar = st.progress(0)
    status_text = st.empty()        # Created a placeholder that can be updated dynamically

    with st.status("Student records Processing....", expanded=True) as status:

for i in range(1, 101):

            time.sleep(0.05)

            progress_bar.progress(i)

            status_text.text(F"Processing... {i}% completed")
    
            if i == 30:
                st.write("Reading student records...")

            elif i == 60:
                st.write("Cleaning student data...")

    status.update(
            label="Data processing completed!",
            state="complete",
            expanded=False
        )

            elif i == 90:
                st.write("Generating final results wait...")

    status_text.success("All records processed successfully!")
 
    st.balloons()


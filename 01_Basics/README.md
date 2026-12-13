# Streamlit Basics

This section covers Streamlit fundamentals and demonstrates how to build interactive web applications, dashboards and user-friendly interfaces using Python.

## 📌 Programs

**01. Streamlit Introduction – `01_streamlit_JayGanesh.py`**

- Created a basic Streamlit application using title, header and text elements.

**02. User Input – `02_streamlit_Input.py`**

- Accepts user input using `st.text_input()` and displays a personalized welcome message.

**03. Button Interaction – `03_streamlit_Button.py`**

- Implements button functionality using `st.button()` and displays a success message.

**04. PDF File Upload – `04_streamlit_fileUpload.py`**

- Allows users to upload PDF documents using `st.file_uploader()`.

**05. PDF Text Extraction – `05_streamlit_TextExtraction.py`**

- Extracts and displays text from uploaded PDF documents using PyPDF2.

**06. Text Chunking – `06_streamlit_Chunking.py`**

- Splits user-provided text into smaller chunks and displays the total number of chunks.

**07. Student Performance Dashboard – `07_streamlit_StudentData.py`**

- Implements a student performance dashboard using Streamlit forms and data handling.

**08. Expense Tracker – `08_streamlit_Expense_Tracker.py`**

- Develops an interactive expense tracker dashboard using Streamlit.

**09. Selectbox Interaction – `09_streamlit_Selectbox _Interaction.py`**

- Implements an interactive dropdown menu using `st.selectbox()` with dynamic descriptions and confirmation messages.

**10. Python Quiz Application – `10_streamlit_Quiz_App.py`**

- Developed an interactive Python quiz using Streamlit forms and radio buttons.

**11. Session State – `11_streamlit_Session_State.py`**

- Implements Streamlit session state to maintain counter values across reruns with interactive increase, decrease and reset buttons.

**12. Student Registration Form – `12_streamlit_Forms.py`**

- Creates an interactive student registration form using `st.form()` and `st.form_submit_button()` with input validation and registration details.

**13. Data Display – `13_streamlit_DataDisplay.py`**

- Demonstrates different data display methods using `st.dataframe()`, `st.table()` and `st.json()`, along with student statistics using `st.metric()`.

**14. Charts and Visualizations – `14_streamlitCharts_and_Visualizations.py`**

- Creates interactive data visualizations using Streamlit chart components such as `st.bar_chart()`, `st.line_chart()` and `st.area_chart()`.

**15. Sidebar Navigation – `15_streamlit_Sidebar_Navigation.py`**

- Implements sidebar navigation using `st.sidebar.radio()` to switch between Home, About, Courses and Contact sections. Demonstrates dynamic content display and course selection using `st.selectbox()`.

**16. Form Validation and Conditional Logic – `16_streamlit_Validation_and_ConditionalLogic.py`**

- Develops a course registration application with student details, input validation and conditional messages based on programming experience.

**17. File Download – `17_streamlit_File_Download.py`**

- Creates a student data table using Pandas and implements CSV file downloading using `st.download_button()`.

**18. Streamlit Caching – `18_streamlit_st.cache_data.py`**

- Demonstrates data caching using `@st.cache_data` to avoid repeated execution of time-consuming operations. Displays student records, calculates average marks, shows performance metrics and provides a button to clear cached data using `st.cache_data.clear()`.

**19. Progress Bar and Status – `19_streamlit_ProgressBar_and_Status.py`**

- Demonstrates progress tracking using `st.progress()`, execution status updates using `st.status()` and dynamic messages during long-running operations.

**20. Streamlit Tabs (`20_streamlit_Tabs.py`)**
- Demonstrates how to create multiple tabs using `st.tabs()`.
- Organizes application content into six sections: Home, About, Courses, Projects, Gallery, and Contact.
- Covers image uploading, text inputs, text areas, buttons, and form validation.

**21. Streamlit Columns (`21_streamlit_Columns.py`)**
- Demonstrates how to arrange content side by side using `st.columns()`.
- Creates multiple equal-width columns to organize application layouts.
- Explores different column width ratios using `st.columns([2, 1])`.
- Uses columns to display course information and student details.
- Covers user input, number input, selectbox, buttons, and form validation.
- Displays submitted information in a structured column layout.

**22. Streamlit Containers (`22_streamlit_Containers.py`)**
- Demonstrates how to group and organize Streamlit elements using `st.container()`.
- Explores containers with borders using `st.container(border=True)`.
- Covers adding content using both context managers and container variables.
- Demonstrates student registration and displaying information inside containers.
  
## 🛠️ Technologies Used

- **Programming Language:** Python
- **Framework:** Streamlit
- **Libraries:** PyPDF2, Pandas

## 📦 Installation

```bash
pip install streamlit PyPDF2 pandas
```

## ▶️ How to Run

```bash
streamlit run filename.py
```

## 🎯 Learning Objectives

- Developing interactive web applications using Streamlit.
- Implementing dynamic user interfaces and interactive components.
- Managing user inputs, forms and file uploads.
- Performing PDF processing, text extraction and text chunking.
- Managing application data using Streamlit Session State.
- Building interactive forms with input validation and conditional logic.
- Displaying structured data using DataFrames, tables and JSON.
- Creating data visualizations and charts.
- Implementing sidebar navigation and dynamic application sections.
- Generating and downloading CSV files using Streamlit.
- Implementing data caching using `@st.cache_data` to improve application performance.
- Tracking application progress and displaying execution status using Streamlit components.
- Creating multiple tabs using `st.tabs()`.
- Organizing application content into separate sections.
- Uploading and displaying images using `st.file_uploader()` and `st.image()`.
- Collecting user information using `st.text_input()` and `st.text_area()`.
- Handling button clicks and form validation.
- Displaying success and warning messages based on user input.
- Creating and organizing side-by-side layouts using st.columns() with equal and custom width ratios.
- Displaying content, collecting user inputs, and handling form validation within columns.
- Creating and organizing content using `st.container()` with context managers, variables, and borders.
- Managing and displaying grouped content, including user inputs and registration details, inside containers.

## 👨‍💻 Author

**Atharv Tushar Bhosale**


import streamlit as st

st.set_page_config(
    page_title = "ExamPrep AI",
    layout = "wide"
)

st.title("ExamPrep AI")

st.subheader("Your AI-powered study companion for exam preparation.")

st.write(
    "Upload your previous year question papers,"
    "Syllabus and study notes to prepare smarter."
)

st.info(
    "Welcome! Our RAG-powered study assistant "
    "is currently under development."
)

uploaded_files = st.file_uploader(
    "Upload your study materials",
    type = ["pdf"],
    accept_multiple_files = True
)

if uploaded_files:
    st.success(f"{len(uploaded_files)} PDF(s) uploaded Successfully.")

    for uploaded_file in uploaded_files:
        st.write(f"Uploaded file: {uploaded_file.name}")
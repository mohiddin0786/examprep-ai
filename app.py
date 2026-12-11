import streamlit as st
from ingestion.pdf_loader import extract_text_from_pdf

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
        with st.spinner(f"Processing {uploaded_file.name}..."):
            pages = extract_text_from_pdf(uploaded_file)

        st.success(
            f"Successfully extracted {len(pages)} pages"
        )
        if pages:
            st.write("sample text from pages")

            st.write(f"{pages[0]["text"][:1000]}")

            st.write("Metadata:")

            st.write(pages[0]["metadata"])


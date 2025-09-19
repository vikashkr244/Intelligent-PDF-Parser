import streamlit as st
import os
import tempfile
from parser import extract_text_from_pdf, parse_mcqs

# Streamlit UI for the project
st.title("📄 MCQ PDF to JSON Converter")

uploaded_file = st.file_uploader("Upload your MCQ PDF", type=["pdf"])

if uploaded_file:
    # Save the uploaded file to a temporary file for processing
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    # Extract text from the uploaded PDF
    text = extract_text_from_pdf(tmp_path)
    # Parse the extracted text to extract questions and answers
    mcqs = parse_mcqs(text)

    # Display success message with the number of MCQs extracted
    st.success(f"Extracted {len(mcqs)} questions!")

    # Provide option to download the parsed data as JSON
    st.download_button("📥 Download JSON", data=str(mcqs).encode('utf-8'),
                       file_name="mcq_data.json", mime="application/json")

    # Display parsed MCQs in the UI
    if st.checkbox("Show parsed questions"):
        st.json(mcqs)

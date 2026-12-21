import io
import docx
import pymupdf  # PyMuPDF
import streamlit as st

st.set_page_config(page_title="Document Uploader", page_icon="📄")
st.title("📄 Document Uploader")


def extract_text(uploaded_file):
    file_bytes = uploaded_file.getvalue()

    if uploaded_file.name.endswith(".pdf"):
        doc = pymupdf.open(stream=file_bytes, filetype="pdf")
        return "\n".join(page.get_text() for page in doc)

    elif uploaded_file.name.endswith(".docx"):
        doc = docx.Document(io.BytesIO(file_bytes))
        return "\n".join(para.text for para in doc.paragraphs)

    return ""


# File uploader restricted to PDF and Word files
uploaded_file = st.file_uploader(
    "Upload a PDF or Word document", type=["pdf", "docx"]
)

if uploaded_file is not None:
    st.success(f"Uploaded **{uploaded_file.name}** ({uploaded_file.size:,} bytes)")

    with st.spinner("Extracting text..."):
        text = extract_text(uploaded_file)

    st.subheader("Extracted Text Preview")
    st.text_area("Content", text, height=300)

    # Optional: Add a button to process the extracted text further
    if st.button("Process Document"):
        st.write(f"Ready to process {len(text)} characters.")

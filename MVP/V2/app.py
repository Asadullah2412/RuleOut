import io
from pathlib import Path
import docx
import pymupdf  # PyMuPDF
import streamlit as st
import tempfile
from extraction import convertor_text_markdown

# ⚠️⚠️⚠️⚠️⚠️⚠️
# create this all for each session 
# 1. chroma db (next version should be able to save and retrive the chromadb)
# 2. chat log
# 3. document holder 


if "session_dir" not in st.session_state:
    st.session_state.session_dir = tempfile.TemporaryDirectory()


work_dir = Path(st.session_state.session_dir.name)

# File uploader restricted to PDF and Word files
uploaded_file = st.file_uploader(
    "Upload a PDF or Word document", type=["pdf", "docx"]
)



st.set_page_config(page_title="Document Uploader", page_icon="📄")
st.title("📄 Document Uploader")



if uploaded_file is not None:
    st.success(f"Uploaded **{uploaded_file.name}** ({uploaded_file.size} , bytes)")

    # extracting if new file 
    file_key =  f"{uploaded_file.name}_{uploaded_file.size}"
    if st.session_state.get("current_file_key") != file_key:
        with st.spinner("Processing the Document"):
            input_path = work_dir / Path(uploaded_file.name).name
            input_path.write_bytes(uploaded_file.getbuffer())
            st.session_state.extracted_text = convertor_text_markdown(
                file=input_path,
                output_dir=work_dir
            )
            st.session_state.current_file_key = file_key
    result =st.session_state.extracted_text

    # side bar
    with st.sidebar:
        st.header("Active Document")
        st.info(f"**{uploaded_file.name}**")
        st.caption(f"Size: {uploaded_file.size / 1024:.1f} KB • Type: {uploaded_file.name.split('.')[-1].upper()}")
        
    # Download button for the extracted markdown
    # st.download_button(
    #     label="Download Markdown",
    #     data=result,
    #     file_name=f"{Path(uploaded_file.name).stem}.md",
    #     mime="text/markdown",
    #     use_container_width=True,
    # )

    

    st.subheader("Result preview")
    st.text_area("Result",result,height=300)

    if st.button("Process document"):
        st.write("Ready for the next step")






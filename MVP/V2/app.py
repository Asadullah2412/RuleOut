import io
from pathlib import Path
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

import streamlit as st
import tempfile
from extraction import convertor_text_markdown,pymupdf_to_markdown
from knowledge_base import MD_to_VDb
from retriever import top_retriever

import logging
import time

LOG_DIR = Path("logs")

LOG_DIR.mkdir(parents=True,exist_ok=True)



logging.basicConfig(
    filename = LOG_DIR / "app.log",
    level = logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",)

docling_logger = logging.getLogger("docling")
docling_logger.propagate = False
docling_logger.addHandler(logging.FileHandler("logs/docling.log"))

http_logger = logging.getLogger("httpx")
http_logger.propagate = False
http_logger.addHandler(logging.FileHandler("logs/httpx.log"))






# ⚠️⚠️⚠️⚠️⚠️⚠️
# create this all for each session 
# 1. chroma db (next version should be able to save and retrive the chromadb) ✅
# 2. chat log
# 3. document holder  ✅



if "session_dir" not in st.session_state:
    st.session_state.session_dir = tempfile.TemporaryDirectory()


work_dir = Path(st.session_state.session_dir.name)
with st.container(border=True):
    st.subheader("👋 Welcome to Your Knowledge Base")
    st.write("Upload your documents below to get started and ask questions about their content.")
    uploaded_files = st.file_uploader(
        "Choose files",
        type=["pdf", "txt", "md", "docx"],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )




st.set_page_config(page_title="Document Uploader", page_icon="📄")
st.title("📄 Document Uploader")

# CHROMA_PATH = "./chroma_db"
@st.cache_resource
def get_embeddings():
    EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )
    return embeddings




# @st.cache_resource(show_spinner="Upload documents to build Knowledge base")
# def init_vector_db():

#     db_path = Path(tempfile.gettempdir()) / "streamlit_chroma"
#     vector_db = Chroma(
#         persist_directory=db_path,
#         embedding_function=get_embeddings()
#     )
    
#     return vector_db

if "chroma_dir" not in st.session_state:
    st.session_state.chroma_dir = tempfile.TemporaryDirectory()
    st.session_state.vector_db = Chroma(
        persist_directory=st.session_state.chroma_dir.name,
        embedding_function=get_embeddings()
    )



vector_db = st.session_state.vector_db
logging.info("vector db initialized")
# vector_db = init_vector_db()




if uploaded_files is not None:
    for file in uploaded_files:
        file_size_mb = file.size / (1024 * 1024)
        msg = " "
        st.success(f"Uploaded **{file.name}** ({file_size_mb:.1f} , mb)")
        if file_size_mb > 10:
            msg = "File size is large will take some time 😥⌛"
        else:
            msg = "Quench your thirst till it process 🚰"    

    # extracting if new file 
        file_key =  f"{file.name}_{file.size}"
        if st.session_state.get("current_file_key") != file_key:
            with st.spinner(msg):

                input_path = work_dir / Path(file.name).name
                input_path.write_bytes(file.getbuffer())

                doc_md_start = time.perf_counter() # start time for doc to MD
                logging.info(f"document to markdown has started ")

                #try catch buddy ⚠️
                # st.session_state.extracted_text = convertor_text_markdown(
                #     file=input_path,
                #     output_dir=work_dir
                # )
                st.session_state.extracted_text = pymupdf_to_markdown(
                    file=input_path,
                    output_path=work_dir
                )

                doc_md_end = time.perf_counter() # End time for doc to MD
                time_taken_doc_md = doc_md_end - doc_md_start
                logging.info(f"Time Taken for document to markdown is {time_taken_doc_md:.4f} seconds")

                size_KB =file.size /1024
                if size_KB >= 78125:
                    st.spinner("May take some time ")


                start_md_VDb = time.perf_counter()
                vector_result = MD_to_VDb(input_path=work_dir,vector_db=vector_db)
                logging.warning(f" vector result is {vector_result}")
                end_md_VDb  = time.perf_counter()
                logging.info(f"time taken for markdown to vector DB {end_md_VDb - start_md_VDb:.4f} seconds",)
                logging.info(f"ingestion is completed and time taken is {end_md_VDb - doc_md_start:.4f} seconds",)

                st.session_state.current_file_key = file_key
        # result =st.session_state.extracted_text

        # side bar
    with st.sidebar:
        st.header("Active Document")
        saved_files = [f for f in work_dir.iterdir() if f.is_file()]

        if saved_files:
            for file_path in saved_files:
                size_MB =file_path.stat().st_size / (1024 *1024)
                ext = file_path.suffix.lstrip(".").upper() or "FILE"
                with st.container(border=True):
                    st.markdown(f"**{file_path.name}**")
                    st.caption(f"Size: {size_MB:.1f} MB . Type: {ext}")
        else:
            st.caption("No documents uploaded yet.")

       
                 

        
    # Download button for the extracted markdown
    # st.download_button(
    #     label="Download Markdown",
    #     data=result,
    #     file_name=f"{Path(uploaded_file.name).stem}.md",
    #     mime="text/markdown",
    #     use_container_width=True,
    # )

    

    # st.subheader("Result preview")
    # st.text_area("Result",vector_result,height=300)

    import streamlit as st

    user_text = st.text_input("Enter your text", placeholder="Type something here...")

    if user_text:
        retriever_start_time = time.perf_counter()
        fetched_results = top_retriever(vector_db=vector_db,keywords=user_text)
        retriever_end_time = time.perf_counter()
        logging.info(f"Time of retrieval {retriever_end_time - retriever_start_time} seconds")
        st.write("You entered:", fetched_results)

    if st.button("Retrieve documents "):
        st.write("Ready for the next step")
        # result = MD_to_VDb(input_path=input_path,output_path=work_dir,vector_db=vector_db)
        # st.write(result)
        






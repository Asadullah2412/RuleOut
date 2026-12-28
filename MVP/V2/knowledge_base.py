import hashlib
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import InputFormat
from docling.chunking import HybridChunker
from docling_core.transforms.chunker.tokenizer.huggingface import HuggingFaceTokenizer

from transformers import AutoTokenizer
from pathlib import Path

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings





COLLECTION_NAME = "RuleOut"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

MAX_TOKENS = 512

hf_tokenizer = AutoTokenizer.from_pretrained(
    EMBEDDING_MODEL
)

docling_tokenizer = HuggingFaceTokenizer(
    tokenizer=hf_tokenizer
)

chunker = HybridChunker(
    tokenizer=docling_tokenizer,
    max_tokens=MAX_TOKENS,
    merge_peers=True
)

# embeddings = HuggingFaceEmbeddings(
#     model_name=EMBEDDING_MODEL,
#     model_kwargs={
#         "device": "cpu"
#     },
#     encode_kwargs={
#         "normalize_embeddings": True
#     }
# )


def load_markdown_files(MD_DIR):

    files = sorted(MD_DIR.rglob("*.md"))

    documents = []

    for file_path in files:

        text = file_path.read_text(
            encoding="utf-8"
        )

        if not text.strip():
            continue

        documents.append({
            "source": file_path.name,
            "path": str(file_path),
            "text": text
        })

    

    return documents


def markdown_to_docling(markdown_text):

    converter = DocumentConverter()

    result = converter.convert_string(
        markdown_text,
        format=InputFormat.MD
    )

    return result.document



def chunk_documents(documents):

    all_chunks = []

    for document in documents:

        docling_document = markdown_to_docling(
            document["text"]
        )

        chunks = chunker.chunk(
            docling_document
        )

        for index, chunk in enumerate(chunks):

            content = chunker.contextualize(chunk)

            if not content.strip():
                continue

            chunk_id = hashlib.sha256(
                (
                    document["path"]
                    + str(index)
                    + content
                ).encode("utf-8")
            ).hexdigest()

            metadata = {
                "source_file": document["source"],
                "source_path": document["path"],
                "chunk_index": index,
                "chunk_id": chunk_id,
                "headings": " > ".join(
                    getattr(chunk.meta, "headings", []) or []
                )
            }

            all_chunks.append(
                Document(
                    page_content=content,
                    metadata=metadata
                )
            )

    return all_chunks




def store_chunks(chunks,vector_store,batch_size=256):

    if not chunks:
        # logger.warning("No chunks to store")
        return

    total = len(chunks)

    for start in range(0, total, batch_size):

        batch = chunks[start:start + batch_size]

        ids = [
            chunk.metadata["chunk_id"]
            for chunk in batch
        ]

        vector_store.add_documents(
            documents=batch,
            ids=ids
        )
        

        completed = min(start + batch_size, total)

        # logger.info(
        #     "Stored %d / %d chunks in Chroma",
        #     completed,
        #     total
        # )
    return completed
    # logger.info(
    #     "Successfully stored all %d chunks!",
    #     total
    # )


def MD_to_VDb(input_path, vector_db):

    try:
        documents = load_markdown_files(input_path)

        if not documents:
            return "No documents found"

        chunks = chunk_documents(documents=documents)

        store_chunks(chunks=chunks,vector_store=vector_db)
        return 'successfully completed'
    except Exception as e:
            print(f"Error {e}")
            return f"ERROR {e}"
    

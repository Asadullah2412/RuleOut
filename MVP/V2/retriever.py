from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# get already built vector DB
embeddings = HuggingFaceEmbeddings(
    model_name = "BAAI/bge-small-en-v1.5",
    model_kwargs = {"device":"cpu"},
    encode_kwargs ={"normalize_embeddings": True}

)

db = Chroma(
    collection_name= "RuleOut",
    persist_directory="../V1/chroma_db",
    embedding_function=embeddings
)


def top_retriever(keywords , top_k=3):
    """
    Searches for the keywords and returns the top 3 (default 3) with meta data
    """

    content = db.similarity_search(
        keywords,
        k=top_k
    )
    db.sm

    response = {
        "content" : {},
        "metadata" : {}
    }
  
    for i , result in enumerate(content,1):

        response["content"][f'Result {i}'] = result.page_content
        
        response['metadata'][f'metadata{i}'] = result.metadata
    
    return response




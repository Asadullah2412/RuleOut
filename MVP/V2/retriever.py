
def top_retriever(vector_db,keywords , top_k=3):
    """
    Searches for the keywords and returns the top 3 (default 3) with meta data
    """

    content = vector_db.similarity_search(
        keywords,
        k=top_k
    )

    response = {
        "content" : {},
        "metadata" : {}
    }
  
    for i , result in enumerate(content,1):

        response["content"][f'Result {i}'] = result.page_content
        
        response['metadata'][f'metadata{i}'] = result.metadata
    
    return response
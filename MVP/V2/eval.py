from queries import n_random_queries
from retriever import top_retriever
from llm_judge import LLM_Judge
import json
import pandas as pd

n_queries = n_random_queries(n=10)

def json_to_dataframe(llm_responses: list) -> pd.DataFrame:
    rows = []
    for raw in llm_responses:
        # Clean markdown fences just in case, then parse
        cleaned = raw.strip().removeprefix("```json").removesuffix("```").strip()
        data = json.loads(cleaned)
        
        for chunk in data.get("chunk_assessments", []):
            rows.append({
                "query": data.get("query"),
                "top_k_precision": data.get("top_k_precision_estimate"),
                "sufficiency_score": data.get("sufficiency_score"),
                "sufficient_to_answer": data.get("sufficient_to_answer"),
                "missing_information": " | ".join(data.get("missing_information", [])),
                "chunk_id": chunk.get("chunk_id"),
                "relevance": chunk.get("relevance"),
                "evidence_quote": chunk.get("evidence_quote"),
                "reason": chunk.get("reason"),
            })
    df = pd.DataFrame(rows)
    df.to_csv("scoreboard.csv",index=False)
    return "file created "



def run_eval_pipeline(queries):
    all_responses = []
    for query in queries:

        results = top_retriever(keywords=query,top_k=5)
        print("retrieved content ")
        print("sending it to LLM")
        llm_response = LLM_Judge(retrieved_content={query:results})
        print("got response from LLM")
        all_responses.append(llm_response)

    print("Score ready being converted 🪄")
    json_to_dataframe(llm_responses=all_responses)
        
        

    return "eval results created"



result = run_eval_pipeline(queries=n_queries)
print(result)



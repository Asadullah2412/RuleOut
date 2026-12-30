from queries import n_random_queries
from retriever import top_retriever
n_queries = n_random_queries(n=2)

def run_eval_pipeline(queries):

    score = {}

    for query in queries:

        results = top_retriever(keywords=query,top_k=5)
        score[query] = results

    return score



result = run_eval_pipeline(queries=n_queries)
print(result)




#!/usr/bin/env python
from rag_pipeline.embedding_tool import get_embedding
from rag_pipeline.vector_store_tool import VectorStore

def semantic_search(query: str, db_path: str = "vector_db.pkl", k: int = 5, filter_dict: dict = None) -> list[dict]:
    """
    Performs semantic search on the vector store database for a text query.
    """
    db = VectorStore(db_path)
    if not db.load():
        print(f"Error: Could not load vector database from {db_path}.")
        return []
        
    try:
        query_vector = get_embedding(f"search_query: {query}")
    except Exception as e:
        print(f"Error generating query embedding: {e}")
        return []
        
    results = db.similarity_search(query_vector, k=k, filter_dict=filter_dict)
    return results

if __name__ == "__main__":
    import os
    import sys
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_file = os.path.join(project_root, "vector_db.pkl")
    if not os.path.exists(db_file):
        print(f"To test, please first build the vector database using rag_pipeline/rag_retriever_tool.py --build")
    else:
        query = "What is the DPLL algorithm for SAT solving?"
        print(f"Searching for: '{query}' in {db_file}...")
        results = semantic_search(query, db_path=db_file, k=3)
        print(f"\nFound {len(results)} results:")
        for idx, res in enumerate(results):
            print(f"\n[{idx+1}] Score: {res['score']:.4f} | Source: {res['metadata']['file_path']}")
            print(res['content'][:250] + "...")

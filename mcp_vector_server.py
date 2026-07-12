#!/usr/bin/env python
import os
import sys
from mcp.server.fastmcp import FastMCP

# Ensure the project root is in python path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.append(project_root)

from rag_pipeline.semantic_search_tool import semantic_search
from rag_pipeline.context_builder_tool import build_context

# Initialize FastMCP Server
mcp = FastMCP("Capstone VectorDB Server")

@mcp.tool()
def search_vector_db(query: str, domain: str = None, k: int = 5) -> str:
    """
    Performs a semantic search over the Boolean Logic and Code Evaluation knowledge base.
    
    Args:
        query: The search term or question to query.
        domain: Optional domain filter ('boolean_logic' or 'code_evaluation').
        k: Number of relevant chunks to retrieve (default: 5).
    """
    filter_dict = {"domain": domain} if domain else None
    try:
        results = semantic_search(query, k=k, filter_dict=filter_dict)
        if not results:
            return "No relevant context found in the vector database."
        return build_context(results)
    except Exception as e:
        return f"Error executing semantic search: {e}"

@mcp.tool()
def rebuild_vector_db() -> str:
    """
    Rebuilds the vector database by scanning and indexing the knowledge base folder.
    Use this if new reference documents have been added to the knowledge base.
    """
    from rag_pipeline.rag_retriever_tool import build_vector_db
    kb_path = os.path.join(project_root, "knowledge_base")
    db_path = os.path.join(project_root, "vector_db.pkl")
    try:
        build_vector_db(kb_path, db_path)
        return "Vector database rebuilt successfully."
    except Exception as e:
        return f"Error rebuilding vector database: {e}"

if __name__ == "__main__":
    # FastMCP stdio server runs out of the box when invoked directly
    mcp.run()

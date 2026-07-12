#!/usr/bin/env python
import argparse
import sys
import os

# Ensure the root of the project is in path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from rag_pipeline.document_ingestor import load_documents
from rag_pipeline.chunking_tool import chunk_documents
from rag_pipeline.embedding_tool import get_embeddings
from rag_pipeline.vector_store_tool import VectorStore
from rag_pipeline.semantic_search_tool import semantic_search

def build_vector_db(kb_dir: str, db_path: str = "vector_db.pkl"):
    """
    Builds the vector database by scanning the knowledge base directory,
    chunking documents, embedding them, and saving to disk.
    """
    print(f"1. Ingesting documents from: {kb_dir}")
    documents = load_documents(kb_dir)
    if not documents:
        print("No documents found. Aborting build.")
        return
        
    print(f"2. Chunking {len(documents)} documents...")
    chunks = chunk_documents(documents)
    print(f"Created {len(chunks)} chunks.")
    
    print(f"3. Generating embeddings for {len(chunks)} chunks via local Ollama (nomic-embed-text)...")
    texts_to_embed = [f"search_document: {c['content']}" for c in chunks]
    try:
        embeddings = get_embeddings(texts_to_embed)
    except Exception as e:
        print(f"Error generating embeddings: {e}")
        print("Aborting database build.")
        return
        
    print("4. Saving chunks and embeddings to vector store...")
    db = VectorStore(db_path)
    db.chunks = []
    db.embeddings = []
    db.add_documents(chunks, embeddings)
    db.save()
    print("Database build completed successfully.")

def run_query(query: str, db_path: str = "vector_db.pkl", k: int = 5, domain: str = None):
    """
    Runs a query and prints the formatted matches.
    """
    filter_dict = {"domain": domain} if domain else None
    results = semantic_search(query, db_path=db_path, k=k, filter_dict=filter_dict)
    
    print(f"\nSearch results for: '{query}'")
    if domain:
        print(f"Filter: domain = {domain}")
    print("=" * 80)
    
    if not results:
        print("No matches found.")
        return
        
    for idx, res in enumerate(results):
        meta = res["metadata"]
        print(f"Match #{idx+1} | Score: {res['score']:.4f} | Path: {meta['file_path']}")
        if "section" in meta:
            print(f"Section: {meta['section']}")
        if "json_key" in meta:
            print(f"JSON Key: {meta['json_key']}")
            if "item_name" in meta:
                print(f"Item Name: {meta['item_name']}")
            elif "item_id" in meta:
                print(f"Item ID: {meta['item_id']}")
        print("-" * 80)
        print(res["content"])
        print("=" * 80)

def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    parser = argparse.ArgumentParser(description="RAG Retriever Tool - Core Orchestrator")
    parser.add_argument("--build", action="store_true", help="Build/rebuild the vector database")
    parser.add_argument("--query", type=str, help="Perform a semantic search query")
    parser.add_argument("--k", type=int, default=5, help="Number of retrieved results (default: 5)")
    parser.add_argument("--domain", type=str, choices=["boolean_logic", "code_evaluation"], help="Filter by domain")
    parser.add_argument("--db", type=str, default="vector_db.pkl", help="Path to database pickle file (default: vector_db.pkl)")
    parser.add_argument("--kb", type=str, default="knowledge_base", help="Path to knowledge base directory (default: knowledge_base)")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive CLI query loop")
    
    args = parser.parse_args()
    
    kb_path = args.kb if os.path.isabs(args.kb) else os.path.join(project_root, args.kb)
    db_path = args.db if os.path.isabs(args.db) else os.path.join(project_root, args.db)

    if args.build:
        build_vector_db(kb_path, db_path)
    elif args.query:
        run_query(args.query, db_path=db_path, k=args.k, domain=args.domain)
    elif args.interactive:
        print("Starting RAG Retriever Interactive Mode.")
        print(f"Database: {db_path}")
        print("Type 'exit' or 'quit' to exit.\n")
        while True:
            try:
                query = input("\nEnter query > ").strip()
                if not query:
                    continue
                if query.lower() in ["exit", "quit"]:
                    break
                run_query(query, db_path=db_path, k=args.k, domain=args.domain)
            except KeyboardInterrupt:
                print("\nExiting interactive mode.")
                break
            except Exception as e:
                print(f"Error executing query: {e}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

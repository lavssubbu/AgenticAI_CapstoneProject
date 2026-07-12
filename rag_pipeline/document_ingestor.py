#!/usr/bin/env python
import os
import json

def load_documents(kb_directory: str) -> list[dict]:
    """
    Recursively scans the given directory for .md and .json files.
    Loads their content and builds metadata.
    """
    documents = []
    
    if not os.path.exists(kb_directory):
        print(f"Warning: Directory {kb_directory} does not exist.")
        return documents

    for root, dirs, files in os.walk(kb_directory):
        for file in files:
            file_path = os.path.join(root, file)
            rel_path = os.path.relpath(file_path, kb_directory).replace('\\', '/')
            
            file_lower = file.lower()
            if file_lower.endswith('.md'):
                file_type = 'markdown'
            elif file_lower.endswith('.json'):
                file_type = 'json'
            else:
                continue
                
            domain = "unknown"
            if "boolean_logic" in rel_path:
                domain = "boolean_logic"
            elif "code_evaluation" in rel_path:
                domain = "code_evaluation"
                
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                documents.append({
                    "content": content,
                    "metadata": {
                        "file_path": rel_path,
                        "file_name": file,
                        "domain": domain,
                        "file_type": file_type
                    }
                })
            except Exception as e:
                print(f"Error reading file {file_path}: {e}")
                
    return documents

if __name__ == "__main__":
    kb_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "knowledge_base")
    print(f"Scanning: {kb_path}")
    docs = load_documents(kb_path)
    print(f"Successfully loaded {len(docs)} documents.")

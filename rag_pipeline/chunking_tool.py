#!/usr/bin/env python
import json
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter

def format_json_item(key: str, item: dict) -> str:
    """Formats a JSON dictionary item into a readable text chunk."""
    lines = [f"JSON Category: {key}"]
    for k, v in item.items():
        if isinstance(v, (list, dict)):
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
        else:
            lines.append(f"{k}: {v}")
    return "\n".join(lines)

def chunk_json_content(content: str, metadata: dict) -> list[dict]:
    """
    Chunks a JSON document by parsing it and extracting logical records.
    """
    chunks = []
    try:
        data = json.loads(content)
    except Exception as e:
        print(f"Error parsing JSON for chunking in {metadata.get('file_path')}: {e}")
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
        split_texts = text_splitter.split_text(content)
        for i, text in enumerate(split_texts):
            chunk_meta = metadata.copy()
            chunk_meta["chunk_id"] = f"{metadata['file_path']}_chunk_{i}"
            chunks.append({"content": text, "metadata": chunk_meta})
        return chunks

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list) and all(isinstance(x, dict) for x in value if x is not None):
                for idx, item in enumerate(value):
                    chunk_text = format_json_item(key, item)
                    chunk_meta = metadata.copy()
                    chunk_meta["chunk_id"] = f"{metadata['file_path']}_{key}_{idx}"
                    chunk_meta["json_key"] = key
                    for id_field in ["id", "name", "language", "algorithm", "category"]:
                        if id_field in item:
                            chunk_meta[f"item_{id_field}"] = item[id_field]
                    chunks.append({"content": chunk_text, "metadata": chunk_meta})
            elif isinstance(value, dict):
                for sub_key, sub_value in value.items():
                    chunk_text = f"JSON Category: {key} -> {sub_key}\n"
                    if isinstance(sub_value, (dict, list)):
                        chunk_text += json.dumps(sub_value, indent=2, ensure_ascii=False)
                    else:
                        chunk_text += str(sub_value)
                        
                    chunk_meta = metadata.copy()
                    chunk_meta["chunk_id"] = f"{metadata['file_path']}_{key}_{sub_key}"
                    chunk_meta["json_key"] = key
                    chunk_meta["json_sub_key"] = sub_key
                    chunks.append({"content": chunk_text, "metadata": chunk_meta})
            else:
                chunk_text = f"JSON Category: {key}\n{json.dumps(value, indent=2, ensure_ascii=False)}"
                chunk_meta = metadata.copy()
                chunk_meta["chunk_id"] = f"{metadata['file_path']}_{key}"
                chunk_meta["json_key"] = key
                chunks.append({"content": chunk_text, "metadata": chunk_meta})
    elif isinstance(data, list) and all(isinstance(x, dict) for x in data if x is not None):
        for idx, item in enumerate(data):
            chunk_text = format_json_item("root", item)
            chunk_meta = metadata.copy()
            chunk_meta["chunk_id"] = f"{metadata['file_path']}_item_{idx}"
            for id_field in ["id", "name", "language", "algorithm", "category"]:
                if id_field in item:
                    chunk_meta[f"item_{id_field}"] = item[id_field]
            chunks.append({"content": chunk_text, "metadata": chunk_meta})
    else:
        chunk_text = json.dumps(data, indent=2, ensure_ascii=False)
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
        split_texts = text_splitter.split_text(chunk_text)
        for i, text in enumerate(split_texts):
            chunk_meta = metadata.copy()
            chunk_meta["chunk_id"] = f"{metadata['file_path']}_chunk_{i}"
            chunks.append({"content": text, "metadata": chunk_meta})
            
    return chunks

def chunk_markdown_content(content: str, metadata: dict) -> list[dict]:
    """
    Chunks a markdown document using Langchain's RecursiveCharacterTextSplitter.
    """
    chunks = []
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n## ", "\n### ", "\n#### ", "\n\n", "\n", " ", ""]
    )
    split_texts = text_splitter.split_text(content)
    
    for i, text in enumerate(split_texts):
        section = None
        for line in text.split('\n'):
            if line.startswith('#'):
                section = line.lstrip('#').strip()
                break
                
        chunk_meta = metadata.copy()
        chunk_meta["chunk_id"] = f"{metadata['file_path']}_chunk_{i}"
        if section:
            chunk_meta["section"] = section
            
        chunks.append({
            "content": text,
            "metadata": chunk_meta
        })
        
    return chunks

def chunk_documents(documents: list[dict]) -> list[dict]:
    """
    Processes a list of ingested documents and splits them into chunks.
    """
    all_chunks = []
    for doc in documents:
        content = doc["content"]
        metadata = doc["metadata"]
        
        if metadata["file_type"] == "markdown":
            chunks = chunk_markdown_content(content, metadata)
        elif metadata["file_type"] == "json":
            chunks = chunk_json_content(content, metadata)
        else:
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
            split_texts = text_splitter.split_text(content)
            chunks = []
            for i, text in enumerate(split_texts):
                chunk_meta = metadata.copy()
                chunk_meta["chunk_id"] = f"{metadata['file_path']}_chunk_{i}"
                chunks.append({"content": text, "metadata": chunk_meta})
                
        all_chunks.extend(chunks)
    return all_chunks

if __name__ == "__main__":
    import sys
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    # Update import to absolute package format
    from rag_pipeline.document_ingestor import load_documents
    
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    kb_path = os.path.join(project_root, "knowledge_base")
    print(f"Loading documents from: {kb_path}")
    docs = load_documents(kb_path)
    print(f"Loaded {len(docs)} documents. Chunking them...")
    chunks = chunk_documents(docs)
    print(f"Created {len(chunks)} total chunks.")

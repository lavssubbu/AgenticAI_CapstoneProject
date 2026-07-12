#!/usr/bin/env python
import sys

def estimate_tokens(text: str) -> int:
    """
    Estimates token count of a text string.
    Rule of thumb: 1 token is approximately 4 characters.
    """
    return len(text) // 4

def build_context(retrieved_chunks: list[dict], max_tokens: int = 3000) -> str:
    """
    Formats a list of retrieved chunks into a clean context prompt block,
    respecting a maximum token budget (estimated by characters).
    """
    if not retrieved_chunks:
        return "No relevant context found in the knowledge base."
        
    sorted_chunks = sorted(retrieved_chunks, key=lambda x: x.get("score", 0.0), reverse=True)
    
    context_blocks = []
    current_tokens = 0
    
    for idx, chunk in enumerate(sorted_chunks):
        content = chunk["content"]
        meta = chunk["metadata"]
        score = chunk.get("score", 0.0)
        
        file_path = meta.get("file_path", "unknown")
        
        header_parts = [f"Source File: {file_path}"]
        if "section" in meta:
            header_parts.append(f"Section: {meta['section']}")
        elif "json_key" in meta:
            header_parts.append(f"Category: {meta['json_key']}")
            if "item_name" in meta:
                header_parts.append(f"Item: {meta['item_name']}")
            elif "item_id" in meta:
                header_parts.append(f"Item ID: {meta['item_id']}")
                
        header_parts.append(f"Relevance Score: {score:.4f}")
        header = " | ".join(header_parts)
        
        block = f"--- START CONTEXT BLOCK #{idx+1} ({header}) ---\n{content}\n--- END CONTEXT BLOCK #{idx+1} ---"
        
        block_tokens = estimate_tokens(block)
        
        if idx > 0 and current_tokens + block_tokens > max_tokens:
            break
            
        context_blocks.append(block)
        current_tokens += block_tokens
        
    return "\n\n".join(context_blocks)

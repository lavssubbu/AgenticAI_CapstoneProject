#!/usr/bin/env python
import os
import sys
import json
import ollama

# Add project root to sys.path to allow imports of RAG tools
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from rag_pipeline.semantic_search_tool import semantic_search
from rag_pipeline.context_builder_tool import build_context

class BaseAgent:
    """
    A foundational agent class that integrates RAG knowledge retrieval and Ollama LLM execution.
    """
    def __init__(self, model: str = "llama3.2", db_path: str = "vector_db.pkl"):
        self.model = model
        self.db_path = db_path
        # Resolve DB path relative to project root if it is relative
        if not os.path.isabs(self.db_path):
            self.db_path = os.path.join(project_root, self.db_path)

    def retrieve_context(self, query: str, domain: str = None, k: int = 4, max_tokens: int = 3000) -> str:
        """
        Queries the RAG vector store and returns a formatted context string.
        """
        filter_dict = {"domain": domain} if domain else None
        # Retrieve relevant chunks
        chunks = semantic_search(query, db_path=self.db_path, k=k, filter_dict=filter_dict)
        # Build prompt context
        context = build_context(chunks, max_tokens=max_tokens)
        return context

    def call_llm(self, system_prompt: str, user_prompt: str, format_json: bool = False) -> str:
        """
        Invokes the local Ollama LLM with system and user prompts.
        """
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        try:
            # If format_json is true, use Ollama's format='json' parameter
            format_opt = "json" if format_json else None
            response = ollama.chat(
                model=self.model,
                messages=messages,
                format=format_opt
            )
            return response["message"]["content"]
        except Exception as e:
            print(f"Error calling Ollama model {self.model}: {e}")
            raise e

    def call_llm_json(self, system_prompt: str, user_prompt: str) -> dict:
        """
        Calls the LLM and guarantees a parsed JSON dictionary response.
        Includes cleaning logic for code block formatting if needed.
        """
        response_text = self.call_llm(system_prompt, user_prompt, format_json=True)
        
        # Strip Markdown code blocks if Ollama wrapped the JSON in them
        cleaned_text = response_text.strip()
        if cleaned_text.startswith("```"):
            # Find the first newline
            first_newline = cleaned_text.find("\n")
            if first_newline != -1:
                cleaned_text = cleaned_text[first_newline:].strip()
            if cleaned_text.endswith("```"):
                cleaned_text = cleaned_text[:-3].strip()
                
        try:
            return json.loads(cleaned_text)
        except json.JSONDecodeError as e:
            print(f"Failed to parse JSON response: {e}")
            print(f"Raw response: {response_text}")
            # Try to recover by searching for { and }
            try:
                start_idx = cleaned_text.find("{")
                end_idx = cleaned_text.rfind("}")
                if start_idx != -1 and end_idx != -1:
                    recovered_json = cleaned_text[start_idx:end_idx+1]
                    return json.loads(recovered_json)
            except Exception as recover_err:
                print(f"Recovery failed: {recover_err}")
            raise e

if __name__ == "__main__":
    # Test base agent
    agent = BaseAgent()
    print("BaseAgent initialized. Testing context retrieval...")
    context = agent.retrieve_context("DPLL algorithm", domain="boolean_logic", k=2)
    print(f"Retrieved context length: {len(context)} characters.")
    print("Testing LLM call...")
    resp = agent.call_llm("You are a helpful assistant.", "What is 2 + 2?")
    print(f"LLM Response: {resp.strip()}")

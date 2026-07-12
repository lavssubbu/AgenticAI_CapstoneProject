#!/usr/bin/env python
import time
import ollama

def get_embedding(text: str, model: str = "nomic-embed-text") -> list[float]:
    """
    Generates a vector embedding for a single text string using local Ollama.
    """
    if not text.strip():
        return [0.0] * 768
        
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = ollama.embeddings(model=model, prompt=text)
            if "embedding" in response:
                return response["embedding"]
            else:
                raise ValueError("Embedding key not found in Ollama response.")
        except Exception as e:
            if attempt == max_retries - 1:
                print(f"Error generating embedding after {max_retries} attempts: {e}")
                raise e
            time.sleep(1.0 * (attempt + 1))

def get_embeddings(texts: list[str], model: str = "nomic-embed-text") -> list[list[float]]:
    """
    Generates vector embeddings for a list of text strings.
    """
    embeddings = []
    total = len(texts)
    for idx, text in enumerate(texts):
        if idx > 0 and idx % 50 == 0:
            print(f"Embedded {idx}/{total} chunks...")
        emb = get_embedding(text, model=model)
        embeddings.append(emb)
    return embeddings

if __name__ == "__main__":
    test_text = "Boolean logic uses operators like AND, OR, and NOT."
    emb = get_embedding(test_text)
    print(f"Dimensions: {len(emb)}")

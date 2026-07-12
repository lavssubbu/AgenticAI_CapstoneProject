#!/usr/bin/env python
import os
import pickle
import numpy as np

class VectorStore:
    def __init__(self, db_path: str = "vector_db.pkl"):
        self.db_path = db_path
        self.chunks = []       # List of dictionaries: {"content": str, "metadata": dict}
        self.embeddings = []   # List of lists of floats: vector representations

    def add_documents(self, chunks: list[dict], embeddings: list[list[float]]):
        """
        Adds text chunks and their corresponding embeddings to the vector store.
        """
        if len(chunks) != len(embeddings):
            raise ValueError(f"Mismatch: got {len(chunks)} chunks and {len(embeddings)} embeddings.")
        self.chunks.extend(chunks)
        self.embeddings.extend(embeddings)

    def save(self):
        """
        Serializes and saves the database to the specified path.
        """
        db_dir = os.path.dirname(os.path.abspath(self.db_path))
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)
            
        with open(self.db_path, "wb") as f:
            pickle.dump({
                "chunks": self.chunks,
                "embeddings": self.embeddings
            }, f)
        print(f"Saved {len(self.chunks)} items to vector database at: {self.db_path}")

    def load(self) -> bool:
        """
        Loads the database from the specified path. Returns True if successful, False otherwise.
        """
        if not os.path.exists(self.db_path):
            print(f"Database file not found at {self.db_path}. Starting with empty vector store.")
            self.chunks = []
            self.embeddings = []
            return False
            
        try:
            with open(self.db_path, "rb") as f:
                data = pickle.load(f)
                self.chunks = data.get("chunks", [])
                self.embeddings = data.get("embeddings", [])
            print(f"Loaded {len(self.chunks)} items from vector database at: {self.db_path}")
            return True
        except Exception as e:
            print(f"Error loading vector database: {e}")
            self.chunks = []
            self.embeddings = []
            return False

    def similarity_search(self, query_vector: list[float], k: int = 5, filter_dict: dict = None) -> list[dict]:
        """
        Performs a cosine similarity search over stored vectors.
        Optionally filters results by metadata matches.
        """
        if not self.chunks or not self.embeddings:
            return []

        # Convert to numpy arrays for speed
        embs_arr = np.array(self.embeddings, dtype=np.float32)  # shape: (N, D)
        q_arr = np.array(query_vector, dtype=np.float32)        # shape: (D,)

        # Compute norms
        emb_norms = np.linalg.norm(embs_arr, axis=1)            # shape: (N,)
        q_norm = np.linalg.norm(q_arr)

        # Avoid division by zero
        emb_norms = np.where(emb_norms == 0, 1e-10, emb_norms)
        q_norm = q_norm if q_norm != 0 else 1e-10

        # Cosine similarity formula: dot_product / (norm_a * norm_b)
        dot_products = np.dot(embs_arr, q_arr)                 # shape: (N,)
        similarities = dot_products / (emb_norms * q_norm)

        # Filter indices by metadata if filter_dict is provided
        indices = list(range(len(self.chunks)))
        if filter_dict:
            filtered_indices = []
            for idx in indices:
                chunk = self.chunks[idx]
                match = True
                for fk, fv in filter_dict.items():
                    if chunk.get("metadata", {}).get(fk) != fv:
                        match = False
                        break
                if match:
                    filtered_indices.append(idx)
            
            if not filtered_indices:
                return []
                
            indices = filtered_indices
            similarities = similarities[indices]

        # Get top k results
        top_k_indices = np.argsort(similarities)[::-1][:k]
        
        results = []
        for idx in top_k_indices:
            chunk_idx = indices[idx]
            score = float(similarities[idx])
            
            res_chunk = {
                "content": self.chunks[chunk_idx]["content"],
                "metadata": self.chunks[chunk_idx]["metadata"].copy(),
                "score": score
            }
            results.append(res_chunk)
            
        return results

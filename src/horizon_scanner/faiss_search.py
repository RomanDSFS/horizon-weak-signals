# src/horizon_scanner/faiss_search.py
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

class FaissSearch:
    def __init__(self, index_path, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = faiss.read_index(index_path)
        self.dimension = self.index.d
        self.model_name = model_name

    def encode(self, text_list):
        return np.array(self.model.encode(text_list, show_progress_bar=False), dtype="float32")

    def search(self, query, k=5):
        query_vec = self.encode([query])
        scores, ids = self.index.search(query_vec, k)
        return ids[0].tolist(), scores[0].tolist()

if __name__ == "__main__":
    # Example usage
    import sys
    if len(sys.argv) < 3:
        print("Usage: python faiss_search.py <index_path> <query>")
        sys.exit(1)
    path, query = sys.argv[1], " ".join(sys.argv[2:])
    fs = FaissSearch(path)
    ids, scores = fs.search(query)
    print(list(zip(ids, scores)))

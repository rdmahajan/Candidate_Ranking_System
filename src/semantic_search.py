from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


class SemanticRetriever:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def build_index(self, candidate_texts):
        vectors = self.model.encode(candidate_texts, show_progress_bar=True, convert_to_numpy=True)
        vectors = vectors.astype("float32")
        index = faiss.IndexFlatL2(vectors.shape[1])
        index.add(vectors)
        return index, vectors

    def search(self, job_description, candidate_texts, top_k=500):
        index, _ = self.build_index(candidate_texts)
        jd_vector = self.model.encode([job_description], convert_to_numpy=True)
        jd_vector = jd_vector.astype("float32")
        distances, indices = index.search(jd_vector, min(top_k, len(candidate_texts)))
        results = []
        max_distance = (max(distances[0]) if len(distances[0]) > 0 else 1)
        for idx, distance in zip(indices[0], distances[0]):
            similarity = (1 - (distance / (max_distance + 1e-6)))
            results.append((int(idx), float(similarity * 100)))
        return results
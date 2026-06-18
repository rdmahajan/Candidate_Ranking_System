import re

class JDParser:
    def parse(self, jd_text):
        text = jd_text.lower()
        skills = [
            "python",
            "retrieval",
            "ranking",
            "embeddings",
            "vector database",
            "pinecone",
            "qdrant",
            "weaviate",
            "milvus",
            "faiss",
            "llm",
            "rag",
            "ndcg",
            "mrr",
            "map",
            "ab testing",
            "evaluation"
        ]
        found = []
        for skill in skills:
            if skill in text:
                found.append(skill)
        return {"must_have": found}
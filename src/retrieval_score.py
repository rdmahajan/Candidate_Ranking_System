RETRIEVAL_WEIGHTS = {
    # Core Retrieval / Search
    "retrieval": 12,
    "search": 8,
    "semantic search": 15,
    "vector search": 15,
    "hybrid search": 18,
    "ranking": 15,
    "re ranking": 15,
    "reranking": 15,
    "matching": 10,
    "recommendation": 10,
    "recommender": 10,

    # Embeddings
    "embedding": 12,
    "embeddings": 12,
    "sentence transformer": 15,
    "sentence transformers": 15,
    "bge": 12,
    "e5": 12,

    # Vector Databases
    "faiss": 20,
    "pinecone": 20,
    "qdrant": 20,
    "weaviate": 20,
    "milvus": 20,
    "chroma": 15,

    # Search Engines
    "elasticsearch": 15,
    "opensearch": 15,
    "bm25": 15,

    # Ranking Evaluation
    "ndcg": 20,
    "mrr": 20,
    "map": 20,
    "precision@k": 15,
    "recall@k": 15,
    "ab testing": 15,
    "a/b testing": 15,
    "evaluation framework": 15,
    "offline evaluation": 15,

    # Learning To Rank
    "learning to rank": 20,
    "ltr": 15,
    "xgboost ranking": 20,

    # Modern AI Retrieval
    "rag": 18,
    "retrieval augmented generation": 18,
    "llm reranking": 18,
    "cross encoder": 18,

    # Production Signals
    "production": 8,
    "deployed": 8,
    "real users": 8,
    "scalable": 8,
    "latency": 8,
    "inference": 8
}

def build_candidate_text(candidate):
    """
    Build searchable candidate text from all useful sections.
    """
    text_parts = []
    profile = candidate.get("profile", {})
    text_parts.append(profile.get("headline", ""))
    text_parts.append(profile.get("summary", ""))
    text_parts.append(profile.get("current_title", ""))
    for job in candidate.get("career_history", []):
        text_parts.append(job.get("title", ""))
        text_parts.append(job.get("description", ""))

    for skill in candidate.get("skills", []):
        text_parts.append(skill.get("name", ""))

    for cert in candidate.get("certifications", []):
        text_parts.append(cert.get("name", ""))
    return " ".join(text_parts).lower()

def retrieval_score(candidate):
    """
    Score candidate based on Retrieval,
    Ranking, Search, Vector DB,
    Evaluation Framework experience.

    Returns score between 0-100.
    """
    text = build_candidate_text(candidate)
    score = 0
    for keyword, weight in RETRIEVAL_WEIGHTS.items():
        if keyword in text:
            score += weight

    # Bonus for multiple vector DBs
    vector_db_count = 0
    for db in [
        "faiss",
        "pinecone",
        "qdrant",
        "weaviate",
        "milvus"
    ]:
        if db in text:
            vector_db_count += 1

    if vector_db_count >= 2:
        score += 10

    if vector_db_count >= 3:
        score += 10

    # Bonus for evaluation knowledge
    evaluation_count = 0
    for metric in [
        "ndcg",
        "mrr",
        "map",
        "ab testing",
        "a/b testing"
    ]:
        if metric in text:
            evaluation_count += 1

    if evaluation_count >= 2:
        score += 10

    # Bonus for Retrieval + Embeddings combo
    if (("retrieval" in text or "search" in text) and ("embedding" in text or "embeddings" in text)):
        score += 10

    # Bonus for RAG experience
    if "rag" in text:
        score += 10
    return min(score, 100)
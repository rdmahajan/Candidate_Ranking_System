import re

class FeatureEngineer:
    def __init__(self):
        self.retrieval_skills = {
            "retrieval": 15,
            "ranking": 15,
            "matching": 10,
            "recommendation": 10,
            "recommender": 10,
            "search": 10,
            "semantic search": 15,
            "vector search": 15,
            "hybrid search": 15,
            "vector": 8,
            "embedding": 10,
            "embeddings": 10,
            "faiss": 20,
            "pinecone": 20,
            "qdrant": 20,
            "weaviate": 20,
            "milvus": 20,
            "elasticsearch": 15,
            "opensearch": 15
        }
        self.evaluation_skills = {
            "ndcg": 15,
            "mrr": 15,
            "map": 15,
            "evaluation": 10,
            "offline evaluation": 15,
            "online evaluation": 15,
            "ab testing": 15,
            "a/b testing": 15,
            "learning to rank": 20,
            "ltr": 15
        }
        self.ml_skills = {
            "machine learning": 8,
            "deep learning": 8,
            "nlp": 10,
            "llm": 12,
            "large language model": 12,
            "rag": 15,
            "transformer": 10,
            "bert": 10,
            "gpt": 10,
            "fine tuning": 12,
            "fine-tuning": 12,
            "lora": 12,
            "qlora": 12,
            "peft": 12,
            "sentence transformer": 15,
            "sentence-transformer": 15
        }
    
    def build_candidate_text(self, candidate):
        text_parts = []
        profile = candidate.get("profile", {})
        text_parts.append(profile.get("headline", ""))
        text_parts.append(profile.get("summary", ""))
        text_parts.append(profile.get("current_title", ""))
        text_parts.append(profile.get("current_company", ""))
        text_parts.append(profile.get("current_industry", ""))
        for job in candidate.get("career_history", []):
            text_parts.append(job.get("title", ""))
            text_parts.append(job.get("description", ""))

        for skill in candidate.get("skills", []):
            text_parts.append(skill.get("name", ""))

        for edu in candidate.get("education", []):
            text_parts.append(edu.get("field_of_study", ""))
            text_parts.append(edu.get("degree", ""))

        for cert in candidate.get("certifications", []):
            text_parts.append(cert.get("name", ""))
        return " ".join(text_parts).lower()

    def keyword_score(self, candidate):
        text = self.build_candidate_text(candidate)
        score = 0
        for keyword, weight in self.retrieval_skills.items():
            if keyword in text:
                score += weight

        for keyword, weight in self.evaluation_skills.items():
            if keyword in text:
                score += weight

        for keyword, weight in self.ml_skills.items():
            if keyword in text:
                score += weight
        return min(score, 100)

    def experience_score(self, candidate):
        years = candidate["profile"].get("years_of_experience", 0)
        if 5 <= years <= 9:
            return 100

        if 4 <= years < 5:
            return 90

        if 9 < years <= 12:
            return 85

        if 3 <= years < 4:
            return 75
        return 50

    def python_score(self, candidate):
        for skill in candidate.get("skills", []):
            if skill.get("name", "").lower() == "python":
                proficiency = skill.get("proficiency", "").lower()
                if proficiency == "expert":
                    return 100

                if proficiency == "advanced":
                    return 90

                if proficiency == "intermediate":
                    return 70

                if proficiency == "beginner":
                    return 40
        return 20

    def ai_title_score(self, candidate):
        score = 0
        ai_titles = [
            "ai engineer",
            "ml engineer",
            "machine learning engineer",
            "data scientist",
            "nlp engineer",
            "research engineer",
            "applied scientist"
        ]
        for job in candidate.get("career_history", []):
            title = job.get("title", "").lower()
            for ai_title in ai_titles:
                if ai_title in title:
                    score += 20
        return min(score, 100)

    def build_feature_score(self, candidate):
        keyword = self.keyword_score(candidate)
        experience = self.experience_score(candidate)
        python = self.python_score(candidate)
        ai_title = self.ai_title_score(candidate)
        final_score = (
            keyword * 0.45 +
            experience * 0.20 +
            python * 0.20 +
            ai_title * 0.15
        )
        return round(final_score, 2)
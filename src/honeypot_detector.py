from datetime import datetime

class HoneypotDetector:
    def __init__(self):
        self.ai_keywords = {
            "machine learning",
            "deep learning",
            "nlp",
            "llm",
            "transformer",
            "bert",
            "gpt",
            "rag",
            "retrieval",
            "ranking",
            "embedding",
            "vector",
            "pinecone",
            "qdrant",
            "weaviate",
            "milvus",
            "faiss",
            "fine tuning",
            "fine-tuning"
        }

    def detect(self, candidate):
        penalty = 0
        profile = candidate.get("profile", {})
        jobs = candidate.get("career_history", [])
        skills = candidate.get("skills", [])
        education = candidate.get("education", [])
        signals = candidate.get("redrob_signals", {})
        current_year = datetime.now().year

        # 1. Experience mismatch
        declared_years = profile.get("years_of_experience", 0)
        total_months = sum(job.get("duration_months", 0) for job in jobs)
        estimated_years = total_months / 12
        diff = abs(declared_years - estimated_years)
        if diff > 5:
            penalty += 30

        elif diff > 3:
            penalty += 15

        # 2. Multiple current jobs
        current_jobs = sum(1 for job in jobs if job.get("is_current", False))
        if current_jobs > 1:
            penalty += 20

        # 3. Skill stuffing
        skill_count = len(skills)
        if skill_count > 80:
            penalty += 25
        elif skill_count > 50:
            penalty += 10

        # 4. Future education year
        for edu in education:
            end_year = edu.get("end_year")
            if end_year and end_year > current_year:
                penalty += 25

        # 5. Impossible education vs experience
        if education:
            latest_grad_year = max(edu.get("end_year", current_year) for edu in education)
            max_possible_exp = current_year - latest_grad_year + 1
            if declared_years > max_possible_exp + 5:
                penalty += 20

        # 6. AI skill inflation & AI skills but no AI work history
        ai_skill_count = 0
        for skill in skills:
            skill_name = (skill.get("name", "").lower().strip())
            if (skill_name in self.ai_keywords or any(kw in skill_name for kw in self.ai_keywords)):
                ai_skill_count += 1
        
        career_text = " ".join(job.get("description", "") for job in jobs).lower()
        ai_work_evidence = any(kw in career_text for kw in self.ai_keywords)
        if ai_skill_count >= 8 and not ai_work_evidence:
            penalty += 20

        # 7. Very low profile completeness
        profile_completeness = signals.get("profile_completeness_score", 100)
        if profile_completeness < 30:
            penalty += 15
        elif profile_completeness < 50:
            penalty += 5

        # 8. Extremely high endorsements & with weak profile
        endorsements = signals.get("endorsements_received", 0)
        if (endorsements > 200 and profile_completeness < 50):
            penalty += 10

        # 9. Suspicious AI seniority
        senior_ai_keywords = [
            "retrieval",
            "ranking",
            "llm",
            "rag",
            "vector search",
            "embeddings"
        ]
        senior_ai_count = sum(1 for kw in senior_ai_keywords if kw in career_text)
        if (declared_years < 2 and senior_ai_count >= 4):
            penalty += 15

        # 10. Dead profile
        try:
            last_active = signals.get("last_active_date")
            if last_active:
                last_active_date = datetime.strptime(last_active, "%Y-%m-%d")
                inactive_days = (datetime.now() - last_active_date).days
                if inactive_days > 365:
                    penalty += 10
        except Exception:
            pass
        return min(penalty, 100)
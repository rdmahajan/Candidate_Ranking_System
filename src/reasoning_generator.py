from datetime import datetime

AI_SKILLS = {
    "python",
    "retrieval",
    "ranking",
    "search",
    "semantic search",
    "vector search",
    "embeddings",
    "faiss",
    "pinecone",
    "qdrant",
    "weaviate",
    "milvus",
    "elasticsearch",
    "opensearch",
    "rag",
    "llm",
    "nlp",
    "bert",
    "gpt",
    "transformers",
    "fine tuning",
    "lora",
    "peft",
    "machine learning",
    "deep learning"
}
IMPORTANT_SIGNALS = [
    "open_to_work_flag",
    "github_activity_score",
    "recruiter_response_rate",
    "interview_completion_rate"
]

class ReasoningGenerator:
    def __init__(self):
        pass

    def _get_top_skills(self, candidate, limit=4):
        skills = []
        for skill in candidate.get("skills", []):
            name = skill.get("name", "").lower()
            if name in AI_SKILLS:
                skills.append((skill["name"], skill.get("endorsements", 0)))

        skills.sort(key=lambda x: x[1], reverse=True)
        return [x[0] for x in skills[:limit]]

    def _get_strengths(self, candidate):
        strengths = []
        years = candidate["profile"].get("years_of_experience", 0)
        if years >= 5:
            strengths.append(f"{years:.1f} years experience")

        signals = candidate.get("redrob_signals", {})
        github = signals.get("github_activity_score", -1)
        if github >= 50:
            strengths.append("strong GitHub activity")

        response_rate = signals.get("recruiter_response_rate", 0)
        if response_rate >= 0.50:
            strengths.append("high recruiter responsiveness")

        interview_rate = signals.get("interview_completion_rate", 0)
        if interview_rate >= 0.70:
            strengths.append("strong interview completion record")

        if signals.get("open_to_work_flag", False):
            strengths.append("actively open to opportunities")
        return strengths

    def _get_concerns(self, candidate):
        concerns = []
        signals = candidate.get("redrob_signals", {})
        notice = signals.get("notice_period_days", 0)
        if notice >= 120:
            concerns.append("long notice period")
        elif notice >= 90:
            concerns.append("moderate notice period")

        github = signals.get("github_activity_score", -1)
        if github == -1:
            concerns.append("limited open-source visibility")

        response_rate = signals.get("recruiter_response_rate", 0)
        if response_rate < 0.20:
            concerns.append("low recruiter response rate")
        return concerns

    def generate(self, candidate):
        profile = candidate["profile"]
        years = profile.get("years_of_experience", 0)
        title = profile.get("current_title", "")
        skills = self._get_top_skills(candidate)
        strengths = self._get_strengths(candidate)
        concerns = self._get_concerns(candidate)
        parts = []

        # Part 1
        sentence1 = (f"{years:.1f} years experience as " f"{title}")
        if skills:
            sentence1 += (f" with expertise in " f"{', '.join(skills[:4])}")

        sentence1 += "."
        parts.append(sentence1)

        # Part 2
        if strengths:
            parts.append("Strengths include " + ", ".join(strengths[:3]) + ".")

        # Part 3
        if concerns:
            parts.append("Considerations: " + ", ".join(concerns[:2]) + ".")

        reasoning = " ".join(parts)
        if len(reasoning) > 300:
            reasoning = reasoning[:300]
        return reasoning
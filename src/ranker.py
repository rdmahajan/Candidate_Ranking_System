class CandidateRanker:
    """
    Final ranking score calculator.

    Weight philosophy:
    - Retrieval/Ranking expertise is the most important signal.
    - Semantic similarity determines JD relevance.
    - Behavioral signals help identify hireable candidates.
    - Feature engineering captures AI/ML depth.
    - Company, stability, location are secondary filters.
    - GitHub rewards active builders.
    - Honeypot penalty removes suspicious profiles.
    """
    def score(
        self,
        semantic_score,
        feature_score,
        behavior_score,
        retrieval_score,
        company_score_value,
        stability_score_value,
        location_score_value,
        github_score_value,
        penalty
    ):
        final_score = (
            semantic_score * 0.25 +        # JD semantic match
            retrieval_score * 0.25 +       # Retrieval / ranking expertise
            feature_score * 0.15 +         # AI/ML feature depth
            behavior_score * 0.15 +        # Recruiter engagement
            github_score_value * 0.05 +    # Open-source activity
            company_score_value * 0.05 +   # Product company background
            stability_score_value * 0.05 + # Job stability
            location_score_value * 0.05    # Location / relocation fit
        )

        # Honeypot / suspicious profile penalty
        final_score -= penalty

        # Keep score bounded
        final_score = max(0, min(100, final_score))
        return round(final_score, 4)
from src.loader import load_candidates, load_job_description
from src.candidate_builder import build_candidate_text
from src.semantic_search import SemanticRetriever
from src.feature_engineering import FeatureEngineer
from src.behavior_score import behavior_score
from src.retrieval_score import retrieval_score
from src.company_score import company_score
from src.stability_score import stability_score
from src.location_score import location_score
from src.github_score import github_score
from src.honeypot_detector import HoneypotDetector
from src.ranker import CandidateRanker
from src.submission_generator import generate_submission
from src.jd_parser import JDParser

# Optional if you create this file later
try:
    from src.reasoning_generator import generate_reasoning
except ImportError:
    generate_reasoning = None

def main():
    print("=" * 60)
    print("REDROB CANDIDATE RANKING SYSTEM")
    print("=" * 60)

    # Load Data
    print("\nLoading candidates...")
    candidates = load_candidates("data/candidates.jsonl")
    print(f"Loaded {len(candidates)} candidates")
    print("\nLoading Job Description...")
    jd_text = load_job_description("data/job_description.docx")

    # Parse JD
    print("\nParsing JD...")
    jd_parser = JDParser()
    jd_features = jd_parser.parse(jd_text)
    print(f"Detected {len(jd_features.get('must_have', []))} " f"important JD skills")

    # Build Candidate Documents
    print("\nBuilding candidate search documents...")
    candidate_texts = [build_candidate_text(candidate) for candidate in candidates]

    # Semantic Retrieval
    print("\nRunning semantic retrieval...")
    retriever = SemanticRetriever()
    semantic_results = retriever.search(jd_text, candidate_texts, top_k=min(500, len(candidate_texts)))
    print(f"Retrieved {len(semantic_results)} " f"candidates for deep ranking")

    # Initialize Components
    engineer = FeatureEngineer()
    detector = HoneypotDetector()
    ranker = CandidateRanker()
    ranked_candidates = []

    # Ranking Loop
    print("\nCalculating candidate scores...")
    for idx, semantic_score in semantic_results:
        candidate = candidates[idx]
        try:
            # Feature Score
            feature_score = engineer.build_feature_score(candidate)

            # Behavioral Score
            behavior = behavior_score(candidate["redrob_signals"])

            # Retrieval / AI Score
            retrieval = retrieval_score(candidate)

            # Company Score
            company = company_score(candidate)

            # Stability Score
            stability = stability_score(candidate)

            # Location Score
            location = location_score(candidate)

            # GitHub Score
            github = github_score(candidate)

            # Honeypot Penalty
            penalty = detector.detect(candidate)

            # Final Score
            final_score = ranker.score(
                semantic_score=semantic_score,
                feature_score=feature_score,
                behavior_score=behavior,
                retrieval_score=retrieval,
                company_score_value=company,
                stability_score_value=stability,
                location_score_value=location,
                github_score_value=github,
                penalty=penalty
            )

            # Reasoning
            if generate_reasoning:
                reasoning = generate_reasoning(candidate)
            else:
                years = candidate["profile"].get("years_of_experience", 0)
                reasoning = (f"{years:.1f} years experience. " f"Relevant AI/ML background with " f"retrieval and ranking alignment.")

            ranked_candidates.append(
                {
                    "candidate_id": candidate["candidate_id"],
                    "score": round(final_score, 4),
                    "reasoning": reasoning
                }
            )
        except Exception as e:
            print(f"Error processing " f"{candidate.get('candidate_id')} : {e}")

    # Sort
    print("\nSorting candidates...")
    ranked_candidates.sort(key=lambda x: x["score"], reverse=True)
    top_candidates = ranked_candidates[:100]
    print(f"Selected Top {len(top_candidates)} candidates")

    # Submission
    print("\nGenerating submission...")
    generate_submission(top_candidates, "outputs/final_submission.csv")
    print("\nSubmission generated successfully!")
    print(f"Total ranked candidates: " f"{len(ranked_candidates)}")
    print(f"Final submission size: " f"{len(top_candidates)}")
    print("=" * 60)

if __name__ == "__main__":
    main()
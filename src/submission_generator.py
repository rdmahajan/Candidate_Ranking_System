import pandas as pd

def generate_submission(ranked_candidates, output_file):
    rows = []
    for rank, item in enumerate(ranked_candidates, start=1):
        rows.append({
            "candidate_id": item["candidate_id"],
            "rank": rank,
            "score": item["score"],
            "reasoning": item["reasoning"]
        })

    df = pd.DataFrame(rows)
    df.to_csv(output_file, index=False)
    print(f"Saved to {output_file}")
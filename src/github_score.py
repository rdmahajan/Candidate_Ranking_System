def github_score(candidate):
    score = candidate["redrob_signals"].get("github_activity_score", -1)
    if score < 0:
        return 0
    return score
def stability_score(candidate):
    jobs = candidate["career_history"]
    if len(jobs) == 0:
        return 0

    avg_months = (sum(j["duration_months"] for j in jobs) / len(jobs))
    if avg_months >= 36:
        return 100

    if avg_months >= 24:
        return 80

    if avg_months >= 18:
        return 60
    return 20
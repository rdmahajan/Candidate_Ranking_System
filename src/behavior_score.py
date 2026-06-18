from datetime import datetime

def normalize(value, max_value):
    """
    Normalize a value to 0-100.
    """
    if value <= 0:
        return 0
    return min((value / max_value) * 100, 100)

def calculate_activity_score(last_active_date):
    """
    Score based on recent platform activity.
    """
    try:
        active_date = datetime.strptime(last_active_date, "%Y-%m-%d")
        days_since_active = (datetime.now() - active_date).days
        if days_since_active <= 7:
            return 10

        if days_since_active <= 30:
            return 8

        if days_since_active <= 90:
            return 5

        if days_since_active <= 180:
            return 2
        return -5
    except Exception:
        return 0

def calculate_notice_period_score(notice_days):
    if notice_days <= 30:
        return 10

    if notice_days <= 60:
        return 5

    if notice_days <= 90:
        return 0

    if notice_days <= 120:
        return -5
    return -10

def calculate_response_time_score(hours):
    if hours <= 12:
        return 5

    if hours <= 24:
        return 4

    if hours <= 48:
        return 2

    if hours <= 72:
        return 1
    return 0

def behavior_score(signals):
    """
    Final behavior score (0-100)

    Uses recruiter engagement, hiring likelihood,
    platform activity, notice period and reliability.
    """
    score = 0
    
    # Recruiter engagement
    score += (signals.get("recruiter_response_rate", 0) * 25)
    score += (signals.get("interview_completion_rate", 0) * 20)
    offer_rate = signals.get("offer_acceptance_rate", -1)
    if offer_rate >= 0:
        score += offer_rate * 10

    # Open to work
    if signals.get("open_to_work_flag", False):
        score += 10

    # Recruiter interest
    score += (normalize(signals.get("saved_by_recruiters_30d", 0), 20) * 0.10)
    score += (normalize(signals.get("search_appearance_30d", 0), 300) * 0.08)
    score += (normalize(signals.get("profile_views_received_30d", 0), 200) * 0.05)

    # GitHub activity
    github_score = signals.get("github_activity_score", -1)
    if github_score > 0:
        score += github_score * 0.10

    # Profile quality
    score += (signals.get("profile_completeness_score", 0) * 0.05)

    # Verification
    if signals.get("verified_email", False):
        score += 2

    if signals.get("verified_phone", False):
        score += 2

    if signals.get("linkedin_connected", False):
        score += 2

    # Response speed
    score += calculate_response_time_score(signals.get("avg_response_time_hours", 999))

    # Recent activity
    score += calculate_activity_score(signals.get("last_active_date", ""))

    # Notice period
    score += calculate_notice_period_score(signals.get("notice_period_days", 90))

    # Relocation bonus
    if signals.get("willing_to_relocate", False):
        score += 3

    # Work mode flexibility
    work_mode = signals.get("preferred_work_mode", "").lower()
    if work_mode == "flexible":
        score += 3
    elif work_mode == "hybrid":
        score += 2

    # Final clamp
    score = max(0, min(score, 100))
    return round(score, 2)
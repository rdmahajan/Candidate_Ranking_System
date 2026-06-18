PREFERRED_CITIES = {"pune", "noida"}
TIER1_CITIES = {
    "mumbai",
    "delhi",
    "new delhi",
    "bangalore",
    "bengaluru",
    "hyderabad",
    "chennai",
    "pune",
    "noida",
    "gurgaon",
    "gurugram"
}

def location_score(candidate):
    """
    Score candidate location fit for Redrob AI JD.

    Factors:
    - Pune / Noida preferred
    - Tier-1 cities preferred
    - Relocation willingness
    - India-based candidates preferred
    - Flexible / Hybrid work mode preferred

    Returns:
        float (0-100)
    """
    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})
    location = profile.get("location", "").lower()
    country = profile.get("country", "").lower()
    score = 40.0  # base score

    # Exact preferred locations
    if any(city in location for city in PREFERRED_CITIES):
        score += 35
        
    # Tier-1 cities
    elif any(city in location for city in TIER1_CITIES):
        score += 20

    # India preference
    if country == "india":
        score += 10

    # Relocation bonus
    if signals.get("willing_to_relocate", False):
        score += 10

    # Work mode preference
    work_mode = signals.get("preferred_work_mode", "").lower()
    if work_mode in {"hybrid", "flexible"}:
        score += 5
    elif work_mode == "remote":
        score += 2
    return round(min(score, 100), 2)
PRODUCT_COMPANIES = {
    "google",
    "amazon",
    "microsoft",
    "meta",
    "atlassian",
    "flipkart",
    "swiggy",
    "zomato",
    "paytm",
    "phonepe",
    "razorpay",
    "ola",
    "uber",
    "airbnb",
    "netflix"
}
SERVICE_COMPANIES = {
    "tcs",
    "infosys",
    "wipro",
    "cognizant",
    "capgemini",
    "accenture",
    "hcl",
    "tech mahindra",
    "mindtree",
    "ltimindtree",
    "mphasis",
    "persistent"
}
AI_COMPANIES = {
    "openai",
    "anthropic",
    "cohere",
    "hugging face",
    "stability ai",
    "perplexity",
    "midjourney"
}

def company_score(candidate):
    """
    Score candidate company background.

    Factors:
    - Product company experience
    - AI company experience
    - Startup exposure
    - Consulting-only penalty
    - Product transition bonus

    Returns:
        score between 0 and 100
    """
    history = candidate.get("career_history", [])
    if not history:
        return 50

    score = 50
    product_count = 0
    service_count = 0
    ai_count = 0
    startup_count = 0
    for job in history:
        company = job.get("company", "").lower().strip()
        company_size = job.get("company_size", "")

        # Product companies
        if company in PRODUCT_COMPANIES:
            score += 12
            product_count += 1

        # AI companies
        if company in AI_COMPANIES:
            score += 20
            ai_count += 1

        # Service companies
        if company in SERVICE_COMPANIES:
            score -= 5
            service_count += 1

        # Startup exposure
        if company_size in {"1-10", "11-50", "51-200"}:
            score += 4
            startup_count += 1

    # Product-focused career bonus
    if product_count >= 2:
        score += 10

    # Strong AI company bonus
    if ai_count >= 1:
        score += 10

    # Startup builder mindset
    if startup_count >= 2:
        score += 6

    # Consulting-only penalty
    if (len(history) >= 2 and service_count == len(history)):
        score -= 20
    # Mostly consulting penalty
    elif service_count >= max(2, len(history) * 0.8):
        score -= 10

    # Services -> Product progression bonus
    if service_count > 0 and product_count > 0:
        score += 8

    # Prevent extreme values
    score = max(0, min(score, 100))
    return round(score, 2)

def company_score(candidate):
    score = 50
    history = candidate.get("career_history", [])
    for job in history:
        company = job.get("company", "").lower()
        if company in PRODUCT_COMPANIES:
            score += 15
            
        if company in SERVICE_COMPANIES:
            score -= 5
    return max(0, min(score, 100))
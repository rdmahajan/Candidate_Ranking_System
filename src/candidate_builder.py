def build_candidate_text(candidate):
    """
    Build a rich text representation of a candidate
    for semantic search and retrieval.

    This text is embedded and indexed by FAISS.
    """
    sections = []

    # Profile
    profile = candidate.get("profile", {})
    sections.extend([
        profile.get("headline", ""),
        profile.get("summary", ""),
        profile.get("current_title", ""),
        profile.get("current_company", ""),
        profile.get("current_industry", ""),
        profile.get("location", ""),
        profile.get("country", "")
    ])

    # Career History
    for job in candidate.get("career_history", []):
        sections.extend([
            job.get("title", ""),
            job.get("company", ""),
            job.get("industry", ""),
            job.get("description", "")
        ])

    # Skills
    for skill in candidate.get("skills", []):
        skill_name = skill.get("name", "")
        proficiency = skill.get("proficiency", "")
        duration = str(skill.get("duration_months", ""))
        sections.append(f"{skill_name} {proficiency} {duration}")

    # Education
    for edu in candidate.get("education", []):
        sections.extend([
            edu.get("institution", ""),
            edu.get("degree", ""),
            edu.get("field_of_study", ""),
            edu.get("tier", "")
        ])

    # Certifications
    for cert in candidate.get("certifications", []):
        sections.extend([cert.get("name", ""), cert.get("issuer", "")])

    # Languages
    for lang in candidate.get("languages", []):
        sections.extend([lang.get("language", ""), lang.get("proficiency", "")])

    # Behavioral Signals
    # (lightweight keywords only)
    signals = candidate.get("redrob_signals", {})
    if signals.get("open_to_work_flag", False):
        sections.append("open to work")

    if signals.get("willing_to_relocate", False):
        sections.append("willing to relocate")

    work_mode = signals.get("preferred_work_mode")
    if work_mode:
        sections.append(work_mode)

    # Cleanup
    text = " ".join(str(item).strip() for item in sections if item is not None and str(item).strip())
    return text.lower()
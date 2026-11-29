def validate_lesson(lesson):
    required_sections = [
        "Learning Objectives",
        "Introduction",
        "Main Content",
        "Examples",
        "Summary"
    ]

    missing_sections = []

    for section in required_sections:
        if section.lower() not in lesson.lower():
            missing_sections.append(section)

    if missing_sections:
        return {
            "valid": False,
            "missing_sections": missing_sections
        }

    return {
        "valid": True,
        "missing_sections": []
    }
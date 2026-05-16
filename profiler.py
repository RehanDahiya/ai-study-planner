"""Profile builder for transforming raw questionnaire answers into clean tags."""


def build_profile(answers):
    """Convert raw answers into a normalized user profile dictionary."""
    answers = answers or {}

    level_raw = answers.get("level")
    if level_raw == "1":
        level = "high_school"
    elif level_raw == "2":
        level = "college"
    elif level_raw in ("high_school", "college"):
        level = level_raw
    else:
        level = "high_school"

    grade_raw = answers.get("grade")
    if level == "college":
        grade = None
    elif grade_raw == "1":
        grade = "9th"
    elif grade_raw == "2":
        grade = "10th"
    elif grade_raw == "3":
        grade = "11th"
    elif grade_raw == "4":
        grade = "12th"
    elif grade_raw in ("9th", "10th", "11th", "12th"):
        grade = grade_raw
    else:
        grade = "11th"

    domain_raw = answers.get("domain")
    if level == "high_school":
        domain = None
    elif domain_raw == "1":
        domain = "computer_science"
    elif domain_raw == "2":
        domain = "engineering"
    elif domain_raw == "3":
        domain = "science"
    elif domain_raw == "4":
        domain = "commerce"
    elif domain_raw == "5":
        domain = "other"
    elif domain_raw in (
        "computer_science",
        "engineering",
        "science",
        "commerce",
        "other",
    ):
        domain = domain_raw
    else:
        domain = "other"

    subject_raw = answers.get("subject")
    if subject_raw == "1":
        subject = "physics" if level == "high_school" else "python"
    elif subject_raw == "2":
        subject = "chemistry" if level == "high_school" else "c++"
    elif subject_raw == "3":
        subject = "biology" if level == "high_school" else "java"
    elif subject_raw == "4":
        subject = "mathematics" if level == "high_school" else "javascript"
    elif subject_raw == "5":
        subject = "english" if level == "high_school" else "data_structures"
    elif isinstance(subject_raw, str) and subject_raw.strip():
        subject = subject_raw.strip().lower().replace(" ", "_")
    else:
        subject = "physics" if level == "high_school" else "python"

    proficiency_raw = answers.get("proficiency")
    if proficiency_raw == "1":
        proficiency = "beginner"
    elif proficiency_raw == "2":
        proficiency = "intermediate"
    elif proficiency_raw == "3":
        proficiency = "advanced"
    else:
        proficiency = "beginner"

    goal_raw = answers.get("goal")
    if goal_raw == "1":
        goal = "exam_score"
    elif goal_raw == "2":
        goal = "deep_understanding"
    elif goal_raw == "3":
        goal = "both"
    else:
        goal = "both"

    time_raw = answers.get("time_available")
    if time_raw == "1":
        time_available = "1_week"
    elif time_raw == "2":
        time_available = "2_weeks"
    elif time_raw == "3":
        time_available = "1_month"
    elif time_raw == "4":
        time_available = "no_deadline"
    else:
        time_available = "1_month"

    hours_raw = answers.get("daily_hours")
    if hours_raw == "1":
        daily_hours = "less_than_1"
    elif hours_raw == "2":
        daily_hours = "1_to_2"
    elif hours_raw == "3":
        daily_hours = "more_than_2"
    else:
        daily_hours = "1_to_2"

    consistency_raw = answers.get("consistency")
    if consistency_raw == "1":
        consistency = "consistent"
    elif consistency_raw == "2":
        consistency = "somewhat_consistent"
    elif consistency_raw == "3":
        consistency = "procrastinator"
    else:
        consistency = "somewhat_consistent"

    style_raw = answers.get("learning_style")
    if style_raw == "1":
        learning_style = "videos"
    elif style_raw == "2":
        learning_style = "reading"
    elif style_raw == "3":
        learning_style = "practice"
    elif style_raw == "4":
        learning_style = "mixed"
    else:
        learning_style = "mixed"

    return {
        "level": level,
        "grade": grade,
        "domain": domain,
        "subject": subject,
        "proficiency": proficiency,
        "goal": goal,
        "time_available": time_available,
        "daily_hours": daily_hours,
        "consistency": consistency,
        "learning_style": learning_style,
    }

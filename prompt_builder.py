"""Builds the final Gemini prompt from a normalized study profile."""


def build_prompt(profile):
    """Return one detailed prompt string for Gemini based on the user profile."""
    profile = profile or {}

    # Read profile fields with safe fallbacks.
    level = profile.get("level") or "high_school"
    grade = profile.get("grade")
    domain = profile.get("domain")
    subject = profile.get("subject") or "general_studies"
    proficiency = profile.get("proficiency") or "beginner"
    goal = profile.get("goal") or "both"
    time_available = profile.get("time_available") or "1_month"
    daily_hours = profile.get("daily_hours") or "1_to_2"
    consistency = profile.get("consistency") or "somewhat_consistent"
    learning_style = profile.get("learning_style") or "mixed"

    # Convert machine tags into readable context text.
    if level == "high_school":
        if grade:
            education_text = f"{grade} grade high school student"
        else:
            education_text = "high school student"
    elif level == "college":
        if domain:
            education_text = f"college student in {domain.replace('_', ' ').title()}"
        else:
            education_text = "college student"
    else:
        education_text = "student"

    subject_text = subject.replace("_", " ").title()

    if proficiency == "beginner":
        proficiency_text = "Beginner"
    elif proficiency == "intermediate":
        proficiency_text = "Intermediate"
    elif proficiency == "advanced":
        proficiency_text = "Advanced"
    else:
        proficiency_text = "Beginner"

    if goal == "exam_score":
        goal_text = "Score high in exams"
    elif goal == "deep_understanding":
        goal_text = "Understand concepts deeply"
    elif goal == "both":
        goal_text = "Score high in exams AND build deep understanding"
    else:
        goal_text = "Score high in exams AND build deep understanding"

    if time_available == "1_week":
        time_text = "1 week until exam/deadline"
    elif time_available == "2_weeks":
        time_text = "2 weeks until exam/deadline"
    elif time_available == "1_month":
        time_text = "1 month until exam/deadline"
    elif time_available == "no_deadline":
        time_text = "No deadline, just learning"
    else:
        time_text = "1 month until exam/deadline"

    if daily_hours == "less_than_1":
        daily_hours_text = "Less than 1 hour per day"
    elif daily_hours == "1_to_2":
        daily_hours_text = "1 to 2 hours per day"
    elif daily_hours == "more_than_2":
        daily_hours_text = "More than 2 hours per day"
    else:
        daily_hours_text = "1 to 2 hours per day"

    if consistency == "procrastinator":
        consistency_text = "Tends to procrastinate"
    elif consistency == "somewhat_consistent":
        consistency_text = "Somewhat consistent"
    elif consistency == "consistent":
        consistency_text = "Very consistent"
    else:
        consistency_text = "Somewhat consistent"

    if learning_style == "videos":
        learning_style_text = "Watching videos"
        style_instruction = "If learning style is videos, prioritize YouTube resources first."
    elif learning_style == "reading":
        learning_style_text = "Reading and taking notes"
        style_instruction = "If learning style is reading, prioritize books and written guides first."
    elif learning_style == "practice":
        learning_style_text = "Solving practice problems"
        style_instruction = (
            "If learning style is problems, prioritize practice websites such as past papers, "
            "LeetCode, and brilliant.org first."
        )
    elif learning_style == "mixed":
        learning_style_text = "Mixed - combination of all"
        style_instruction = "Use a balanced mix of videos, reading resources, and practice platforms."
    else:
        learning_style_text = "Mixed - combination of all"
        style_instruction = "Use a balanced mix of videos, reading resources, and practice platforms."

    # SECTION 1 - STUDENT CONTEXT
    section_1 = (
        "SECTION 1 - STUDENT CONTEXT\n"
        "You are an expert study planner and educational mentor. I am going to give you a student profile "
        "and I need you to generate a highly personalized study plan for them.\n\n"
        "Student profile:\n"
        f"- Education: {education_text}\n"
        f"- Subject: {subject_text}\n"
        f"- Current level: {proficiency_text}\n"
        f"- Goal: {goal_text}\n"
        f"- Available time: {time_text}\n"
        f"- Daily study time: {daily_hours_text}\n"
        f"- Study habit: {consistency_text}\n"
        f"- Learns best by: {learning_style_text}"
    )

    # SECTION 2 - RESOURCE INSTRUCTIONS
    section_2 = (
        "SECTION 2 - RESOURCE INSTRUCTIONS\n"
        "Recommend REAL, SPECIFIC resources only (no generic advice).\n"
        "Resources must match subject, education level, goal, and learning style.\n"
        "\n"
        "BEGINNER RESOURCES:\n"
        "- List 3 to 4 real, specific resources (exact YouTube channel names, exact book titles, exact website names).\n"
        "- For each resource, state exactly which concepts to study from it and in what order.\n"
        "- Example format: 1. Khan Academy (khanacademy.org) - Start with: Atomic Structure -> then Chemical Bonding -> then Periodic Table\n"
        "\n"
        "INTERMEDIATE RESOURCES:\n"
        "- List 2 to 3 real, specific resources.\n"
        "- State which concepts to cover from each.\n"
        "- Only move here after beginner is complete.\n"
        "\n"
        "ADVANCED RESOURCES:\n"
        "- List 2 real, specific resources.\n"
        "- State which concepts to cover.\n"
        "- Only for students pushing for top marks or deep mastery.\n"
        "\n"
        f"{style_instruction}"
    )

    # SECTION 3 - STUDY PLAN INSTRUCTIONS
    if time_available == "1_week":
        time_instruction = (
            "This student has 1 week.\n"
            "Generate exactly 2 sample day plans.\n"
            "Day 1 and Day 2 only.\n"
            "Each day must have:\n"
            "- Time slots\n"
            "- Exact topic to study\n"
            "- Exact resource to use\n"
            "Then say: alternate between these two day plans for the full 7 days."
        )
    elif time_available == "2_weeks":
        time_instruction = (
            "This student has 2 weeks.\n"
            "Generate exactly 2 sample day plans.\n"
            "Day A and Day B.\n"
            "Each day must have:\n"
            "- Time slots\n"
            "- Exact topic to study\n"
            "- Exact resource to use\n"
            "Then say: alternate between Day A and Day B for the full 14 days."
        )
    elif time_available == "1_month":
        time_instruction = (
            "This student has 1 month.\n"
            "Generate exactly 3 sample day plans.\n"
            "Day A, Day B, and Day C.\n"
            "Each day must have:\n"
            "- Time slots\n"
            "- Exact topic to study\n"
            "- Exact resource to use\n"
            "Then say: rotate between Day A, Day B, Day C for the full month.\n"
            "Progress topics week by week as follows:\n"
            "Week 1 -> beginner topics\n"
            "Week 2 -> intermediate topics\n"
            "Week 3 -> advanced topics\n"
            "Week 4 -> revision and practice"
        )
    elif time_available == "no_deadline":
        time_instruction = (
            "This student has no deadline.\n"
            "Generate exactly 2 sample day plans.\n"
            "Day A and Day B.\n"
            "Each day must have:\n"
            "- Time slots\n"
            "- Exact topic to study\n"
            "- Exact resource to use\n"
            "Then say: alternate between these two at a comfortable pace week by week."
        )
    else:
        time_instruction = (
            "This student has 1 month.\n"
            "Generate exactly 3 sample day plans.\n"
            "Day A, Day B, and Day C.\n"
            "Each day must have:\n"
            "- Time slots\n"
            "- Exact topic to study\n"
            "- Exact resource to use\n"
            "Then say: rotate between Day A, Day B, Day C for the full month.\n"
            "Progress topics week by week as follows:\n"
            "Week 1 -> beginner topics\n"
            "Week 2 -> intermediate topics\n"
            "Week 3 -> advanced topics\n"
            "Week 4 -> revision and practice"
        )

    section_3 = "SECTION 3 - STUDY PLAN INSTRUCTIONS\n" + time_instruction

    # SECTION 4 - BEHAVIORAL ADAPTATION
    if consistency == "procrastinator":
        behavior_instruction = (
            "This student procrastinates. Include short focused sessions of 25 minutes with 5 minute breaks "
            "(Pomodoro). Start each day with the easiest task to build momentum. Add a daily micro-goal so "
            "progress feels visible."
        )
    elif consistency == "somewhat_consistent":
        behavior_instruction = (
            "This student is somewhat consistent. Suggest they track completed topics with a simple checklist. "
            "Recommend a fixed study time each day to build habit."
        )
    elif consistency == "consistent":
        behavior_instruction = (
            "This student is consistent. Give them a slightly more aggressive plan. They can handle longer "
            "sessions and more topics per day."
        )
    else:
        behavior_instruction = (
            "This student is somewhat consistent. Suggest they track completed topics with a simple checklist. "
            "Recommend a fixed study time each day to build habit."
        )

    section_4 = "SECTION 4 - BEHAVIORAL ADAPTATION\n" + behavior_instruction

    # SECTION 5 - CLOSING INSTRUCTION TO GEMINI
    section_5 = (
        "SECTION 5 - CLOSING INSTRUCTION TO GEMINI\n"
        "Format your response as follows:\n"
        "1. RESOURCES - split into Beginner, Intermediate, Advanced sections\n"
        "2. WEEK 1 DAY BY DAY PLAN - with time slots\n"
        "3. PROGRESSION SUMMARY - what to do after Week 1\n"
        "4. FINAL TIPS - 3 short personalized tips for this specific student\n\n"
        "Be specific. Use real resource names.\n"
        "Do not give generic advice.\n"
        "This student is counting on an actionable, personalized plan."
    )

    return "\n\n".join([section_1, section_2, section_3, section_4, section_5])

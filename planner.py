# pip install google-generativeai
"""Gemini integration for generating the final study plan text."""

import os


def _extract_profile_value(prompt, label, default_value):
    """Extract a profile line value from the built prompt text."""
    marker = f"- {label}:"
    for line in prompt.splitlines():
        if line.strip().startswith(marker):
            value = line.split(":", 1)[1].strip()
            return value if value else default_value
    return default_value


def _build_mock_plan(prompt):
    """Return a realistic mock plan for UI preview when API is unavailable."""
    subject = _extract_profile_value(prompt, "Subject", "Your Subject")
    level = _extract_profile_value(prompt, "Current level", "Beginner")
    daily_time = _extract_profile_value(prompt, "Daily study time", "1 to 2 hours per day")
    style = _extract_profile_value(prompt, "Learns best by", "Mixed")

    return (
        "PREVIEW MODE: Mock plan generated locally (Gemini not used)\n\n"
        "1. RESOURCES\n"
        "Beginner:\n"
        f"- Khan Academy ({subject} fundamentals)\n"
        f"- CrashCourse (video overview for {subject})\n"
        "- NCERT/official textbook chapters in sequence\n"
        "Intermediate:\n"
        f"- Practice worksheets and topic-wise quizzes for {subject}\n"
        "- PYQs / past papers with timed attempts\n"
        "Advanced:\n"
        f"- High-difficulty mixed problem sets in {subject}\n"
        "- Mock tests + error-log revision\n\n"
        "2. WEEK 1 DAY BY DAY PLAN\n"
        f"- Day A ({daily_time}): 40 min concept + 30 min examples + 20 min recap\n"
        f"- Day B ({daily_time}): 30 min revision + 40 min practice + 20 min mistake review\n"
        f"- Day C ({daily_time}): 30 min weak-topic fix + 40 min mixed questions + 20 min summary notes\n\n"
        "3. PROGRESSION SUMMARY\n"
        f"- Start at {level} topics, then move to medium difficulty.\n"
        "- Week 2: Increase practice intensity and include timed sets.\n"
        "- Week 3: Add advanced problem blocks and mock tests.\n"
        "- Week 4: Full revision cycle + targeted weak-area drilling.\n\n"
        "4. FINAL TIPS\n"
        f"- Learning style focus: {style}\n"
        "- Track daily completion with a small checklist.\n"
        "- End each session with 3 key takeaways."
    )


def generate_plan(prompt):
    """Send the prompt to Gemini and return the generated study plan text."""
    # Validate prompt input early for cleaner failures.
    if not isinstance(prompt, str) or not prompt.strip():
        return "Error: Prompt is empty or invalid. Cannot generate a study plan."

    # Read API key from environment variable.
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        # Preview fallback: allow full app demo even without Gemini credentials.
        return _build_mock_plan(prompt)

    try:
        import google.generativeai as genai
    except ModuleNotFoundError:
        return "Error: Missing dependency 'google-generativeai'. Install it and try again."

    # Configure Gemini with provided API key.
    genai.configure(api_key=api_key)

    # Try primary model first, then fallback for compatibility across accounts/regions.
    model_names = ["gemini-2.0-flash", "gemini-1.5-flash"]
    failures = []

    for model_name in model_names:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)

            # Primary text extraction path.
            response_text = getattr(response, "text", None)
            if isinstance(response_text, str) and response_text.strip():
                return response_text

            # Secondary extraction path if SDK doesn't populate .text directly.
            candidates = getattr(response, "candidates", None) or []
            for candidate in candidates:
                content = getattr(candidate, "content", None)
                parts = getattr(content, "parts", None) or []
                part_texts = []
                for part in parts:
                    text = getattr(part, "text", None)
                    if isinstance(text, str) and text.strip():
                        part_texts.append(text.strip())
                if part_texts:
                    return "\n\n".join(part_texts)

            failures.append(f"{model_name}: Empty response text")
        except Exception as exc:
            failures.append(f"{model_name}: {str(exc)}")

    # Return concise API detail so deployment debugging is actionable.
    debug_detail = " | ".join(failures[:2]) if failures else "Unknown API failure"
    return f"Gemini API error: {debug_detail}"

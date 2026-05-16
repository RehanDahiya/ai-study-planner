"""LLM integration for generating the final study plan text."""

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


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


def _call_groq(prompt, api_key):
    """Call Groq chat completions API and return generated text."""
    api_key = (api_key or "").strip().strip('"').strip("'")
    url = "https://api.groq.com/openai/v1/chat/completions"
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": "You are a precise and practical study-planning assistant.",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
    }
    body = json.dumps(payload).encode("utf-8")

    request = Request(
        url=url,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "AI-Study-Planner/1.0",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=60) as response:
            raw_text = response.read().decode("utf-8")
    except HTTPError as exc:
        try:
            error_body = exc.read().decode("utf-8")
        except Exception:
            error_body = ""
        if exc.code == 403 and "1010" in (error_body or ""):
            return (
                "Groq API error 403 (1010): Access denied by provider edge security. "
                "Please verify key validity, account permissions, and try another provider "
                "network/project key if this persists."
            )
        return f"Groq API error {exc.code}: {error_body or str(exc)}"
    except URLError as exc:
        return f"Groq API network error: {str(exc)}"
    except Exception as exc:
        return f"Groq API error: {str(exc)}"

    try:
        data = json.loads(raw_text)
        choices = data.get("choices") or []
        if not choices:
            return "Groq API error: No choices returned."

        message = choices[0].get("message") or {}
        content = message.get("content")
        if isinstance(content, str) and content.strip():
            return content.strip()
        return "Groq API error: Empty response content."
    except Exception as exc:
        return f"Groq API parse error: {str(exc)}"


def generate_plan(prompt):
    """Send the prompt to an available model provider and return study plan text."""
    # Validate prompt input early for cleaner failures.
    if not isinstance(prompt, str) or not prompt.strip():
        return "Error: Prompt is empty or invalid. Cannot generate a study plan."

    # Priority 1: Groq key (new provider requested).
    groq_api_key = os.environ.get("GROQ_API_KEY")
    if groq_api_key:
        return _call_groq(prompt, groq_api_key)

    # Optional fallback: legacy Gemini key path, if set.
    gemini_api_key = os.environ.get("GEMINI_API_KEY")
    if gemini_api_key:
        return "Error: GEMINI_API_KEY is set, but this build is configured for GROQ_API_KEY first."

    # Preview fallback: allow full app demo even without LLM credentials.
    return _build_mock_plan(prompt)

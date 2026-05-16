"""Streamlit web app for generating personalized AI study plans."""

import os
import streamlit as st
from profiler import build_profile
from prompt_builder import build_prompt
from planner import generate_plan


# Configure the Streamlit page before rendering any UI.
st.set_page_config(
    page_title="AI Study Planner",
    page_icon="📚",
    layout="centered",
)

# Ensure planner can read API keys from Streamlit Cloud secrets.
for key_name in ("GROQ_API_KEY", "GEMINI_API_KEY"):
    if key_name not in os.environ:
        try:
            secret_key = st.secrets.get(key_name)
            if secret_key:
                os.environ[key_name] = secret_key
        except Exception:
            # If secrets are not configured yet, planner fallback logic will handle it.
            pass

# Custom styling for a polished single-page app experience.
st.markdown(
    """
<style>
  .stApp {
    background-color: #ffffff;
  }
  .block-container {
    padding: 2rem;
    max-width: 700px;
  }
  .stButton > button {
    background-color: #6C63FF;
    color: white;
    border-radius: 50px;
    padding: 0.6rem 2rem;
    font-size: 1rem;
    font-weight: 600;
    border: none;
    transition: 0.3s;
    width: 100%;
  }
  .stButton > button:hover {
    background-color: #574fd6;
    transform: scale(1.02);
  }
  .stSelectbox > div > div {
    border-radius: 15px;
    border: 2px solid #6C63FF;
  }
  h1 {
    color: #6C63FF;
    font-size: 2.5rem;
    font-weight: 800;
    text-align: center;
  }
  h3 {
    color: #333333;
    font-weight: 600;
  }
  .plan-box {
    background-color: #f4f3ff;
    border-radius: 20px;
    padding: 2rem;
    border-left: 5px solid #6C63FF;
  }
</style>
""",
    unsafe_allow_html=True,
)

# Session-state driven page routing and data persistence.
if "page" not in st.session_state:
    st.session_state.page = 0
if "profile" not in st.session_state:
    st.session_state.profile = None
if "plan" not in st.session_state:
    st.session_state.plan = None


# PAGE 0 - WELCOME
if st.session_state.page == 0:
    st.title("📚 AI Study Planner")
    st.subheader("Your personalized study plan in 2 minutes")
    st.write("")
    st.write(
        "Answer a few quick questions and get a fully personalized "
        "study plan with real resources tailored to you."
    )
    st.write("")

    if st.button("Get Started →"):
        st.session_state.page = 1
        st.rerun()


# PAGE 1 - QUESTIONS
elif st.session_state.page == 1:
    st.title("Tell us about yourself")
    st.write("")

    select_option = "Select an option"

    level = st.selectbox(
        "What is your education level?",
        [select_option, "High School", "College"],
        index=0,
    )

    grade = None
    domain = None
    subject = select_option

    if level == "High School":
        grade = st.selectbox(
            "Which grade are you in?",
            [select_option, "9th", "10th", "11th", "12th"],
            index=0,
        )
    elif level == "College":
        domain = st.selectbox(
            "What is your field of study?",
            [select_option, "Computer Science", "Engineering", "Science", "Commerce", "Other"],
            index=0,
        )

    if level == "High School":
        subject = st.selectbox(
            "Which subject do you want a plan for?",
            [select_option, "Physics", "Chemistry", "Biology", "Mathematics", "English"],
            index=0,
        )
    elif level == "College":
        subject = st.selectbox(
            "Which subject do you want a plan for?",
            [select_option, "Python", "C++", "Java", "JavaScript", "Data Structures"],
            index=0,
        )
    else:
        st.selectbox(
            "Which subject do you want a plan for?",
            [select_option],
            index=0,
            disabled=True,
            key="subject_disabled",
        )

    proficiency = st.selectbox(
        "What is your current level?",
        [
            select_option,
            "Beginner - just starting out",
            "Intermediate - know the basics",
            "Advanced - need deeper understanding",
        ],
        index=0,
    )

    goal = st.selectbox(
        "What is your main goal?",
        [select_option, "Score high in exams", "Understand concepts deeply", "Both"],
        index=0,
    )

    time_available = st.selectbox(
        "How much time do you have?",
        [select_option, "1 week", "2 weeks", "1 month", "No deadline"],
        index=0,
    )

    daily_hours = st.selectbox(
        "How many hours can you study per day?",
        [select_option, "Less than 1 hour", "1 to 2 hours", "More than 2 hours"],
        index=0,
    )

    consistency = st.selectbox(
        "How would you describe your study habit?",
        [select_option, "Very consistent", "Somewhat consistent", "I procrastinate a lot"],
        index=0,
    )

    learning_style = st.selectbox(
        "How do you learn best?",
        [
            select_option,
            "Watching videos",
            "Reading and taking notes",
            "Solving practice problems",
            "Mixed",
        ],
        index=0,
    )

    st.write("")

    if st.button("Generate My Study Plan 🚀"):
        missing_selection = (
            level == select_option
            or subject == select_option
            or proficiency == select_option
            or goal == select_option
            or time_available == select_option
            or daily_hours == select_option
            or consistency == select_option
            or learning_style == select_option
            or (level == "High School" and grade == select_option)
            or (level == "College" and domain == select_option)
        )

        if missing_selection:
            st.error("Please select an option for every question before generating your plan.")
            st.stop()

        # Convert UI selections into normalized answer tags.
        answers = {
            "level": "high_school" if level == "High School" else "college",
            "grade": grade if grade else None,
            "domain": domain.lower().replace(" ", "_") if domain else None,
            "subject": subject.lower().replace(" ", "_"),
            "proficiency": (
                "beginner"
                if "Beginner" in proficiency
                else "intermediate"
                if "Intermediate" in proficiency
                else "advanced"
            ),
            "goal": (
                "exam_score"
                if "exams" in goal
                else "deep_understanding"
                if "deeply" in goal
                else "both"
            ),
            "time_available": (
                "1_week"
                if "1 week" in time_available
                else "2_weeks"
                if "2 weeks" in time_available
                else "1_month"
                if "month" in time_available
                else "no_deadline"
            ),
            "daily_hours": (
                "less_than_1"
                if "Less" in daily_hours
                else "1_to_2"
                if "1 to 2" in daily_hours
                else "more_than_2"
            ),
            "consistency": (
                "consistent"
                if "Very" in consistency
                else "somewhat_consistent"
                if "Somewhat" in consistency
                else "procrastinator"
            ),
            "learning_style": (
                "videos"
                if "videos" in learning_style
                else "reading"
                if "notes" in learning_style
                else "practice"
                if "problems" in learning_style
                else "mixed"
            ),
        }

        profile = build_profile(answers)
        st.session_state.profile = profile
        st.session_state.page = 2
        st.rerun()


# PAGE 2 - LOADING
elif st.session_state.page == 2:
    st.title("Building your plan...")
    st.write("Hang tight. This takes a few seconds.")

    with st.spinner("Talking to Gemini AI..."):
        prompt = build_prompt(st.session_state.profile)
        plan = generate_plan(prompt)

        # If planner returns nothing, surface a friendly message.
        if not isinstance(plan, str) or not plan.strip():
            st.session_state.plan = (
                "We could not generate a plan right now. "
                "Please verify GEMINI_API_KEY and try again."
            )
        else:
            st.session_state.plan = plan

        st.session_state.page = 3
        st.rerun()


# PAGE 3 - RESULTS
elif st.session_state.page == 3:
    st.title("📋 Your Study Plan")
    st.write("---")
    st.markdown(
        f'<div class="plan-box">{st.session_state.plan}</div>',
        unsafe_allow_html=True,
    )
    st.write("---")

    if st.button("Start Over 🔄"):
        st.session_state.page = 0
        st.session_state.profile = None
        st.session_state.plan = None
        st.rerun()

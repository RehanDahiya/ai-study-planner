"""CLI questionnaire for collecting one-shot study planner inputs."""


def _ask_menu(prompt, options):
    """Display a numbered menu and return the selected option number as a string."""
    while True:
        print(f"\n{prompt}")
        for index, label in enumerate(options, start=1):
            print(f"{index}. {label}")

        choice = input("Enter your choice: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return choice

        print("Invalid choice. Please enter a valid option number.")


def ask_questions():
    """Ask all study-planner questions and return raw answers."""
    answers = {
        "level": None,
        "grade": None,
        "domain": None,
        "subject": None,
        "proficiency": None,
        "goal": None,
        "time_available": None,
        "daily_hours": None,
        "consistency": None,
        "learning_style": None,
    }

    # Q1
    level_choice = _ask_menu(
        "What is your education level?",
        ["High school", "College"],
    )
    answers["level"] = "high_school" if level_choice == "1" else "college"

    # Q2a / Q2b (conditional)
    if answers["level"] == "high_school":
        grade_choice = _ask_menu(
            "Which grade are you in?",
            ["9th grade", "10th grade", "11th grade", "12th grade"],
        )
        grade_map = {
            "1": "9th",
            "2": "10th",
            "3": "11th",
            "4": "12th",
        }
        answers["grade"] = grade_map.get(grade_choice)
        answers["domain"] = None

        # Q3 for high school
        subject_choice = _ask_menu(
            "Which subject do you want to focus on?",
            ["Physics", "Chemistry", "Biology", "Mathematics", "English"],
        )
        subject_map_high_school = {
            "1": "physics",
            "2": "chemistry",
            "3": "biology",
            "4": "mathematics",
            "5": "english",
        }
        answers["subject"] = subject_map_high_school.get(subject_choice)

    else:
        domain_choice = _ask_menu(
            "What is your field of study?",
            ["Computer Science", "Engineering", "Science", "Commerce", "Other"],
        )
        domain_map = {
            "1": "computer_science",
            "2": "engineering",
            "3": "science",
            "4": "commerce",
            "5": "other",
        }
        answers["domain"] = domain_map.get(domain_choice)
        answers["grade"] = None

        # Q3 for college
        subject_choice = _ask_menu(
            "Which subject do you want to focus on?",
            ["Python", "C++", "Java", "JavaScript", "Data Structures"],
        )
        subject_map_college = {
            "1": "python",
            "2": "c++",
            "3": "java",
            "4": "javascript",
            "5": "data_structures",
        }
        answers["subject"] = subject_map_college.get(subject_choice)

    # Q4
    answers["proficiency"] = _ask_menu(
        "What is your current level in this subject?",
        [
            "Beginner - just starting out",
            "Intermediate - know the basics",
            "Advanced - need deeper understanding",
        ],
    )

    # Q5
    answers["goal"] = _ask_menu(
        "What is your main goal?",
        ["Score high in exams", "Understand concepts deeply", "Both"],
    )

    # Q6
    answers["time_available"] = _ask_menu(
        "How much time do you have?",
        ["1 week", "2 weeks", "1 month", "No deadline, just learning"],
    )

    # Q7
    answers["daily_hours"] = _ask_menu(
        "How many hours can you study per day?",
        ["Less than 1 hour", "1 to 2 hours", "More than 2 hours"],
    )

    # Q8
    answers["consistency"] = _ask_menu(
        "How would you describe your study habit?",
        [
            "Very consistent - I stick to plans",
            "Somewhat consistent - I try but drift",
            "I procrastinate a lot",
        ],
    )

    # Q9
    answers["learning_style"] = _ask_menu(
        "How do you learn best?",
        [
            "Watching videos",
            "Reading and taking notes",
            "Solving practice problems",
            "Mixed - combination of all",
        ],
    )

    return answers

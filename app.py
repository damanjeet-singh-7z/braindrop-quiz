import time
import sys

QUESTIONS = {
    "Science": [
        {
            "question": "What planet is known as the Red Planet?",
            "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
            "answer": "B"
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["A) WO", "B) HO2", "C) H2O", "D) W2O"],
            "answer": "C"
        },
        {
            "question": "How many bones are in the adult human body?",
            "options": ["A) 186", "B) 206", "C) 226", "D) 246"],
            "answer": "B"
        }
    ],
    "Geography": [
        {
            "question": "What is the capital of Australia?",
            "options": ["A) Sydney", "B) Melbourne", "C) Canberra", "D) Brisbane"],
            "answer": "C"
        },
        {
            "question": "Which is the longest river in the world?",
            "options": ["A) Amazon", "B) Yangtze", "C) Mississippi", "D) Nile"],
            "answer": "D"
        },
        {
            "question": "How many continents are there on Earth?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        }
    ],
    "General Knowledge": [
        {
            "question": "How many days are in a leap year?",
            "options": ["A) 364", "B) 365", "C) 366", "D) 367"],
            "answer": "C"
        },
        {
            "question": "Which language has the most native speakers in the world?",
            "options": ["A) English", "B) Spanish", "C) Hindi", "D) Mandarin Chinese"],
            "answer": "D"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A) Atlantic", "B) Indian", "C) Arctic", "D) Pacific"],
            "answer": "D"
        }
    ]
}

TIME_LIMIT = 10  # seconds per question
PASS_SCORE = 60  # percentage needed to pass


def print_banner():
    print("=" * 50)
    print("         🧠  Welcome to BrainDrop Quiz!  🧠")
    print("=" * 50)
    print("  Test your knowledge across 3 categories.")
    print(f"  You have {TIME_LIMIT} seconds per question.")
    print(f"  Score {PASS_SCORE}% or more to PASS.\n")


def choose_category():
    categories = list(QUESTIONS.keys())
    print("Choose a category:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat}")
    print()

    while True:
        try:
            choice = int(input("Enter category number: "))
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            print(f"Please enter a number between 1 and {len(categories)}.")
        except ValueError:
            print("Invalid input. Enter a number.")


def ask_question(q_data, q_number, total):
    print(f"\nQuestion {q_number}/{total}: {q_data['question']}")
    for option in q_data["options"]:
        print(f"  {option}")
    print()

    start = time.time()
    try:
        answer = input(f"Your answer (A/B/C/D) — {TIME_LIMIT}s: ").strip().upper()
        elapsed = time.time() - start

        if elapsed > TIME_LIMIT:
            print("⏰ Time's up! Moving on...")
            return False, True  # wrong, timed out

        if answer == q_data["answer"]:
            print("✅ Correct!")
            return True, False
        else:
            print(f"❌ Wrong! The answer was {q_data['answer']}.")
            return False, False

    except (EOFError, KeyboardInterrupt):
        # Non-interactive mode (CI/testing) — auto-answer
        print("[Non-interactive mode: skipping input]")
        return False, False


def run_quiz(category):
    questions = QUESTIONS[category]
    total = len(questions)
    score = 0
    timeouts = 0

    print(f"\n--- Category: {category} | {total} Questions ---")

    for i, q in enumerate(questions, 1):
        correct, timed_out = ask_question(q, i, total)
        if correct:
            score += 1
        if timed_out:
            timeouts += 1

    return score, total, timeouts


def show_results(score, total, timeouts, category):
    percentage = (score / total) * 100
    passed = percentage >= PASS_SCORE

    print("\n" + "=" * 50)
    print("              📊  RESULTS")
    print("=" * 50)
    print(f"  Category  : {category}")
    print(f"  Score     : {score}/{total} ({percentage:.0f}%)")
    print(f"  Timeouts  : {timeouts}")
    print(f"  Status    : {'🎉 PASS' if passed else '💀 FAIL'}")
    print("=" * 50)

    if passed:
        print("\n  Great job! You clearly know your stuff. 🏆")
    else:
        print("\n  Better luck next time! Keep studying. 📚")

    return percentage


def main():
    print_banner()
    category = choose_category()
    score, total, timeouts = run_quiz(category)
    show_results(score, total, timeouts, category)


if __name__ == "__main__":
    main()

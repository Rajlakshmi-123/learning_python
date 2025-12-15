def run_quiz(questions):
    """
    Run a quiz with the given questions
    questions = list of dictionaries with question, options, and answer
    """
    score = 0
    total_questions = len(questions)

    print("🎯 Quiz Time! 🎯")
    print("=" * 40)
    print(f"Total Questions: {total_questions}\n")

    # Go through each question
    for i, q in enumerate(questions, 1):
        print(f"Question {i}: {q['question']}")

        # Show all the options
        for option in q['options']:
            print(f"  {option}")

        # Get user's answer
        user_answer = input("Your answer (A/B/C/D): ").upper()

        # Check if correct
        if user_answer == q['answer']:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The answer was {q['answer']}\n")

    # Show final score
    print("=" * 40)
    print(f"🎊 Quiz Complete! 🎊")
    print(f"Your Score: {score}/{total_questions}")

    # Calculate percentage
    percentage = (score / total_questions) * 100
    print(f"Percentage: {percentage:.1f}%")

    # Give a rating
    if percentage >= 90:
        print("Rating: Outstanding! 🌟")
    elif percentage >= 70:
        print("Rating: Great job! 😊")
    elif percentage >= 50:
        print("Rating: Good effort! 👍")
    else:
        print("Rating: Keep practicing! 💪")


# Our quiz questions
quiz_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
        "answer": "B"
    },
    {
        "question": "What is 5 + 7?",
        "options": ["A) 10", "B) 11", "C) 12", "D) 13"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "How many continents are there?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "answer": "C"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A) Atlantic", "B) Indian", "C) Arctic", "D) Pacific"],
        "answer": "D"
    }
]

# Run the quiz!
run_quiz(quiz_questions)
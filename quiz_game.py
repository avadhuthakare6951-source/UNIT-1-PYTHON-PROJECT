"""
Python Pioneer Interactive Quiz Application
Unit 1 - Python Programming Fundamentals and Computational Thinking
Trainer Implementation Project

A terminal-based interactive Python Trivia Game that tests foundational knowledge of:
    - History and Evolution of Python
    - Features and Benefits of Python
    - Basic Syntax, Data Types, Operators, and Control Flow
"""


def display_welcome():
    """Display the welcome banner and game instructions."""
    print("\n" + "=" * 55)
    print("       WELCOME TO THE PYTHON PIONEER QUIZ")
    print("=" * 55)
    print("Instructions:")
    print("1. Answer each multiple-choice question by typing A, B, C, or D.")
    print("2. Each correct answer awards 1 point.")
    print("3. At the end of the quiz, view your final score and rating.")
    print("4. You can replay the quiz as many times as you wish.")
    print("=" * 55)


def get_questions():
    """Return a list of dictionaries representing the quiz questions."""
    return [
        {
            "question": "1. Who created the Python programming language and released it in 1991?",
            "options": [
                "A. Dennis Ritchie",
                "B. Guido van Rossum",
                "C. James Gosling",
                "D. Bjarne Stroustrup",
            ],
            "answer": "B",
        },
        {
            "question": "2. What was the name of the BBC comedy show that inspired Python's name?",
            "options": [
                "A. Monty Python's Flying Circus",
                "B. Python Comedy Hour",
                "C. The British Sketch Show",
                "D. Flying Serpents",
            ],
            "answer": "A",
        },
        {
            "question": "3. Which of the following best describes how Python code is executed?",
            "options": [
                "A. Purely assembly-linked binary",
                "B. Hardware-specific machine code only",
                "C. Interpreted and dynamically typed",
                "D. Static macro-preprocessed",
            ],
            "answer": "C",
        },
        {
            "question": "4. Which symbol is used to write a single-line comment in Python?",
            "options": [
                "A. //",
                "B. /*",
                "C. --",
                "D. #",
            ],
            "answer": "D",
        },
        {
            "question": "5. Which built-in function is used to read text input from the user?",
            "options": [
                "A. scan()",
                "B. input()",
                "C. read()",
                "D. get()",
            ],
            "answer": "B",
        },
        {
            "question": "6. What is the data type of the value returned by input() in Python 3?",
            "options": [
                "A. int",
                "B. bool",
                "C. str",
                "D. float",
            ],
            "answer": "C",
        },
        {
            "question": "7. Which operator is used to check equality between two values in Python?",
            "options": [
                "A. =",
                "B. ==",
                "C. !=",
                "D. :=",
            ],
            "answer": "B",
        },
        {
            "question": "8. How does Python define code blocks for loops and conditional statements?",
            "options": [
                "A. Curly braces { }",
                "B. BEGIN and END keywords",
                "C. Indentation (whitespace)",
                "D. Semicolons ;",
            ],
            "answer": "C",
        },
    ]


def evaluate_performance(player_name, score, total_questions):
    """Display the final score summary and custom feedback message."""
    percentage = (score / total_questions) * 100
    print("\n" + "=" * 55)
    print(f"QUIZ COMPLETE — PLAYER: {player_name.upper()}")
    print(f"Final Score: {score} / {total_questions} ({percentage:.1f}%)")

    if score >= 7:
        print("Feedback: Excellent job! You are a true Python Pioneer.")
    elif score >= 4:
        print("Feedback: Good effort! Review a few basics to reach mastery.")
    else:
        print("Feedback: You need more practice. Keep exploring Python fundamentals!")
    print("=" * 55)


def run_quiz_session(player_name):
    """Run a single full round of the Python Pioneer Quiz."""
    score = 0
    questions = get_questions()
    total_questions = len(questions)

    for item in questions:
        print("\n" + item["question"])
        for opt in item["options"]:
            print(f"   {opt}")

        while True:
            user_ans = input("Your answer (A/B/C/D): ").strip().upper()
            if user_ans in ("A", "B", "C", "D"):
                break
            print("Invalid input. Please enter A, B, C, or D.")

        if user_ans == item["answer"]:
            score += 1
            print("Correct!")
        else:
            print(f"Incorrect. The right answer was {item['answer']}.")

    evaluate_performance(player_name, score, total_questions)


def main():
    """Main entry point containing the continuous replay while loop."""
    display_welcome()
    player_name = input("\nEnter your name to begin: ").strip()
    if not player_name:
        player_name = "Python Learner"

    print(f"Hello, {player_name}! Let's begin the Python Pioneer Quiz.")

    while True:
        run_quiz_session(player_name)

        while True:
            play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
            if play_again in ("yes", "no"):
                break
            print("Invalid choice. Please type 'yes' or 'no'.")

        if play_again == "no":
            print(f"\nThank you for playing, {player_name}! Goodbye!")
            break
        else:
            print(f"\nResetting score to 0. Starting a new round for {player_name}...")


if __name__ == "__main__":
    main()

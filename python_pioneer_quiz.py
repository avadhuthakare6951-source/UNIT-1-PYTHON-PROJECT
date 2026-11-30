# Project Title: The "Python Pioneer" Interactive Application
# Name: Avadhut Shivaji Thakare
# PRN: 2126UMLM1174
# Objective: To build a text-based interactive program that synthesizes foundational Python concepts
# ranging from basic syntax to control flow.

print("=========================================")
print("           PYTHON PIONEER QUIZ           ")
print("=========================================")

name = input("Enter your name: ")
print("\nHello,", name + "!")
print("Welcome to the Python Pioneer Quiz!")
print("Answer each question by entering A, B, C, or D.")
print("Let's begin!\n")

while True:
    score = 0

    # Question 1
    print("Q1. Which function is used to take input from the user?")
    print("A. print()")
    print("B. input()")
    print("C. scan()")
    print("D. get()")
    answer = input("Your answer: ").strip().lower()
    if answer == "b":
        print("Correct!")
        score += 1
    elif answer in ["a", "c", "d"]:
        print("Incorrect. The right answer was B.")
    else:
        print("Invalid answer. The right answer was B.")

    # Question 2
    print("\nQ2. Which of the following is an integer?")
    print("A. 10")
    print("B. 10.5")
    print("C. '10'")
    print("D. True")
    answer = input("Your answer: ").strip().lower()
    if answer == "a":
        print("Correct!")
        score += 1
    elif answer in ["b", "c", "d"]:
        print("Incorrect. The right answer was A.")
    else:
        print("Invalid answer. The right answer was A.")

    # Question 3
    print("\nQ3. Which operator is used for division in Python?")
    print("A. *")
    print("B. +")
    print("C. /")
    print("D. -")
    answer = input("Your answer: ").strip().lower()
    if answer == "c":
        print("Correct!")
        score += 1
    elif answer in ["a", "b", "d"]:
        print("Incorrect. The right answer was C.")
    else:
        print("Invalid answer. The right answer was C.")

    # Question 4
    print("\nQ4. Which keyword is used to create a loop that continues while a condition is true?")
    print("A. for")
    print("B. while")
    print("C. repeat")
    print("D. loop")
    answer = input("Your answer: ").strip().lower()
    if answer == "b":
        print("Correct!")
        score += 1
    elif answer in ["a", "c", "d"]:
        print("Incorrect. The right answer was B.")
    else:
        print("Invalid answer. The right answer was B.")

    # Question 5
    print("\nQ5. Which collection is used to store multiple items in an ordered way?")
    print("A. List")
    print("B. Set")
    print("C. Dictionary")
    print("D. Boolean")
    answer = input("Your answer: ").strip().lower()
    if answer == "a":
        print("Correct!")
        score += 1
    elif answer in ["b", "c", "d"]:
        print("Incorrect. The right answer was A.")
    else:
        print("Invalid answer. The right answer was A.")

    # Question 6
    print("\nQ6. Which keyword is used to define a function?")
    print("A. function")
    print("B. fun")
    print("C. def")
    print("D. define")
    answer = input("Your answer: ").strip().lower()
    if answer == "c":
        print("Correct!")
        score += 1
    elif answer in ["a", "b", "d"]:
        print("Incorrect. The right answer was C.")
    else:
        print("Invalid answer. The right answer was C.")

    # Question 7
    print("\nQ7. Which symbol is used to write a single-line comment in Python?")
    print("A. //")
    print("B. #")
    print("C. /*")
    print("D. --")
    answer = input("Your answer: ").strip().lower()
    if answer == "b":
        print("Correct!")
        score += 1
    elif answer in ["a", "c", "d"]:
        print("Incorrect. The right answer was B.")
    else:
        print("Invalid answer. The right answer was B.")

    # Final Score Display
    print("\n=========================================")
    print("Quiz completed,", name + "!")
    print("Your score:", score, "/ 7")
    print("=========================================")

    # Custom message based on score
    if score == 7:
        print("Excellent job! You are a Python Pioneer!")
    elif score >= 4:
        print("Good effort! Keep practicing Python.")
    else:
        print("You need more practice. Keep learning!")

    # Replay Prompt
    play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if play_again == "yes":
        print("\nStarting a new game...\n")
        score = 0
    elif play_again == "no":
        print("\nThank you for playing the Python Pioneer Quiz!")
        print("Goodbye,", name + "!")
        break
    else:
        print("\nInvalid choice. Game ended.")
        break

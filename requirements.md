# 2. Software Requirement Specification (SRS)

## 2.1 Functional Requirements
1. The system shall display a welcome banner and clear game instructions upon startup.
2. The system shall prompt for and store the user's name as a string (`str`).
3. The system shall initialize an integer `score` variable to `0` at the start of every quiz round.
4. The system shall present multiple-choice questions (options A, B, C, D) sequentially and evaluate user input using comparison operators (`==`, `in`) and `if/elif/else` statements.
5. The system shall provide immediate feedback (`Correct!` or `Incorrect. The right answer was ...`) and increment `score` using `+= 1` for each right answer.
6. The system shall display the final score, percentage, and performance tier message at the end of the quiz, then prompt `"Would you like to play again? (yes/no)"` inside a continuous `while` loop until the user chooses `"no"`.

## 2.2 Non-Functional Requirements
- **Ease of use:** Clear A/B/C/D and yes/no prompts requiring no prior technical experience.
- **Reliability:** Input validation loops prevent crashes or skipped questions on invalid entries.
- **Accuracy:** Score arithmetic and final percentage calculations must remain exact across replays.
- **Simplicity:** Clean terminal-based interface using standard Python 3 built-in functions.
- **Maintainability:** Modular design separating welcome display, question bank, session execution, and score evaluation into dedicated functions.

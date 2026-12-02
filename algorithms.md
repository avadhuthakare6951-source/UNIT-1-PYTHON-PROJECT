# 3. Algorithm Design

## 3.1 Display Welcome and Capture Player Name
1. Start
2. Print the welcome header and game instructions
3. Prompt the user to enter their name and trim whitespace
4. If the entered name is empty, assign default name `"Python Learner"`
5. Display a personalized greeting message
6. Stop

## 3.2 Run Quiz Session & Evaluate Answers
1. Start
2. Initialize `score = 0` and load the list of questions
3. For each question in the question bank:
   - Display the question text and options A, B, C, D
   - Loop until the user enters a valid option (`A`, `B`, `C`, or `D`, case-insensitive)
   - If user answer `==` correct answer:
     - Increment `score` by 1 (`score += 1`)
     - Display `"Correct!"`
   - Else:
     - Display `"Incorrect. The right answer was <answer>."`
4. Call `evaluate_performance(player_name, score, total_questions)`
5. Stop

## 3.3 Evaluate Final Performance
1. Start
2. Calculate `percentage = (score / total_questions) * 100`
3. Print player name, `score`, `total_questions`, and `percentage`
4. If `score >= 7`, print `"Excellent job! You are a true Python Pioneer."`
5. Else if `score >= 4`, print `"Good effort! Review a few basics to reach mastery."`
6. Else, print `"You need more practice. Keep exploring Python fundamentals!"`
7. Stop

## 3.4 Continuous Replay Loop
1. Start
2. Enter `while True` outer game loop
3. Execute `run_quiz_session(player_name)`
4. Loop until the user enters `"yes"` or `"no"` for `"Would you like to play again? (yes/no)"`
5. If input is `"no"`, print goodbye message and `break` out of the loop
6. Else (`"yes"`), print reset confirmation and repeat from Step 3 (resetting `score = 0`)
7. Stop

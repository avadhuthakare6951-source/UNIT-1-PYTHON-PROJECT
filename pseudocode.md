# 5. Pseudocode

```text
BEGIN PythonPioneerQuiz
  CALL DisplayWelcome()
  READ player_name
  IF player_name IS EMPTY THEN
    player_name <- "Python Learner"
  END IF

  LOOP FOREVER
    CALL RunQuizSession(player_name)

    LOOP FOREVER
      DISPLAY "Would you like to play again? (yes/no): "
      READ play_again (lowercase)
      IF play_again IN ("yes", "no") THEN
        EXIT INNER LOOP
      ELSE
        DISPLAY "Invalid choice. Please type 'yes' or 'no'."
      END IF
    END LOOP

    IF play_again = "no" THEN
      DISPLAY "Thank you for playing, " + player_name + "! Goodbye!"
      EXIT OUTER LOOP
    ELSE
      DISPLAY "Resetting score to 0..."
    END IF
  END LOOP
END PythonPioneerQuiz

FUNCTION RunQuizSession(player_name)
  score <- 0
  questions <- GetQuestions()

  FOR EACH item IN questions DO
    DISPLAY item.question AND item.options
    LOOP FOREVER
      READ user_ans (uppercase)
      IF user_ans IN ("A", "B", "C", "D") THEN
        EXIT LOOP
      ELSE
        DISPLAY "Invalid input. Please enter A, B, C, or D."
      END IF
    END LOOP

    IF user_ans = item.answer THEN
      score <- score + 1
      DISPLAY "Correct!"
    ELSE
      DISPLAY "Incorrect. The right answer was " + item.answer
    END IF
  END FOR

  CALL EvaluatePerformance(player_name, score, LENGTH(questions))
END FUNCTION
```

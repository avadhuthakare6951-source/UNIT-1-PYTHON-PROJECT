# 4. Flowchart Representation

## 4.1 Question Evaluation & Scoring Logic
```text
[ START ]
    |
Initialize score = 0
    |
Load Next Question & Options (A/B/C/D)
    |
Input user_ans (converted to uppercase)
    |
<user_ans in ('A', 'B', 'C', 'D')?>
    No  --> Display "Invalid input" --> (Re-prompt user_ans)
    Yes |
        v
<user_ans == correct_answer?>
    Yes --> score = score + 1 --> Display "Correct!"
    No  --> Display "Incorrect. The right answer was X."
    |
<More questions remaining?>
    Yes --> (Loop to Load Next Question)
    No  |
        v
Display Final Score & Performance Rating
    |
[ END ]
```

## 4.2 Continuous Replay Game Loop
```text
[ START ]
    |
Display Welcome Banner & Get player_name
    |
+--> Run Full Quiz Session (score starts at 0)
|       |
|   Prompt: "Would you like to play again? (yes/no)"
|       |
|   <Input valid ('yes' or 'no')?>
|       No  --> Display "Invalid choice" --> (Re-prompt)
|       Yes |
|           v
|   <Input == 'yes'?>
|       Yes --> Print "Resetting score to 0..." --+
|       No  |
|           v
|   Display Thank You & Goodbye Message
|       |
|   [ END ]
```

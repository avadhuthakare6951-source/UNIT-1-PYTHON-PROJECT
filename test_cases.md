# 7. Testing and Debugging Report

## 7.1 Test Case Matrix

| # | Test Action | Input | Expected Result | Actual Result |
|---|---|---|---|---|
| 1 | Enter valid player name | `"Avadhut"` | Personalized greeting shown | Pass – greeted `"Avadhut"` |
| 2 | Enter blank player name | `""` (Enter key) | Defaults to `"Python Learner"` | Pass – fallback name assigned |
| 3 | Answer question correctly (uppercase) | `"B"` | `"Correct!"` displayed; score +1 | Pass – score incremented |
| 4 | Answer question correctly (lowercase) | `"b"` | Normalized to `"B"`; score +1 | Pass – case-insensitive match |
| 5 | Answer question incorrectly | `"A"` (when answer is `"B"`) | `"Incorrect. The right answer was B."` | Pass – score unchanged |
| 6 | Enter invalid option character | `"E"` or `"1"` | Error prompt; re-asks same question | Pass – handled without crash |
| 7 | High score performance rating | 8 / 8 correct | `"Excellent job! You are a true Python Pioneer."` | Pass – tier message shown |
| 8 | Moderate score performance rating | 5 / 8 correct | `"Good effort! Review a few basics..."` | Pass – tier message shown |
| 9 | Low score performance rating | 2 / 8 correct | `"You need more practice..."` | Pass – tier message shown |
| 10 | Replay quiz (`yes`) | `"yes"` | Score resets to `0`; new quiz begins | Pass – clean reset verified |
| 11 | Invalid replay input | `"maybe"` | `"Invalid choice. Please type 'yes' or 'no'."` | Pass – re-prompted cleanly |
| 12 | Exit quiz (`no`) | `"no"` | Goodbye message; program exits cleanly | Pass – loop terminated |

## 7.2 Errors Identified and Fixed During Development
1. **Case-sensitivity mismatch on user answers:** Entering lowercase `'b'` initially evaluated as incorrect against `'B'` – fixed by applying `.strip().upper()` to user input.
2. **Accidental question skip on typo:** Entering an invalid key like `'Z'` initially counted as a wrong answer and moved on – fixed by wrapping the option prompt in a validation `while` loop.
3. **Score carryover across replays:** Replaying the game initially retained the previous round's score – fixed by initializing `score = 0` inside `run_quiz_session()` on every iteration.

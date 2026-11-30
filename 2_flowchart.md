# Flowchart: The "Python Pioneer" Interactive Application

## Mermaid Flowchart Diagram
```mermaid
flowchart TD
    A([Start]) --> B[/Display Banner & Prompt for Name/]
    B --> C[/Greet User & Show Instructions/]
    C --> D[Initialize score = 0]
    D --> E[/Loop Q1 to Q7: Display Question & Options/]
    E --> F[/Read & Normalize User Answer/]
    F --> G{Is Answer Correct?}
    G -- Yes --> H[Print 'Correct!' & score += 1]
    G -- No (Valid Option) --> I[Print 'Incorrect' & Correct Option]
    G -- Invalid Input --> J[Print 'Invalid answer' & Correct Option]
    H --> K{More Questions?}
    I --> K
    J --> K
    K -- Yes --> E
    K -- No --> L[/Display Final Score out of 7/]
    L --> M{Evaluate Score}
    M -- score == 7 --> N[/Print 'Excellent job! Python Pioneer!'/]
    M -- score >= 4 --> O[/Print 'Good effort! Keep practicing.'/]
    M -- score < 4 --> P[/Print 'You need more practice.'/]
    N --> Q[/Prompt: Play Again? yes/no/]
    O --> Q
    P --> Q
    Q --> R{play_again == 'yes'?}
    R -- Yes --> D
    R -- No / Invalid --> S[/Print Farewell / Game Ended/]
    S --> T([End])
```

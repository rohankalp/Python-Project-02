# Test Cases

| Test | Input / Action | Expected result |
|---|---|---|
| Correct guess | Enter the selected number | Display success message and score |
| Guess too low | Enter a smaller number | Display `Too low` |
| Guess too high | Enter a larger number | Display `Too high` |
| Invalid input | Enter `hello` | Ask for a whole number |
| Out-of-range input | Enter `0` or `101` | Ask for a number from 1 to 100 |
| Maximum attempts | Make seven wrong guesses | Reveal the secret number and show score 0 |
| Best score | Win a round, then choose View best score | Display the best score |
| Quit | Select option `3` | Display goodbye message and stop |

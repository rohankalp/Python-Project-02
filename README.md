# Number Guessing Game

## Project Overview
This is a command-line number guessing game made using Python. The computer chooses a random number between 1 and 100, and the player tries to guess it.

## Features
- Random number selection using Python's `random` module
- Number range from 1 to 100
- Seven attempts in each round
- Hints when a guess is too high or too low
- Validation for invalid and out-of-range guesses
- Score calculation and best-score tracking
- Options to play again, view the best score or quit

## Scoring Rule
The player starts with 100 points. Every wrong guess reduces the score by 10 points. A correct guess ends the round and displays the score. If the player does not guess the number within seven attempts, the score is zero.

## Requirements
- Python 3.10 or newer
- VS Code, IDLE or any text editor

## How to Run
1. Open this project folder in a terminal.
2. Run `python3 number_guessing_game.py`.
3. Select Play the game from the menu.

## Concepts Used
Python random module, variables, functions, while loops, conditional statements and input validation.

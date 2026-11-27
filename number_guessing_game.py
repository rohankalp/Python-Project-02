# Number Guessing Game
# The computer selects a random number and the player tries to guess it.

import random


def read_guess():
    while True:
        user_input = input("Enter your guess (1-100): ").strip()
        try:
            guess = int(user_input)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if 1 <= guess <= 100:
            return guess
        print("Your guess must be between 1 and 100.")


def play_game(best_score):
    secret_number = random.randint(1, 100)
    maximum_attempts = 7
    attempts = 0

    print("\n========== NUMBER GUESSING GAME ==========")
    print("I have selected a number between 1 and 100.")
    print(f"You have {maximum_attempts} attempts to guess it.")
    print("You start with 100 points. Each wrong guess reduces 10 points.")

    while attempts < maximum_attempts:
        guess = read_guess()
        attempts += 1

        if guess == secret_number:
            score = max(100 - ((attempts - 1) * 10), 0)
            print(f"Correct! You guessed the number in {attempts} attempt(s).")
            print(f"Your score: {score}")
            if best_score is None or score > best_score:
                best_score = score
                print("Great! This is your new best score.")
            return best_score

        if guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")
        print(f"Attempts remaining: {maximum_attempts - attempts}")

    print(f"\nYou have used all {maximum_attempts} attempts.")
    print(f"The correct number was {secret_number}.")
    print("Your score: 0")
    return best_score


def main():
    best_score = None
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Play the game\n2. View best score\n3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            best_score = play_game(best_score)
        elif choice == "2":
            if best_score is None:
                print("You have not won a game yet.")
            else:
                print(f"Your best score is: {best_score}")
        elif choice == "3":
            print("Thanks for playing. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()

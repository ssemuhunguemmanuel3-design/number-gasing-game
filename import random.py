import random


def get_valid_number(prompt):
    """Keep asking until the user enters a valid integer."""
    while True:
        value = input(prompt)
        try:
            return int(value)
        except ValueError:
            print("Invalid input. Please enter a number.")


def play_round(round_num):
    """Play one round of the game."""

    # adjust difficulty
    if round_num == 1:
        low, high = 1, 100
    elif round_num == 2:
        low, high = 1, 75
    elif round_num == 3:
        low, high = 1, 50
    else:
        low, high = 1, 25

    secret_number = random.randint(low, high)
    max_attempts = 7
    attempts = 0

    print("\n" + "-" * 40)
    print(f"Round {round_num}: Guess a number between {low} and {high}")
    print(f"You have {max_attempts} attempts.")
    print("-" * 40)

    while attempts < max_attempts:
        guess = get_valid_number("Enter your guess: ")

        # check range (doesn't count as attempt)
        if guess < low or guess > high:
            print(f"Please enter a number within {low} and {high}.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low")
        elif guess > secret_number:
            print("Too high")
        else:
            print(f"Correct! You got it in {attempts} attempt(s).")
            return True

    print(f"Game Over. The correct number was {secret_number}.")
    return False


def main():
    print("=== Number Guessing Game ===")

    round_num = 1

    while True:
        play_round(round_num)

        choice = input("Do you want to play again? (y/n): ").strip().lower()
        if choice != "y":
            break

        round_num += 1

    print("Thanks for playing!")


if __name__ == "__main__":
    main()
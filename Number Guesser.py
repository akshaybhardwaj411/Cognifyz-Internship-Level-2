

import random


def get_valid_int(prompt: str) -> int:
    """Get a valid integer from the user."""
    while True:
        value = input(prompt).strip()
        if value.lstrip("-").isdigit():
            return int(value)
        print("Invalid input. Please enter a valid integer.")


def play_number_guesser():
    print("=== Number Guesser ===")

    # Step 1 – User defines the range
    low = get_valid_int("Enter the lower bound: ")
    high = get_valid_int("Enter the upper bound: ")

    # Handle reversed range
    if low > high:
        low, high = high, low

    # Step 2 – Generate random number
    secret = random.randint(low, high)
    attempts = 0

    print(f"\nI have chosen a number between {low} and {high}. Try to guess it!")

    # Step 3 – Main game loop
    while True:
        guess = get_valid_int("Your guess: ")
        attempts += 1

        if guess < secret:
            print("Too low! Try again.\n")
        elif guess > secret:
            print("Too high! Try again.\n")
        else:
            print(f"🎉 Correct! The number was {secret}.")
            print(f"You found it in {attempts} attempts.\n")
            break

    # Step 4 – Ask if user wants to play again
    again = input("Play again? (y/N): ").strip().lower()
    if again == "y":
        print()
        play_number_guesser()
    else:
        print("Thanks for playing! Goodbye.")


if __name__ == "__main__":
    try:
        play_number_guesser()
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting.")

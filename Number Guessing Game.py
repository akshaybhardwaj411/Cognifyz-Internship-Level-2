import random


DIFFICULTIES = {
    "easy": {"min": 1, "max": 50, "attempts": 10},
    "medium": {"min": 1, "max": 100, "attempts": 8},
    "hard": {"min": 1, "max": 500, "attempts": 6},
}


def choose_difficulty() -> dict:
    """Prompt user to choose a difficulty; return config dict."""
    while True:
        choice = input("Choose difficulty (easy / medium / hard) [medium]: ").strip().lower()
        if choice == "":
            choice = "medium"
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Invalid choice. Type 'easy', 'medium', or 'hard'.")


def get_valid_guess(min_val: int, max_val: int) -> int:
    """Prompt user for an integer guess within given bounds (with validation)."""
    while True:
        raw = input(f"Enter your guess ({min_val}-{max_val}): ").strip()
        if not raw:
            print("Please enter a number.")
            continue
        if raw.lstrip("-").isdigit():
            val = int(raw)
            if min_val <= val <= max_val:
                return val
            print(f"Out of range. Enter a number between {min_val} and {max_val}.")
        else:
            print("That's not a valid integer. Try again.")


def play_game(interactive: bool = True, difficulty: str = "medium") -> dict:
    config = DIFFICULTIES.get(difficulty, DIFFICULTIES["medium"])
    low, high, attempts_left = config["min"], config["max"], config["attempts"]
    secret = random.randint(low, high)

    if interactive:
        print(f"\nI'm thinking of a number between {low} and {high}. You have {attempts_left} attempts.")
    attempts_used = 0

    while attempts_left > 0:
        attempts_used += 1
        if interactive:
            guess = get_valid_guess(low, high)
        else:
            # In non-interactive/test mode, guess the midpoint each time (deterministic)
            guess = (low + high) // 2

        if guess == secret:
            if interactive:
                print(f"Correct! 🎉 You found the number {secret} in {attempts_used} attempts.")
            return {"won": True, "secret": secret, "attempts_used": attempts_used}

        if guess < secret:
            low_hint, high_hint = "too low", None
            if interactive:
                print("Too low.")
        else:
            low_hint, high_hint = None, "too high"
            if interactive:
                print("Too high.")

        attempts_left -= 1
        if interactive:
            print(f"Attempts left: {attempts_left}")

    # Out of attempts
    if interactive:
        print(f"Out of attempts. The number was {secret}. Better luck next time.")
    return {"won": False, "secret": secret, "attempts_used": attempts_used}

def main():
    print("=== Guessing Game (Level 2 Task 1) ===")
    while True:
        cfg = choose_difficulty()
        # map cfg back to key for play_game convenience
        # find matching difficulty name
        difficulty_name = next(k for k, v in DIFFICULTIES.items() if v == cfg)
        play_game(interactive=True, difficulty=difficulty_name)

        again = input("Play again? (y/N): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye.")
            break


if __name__ == "__main__":
    main()

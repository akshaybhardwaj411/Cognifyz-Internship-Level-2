import re

def evaluate_password(password: str) -> dict:
    """
    Evaluate the strength of a password.
    Returns a dict with 'score', 'strength', and 'feedback' fields.
    """
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Too short (minimum 8 characters).")

    # Uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Digit
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one digit.")

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g., !@#$).")

    # Strength grading
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return {"password": password, "score": score, "strength": strength, "feedback": feedback}


def interactive_checker():
    """Run the password checker interactively."""
    print("=== Password Strength Checker ===")
    while True:
        pwd = input("Enter a password to check (or 'q' to quit): ").strip()
        if pwd.lower() == "q":
            print("Exiting. Stay secure! 🔒")
            break

        result = evaluate_password(pwd)
        print(f"\nPassword: {pwd}")
        print(f"Strength: {result['strength']}")
        if result["feedback"]:
            print("Suggestions:")
            for msg in result["feedback"]:
                print(f" - {msg}")
        print("-" * 40)


if __name__ == "__main__":
    
    try:
        interactive_checker()
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")

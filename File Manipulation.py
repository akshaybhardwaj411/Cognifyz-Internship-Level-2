
import os
import string
from collections import Counter


def clean_word(word: str) -> str:
    """Remove punctuation and convert to lowercase."""
    return word.strip(string.punctuation).lower()


def count_words_in_file(filename: str) -> dict:
    """Read a file, count each word, and return results sorted alphabetically."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"File not found: {filename}")

    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    # Split text, clean punctuation, convert to lowercase
    words = [clean_word(w) for w in text.split() if clean_word(w)]
    word_counts = Counter(words)

    # Sort alphabetically
    return dict(sorted(word_counts.items()))


def display_counts(word_counts: dict):
    """Display word counts neatly."""
    print("\n=== Word Occurrence Report ===")
    for word, count in word_counts.items():
        print(f"{word:<15} : {count}")
    print(f"\nTotal unique words: {len(word_counts)}")


def main():
    print("=== File Manipulation: Word Counter ===")


    # File should be in the same folder
    filename = "Sample.txt"

    try:
        counts = count_words_in_file(filename)
        display_counts(counts)
    except FileNotFoundError:
        print("⚠️  File not found. Please make sure file is in the same folder as this script.")
    except Exception as e:
        print(f"Error reading file: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting gracefully.")

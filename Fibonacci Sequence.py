def fibonacci_iterative(n: int) -> list:
    """Generate Fibonacci sequence iteratively."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


def fibonacci_recursive(n: int) -> list:
    """Generate Fibonacci sequence recursively (educational, not efficient)."""
    def fib(k):
        if k <= 1:
            return k
        return fib(k - 1) + fib(k - 2)

    return [fib(i) for i in range(n)]


def get_valid_number() -> int:
    """Prompt user for a valid positive integer."""
    while True:
        raw = input("Enter number of terms: ").strip()
        if not raw.isdigit():
            print("Invalid input. Please enter a positive integer.")
            continue
        num = int(raw)
        if num <= 0:
            print("Number must be greater than zero.")
        else:
            return num


def main():
    print("=== Fibonacci Sequence Generator ===")
    while True:
        n = get_valid_number()

        # Iterative approach
        seq = fibonacci_iterative(n)
        print(f"\nFibonacci sequence (first {n} terms):")
        print(seq)

        again = input("\nGenerate another sequence? (y/N): ").strip().lower()
        if again != "y":
            print("Exiting program. Goodbye.")
            break


if __name__ == "__main__":
    
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting gracefully.")

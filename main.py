import random
import string
import sys


def generate_password(length=12, use_digits=True, use_symbols=True):
    if length <= 0:
        raise ValueError("Password length must be greater than 0")

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    characters = letters
    if use_digits:
        characters += digits
    if use_symbols:
        characters += symbols

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("=== Password Generator ===")

    # FIX: Avoid input() in restricted environments
    # Use command-line arguments instead
    try:
        if len(sys.argv) > 1:
            length = int(sys.argv[1])
            use_digits = sys.argv[2].lower() == 'y' if len(sys.argv) > 2 else True
            use_symbols = sys.argv[3].lower() == 'y' if len(sys.argv) > 3 else True
        else:
            # Default values if no arguments provided
            length = 12
            use_digits = True
            use_symbols = True

        password = generate_password(length, use_digits, use_symbols)
        print("Generated Password:", password)

    except Exception as e:
        print("Error:", str(e))
        print("\nUsage:")
        print("python main.py <length> <use_digits(y/n)> <use_symbols(y/n)>")
        print("Example: python main.py 12 y y")


if __name__ == "__main__":
    main()